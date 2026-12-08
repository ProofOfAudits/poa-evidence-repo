#!/usr/bin/env node
/**
 * Evidence release manifest and MongoDB upload (design §B.1.1–B.1.2).
 *
 * Walks public/evidence/**\/*.json (sorted POSIX paths relative to public/evidence), checks that each file parses
 * as JSON, and hashes the exact bytes with SHA-256. Release id = sha256 of the "path\tsha256\n" lines.
 *
 *   --write-manifest  write src/lib/server/evidence/release.generated.json (the release the site pins)
 *   --check           exit 1 when the files and the bundled manifest differ
 *   --activate        with --upload: once every document reads back, make this release the one the site builds from
 *   --upload          insert the documents and the release into MongoDB, then read every document back and
 *                     re-hash it. Requires MONGODB_URI; MONGODB_DB defaults to veersec_docs (as the backend).
 * No flag = --write-manifest. `npm run evidence:sync` = --write-manifest --upload.
 *
 * Writes are insert-only ($setOnInsert with upsert): documents are content-addressed, so an existing _id already
 * holds the same bytes. This script never updates without $setOnInsert, deletes or drops.
 * It never prints the connection string, the host or an error message; errors print a fixed code and err.name.
 *
 * Run from products/proofofaudits/frontend:  node scripts/evidence-sync.mjs [--write-manifest] [--check] [--upload]
 */
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import dns from "node:dns";
import { readdirSync, readFileSync, writeFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
// POA_EVIDENCE_DIR / POA_EVIDENCE_MANIFEST let the public poa-evidence repo run the same script on its own layout.
const EVIDENCE_DIR = process.env.POA_EVIDENCE_DIR ? path.resolve(process.env.POA_EVIDENCE_DIR) : path.join(ROOT, "public/evidence");
const MANIFEST_FILE = process.env.POA_EVIDENCE_MANIFEST ? path.resolve(process.env.POA_EVIDENCE_MANIFEST) : path.join(ROOT, "src/lib/server/evidence/release.generated.json");
const MANIFEST_SCHEMA = "poa-evidence-release-manifest-v1";
const DOCUMENTS = "proof_evidence_documents";
const RELEASES = "proof_evidence_releases";

const sha256 = (b) => createHash("sha256").update(b).digest("hex");

function fail(code, detail, exitCode = 1) {
  console.error(detail ? `${code} ${detail}` : code);
  process.exit(exitCode);
}

/** Sorted POSIX paths of every *.json file under public/evidence (default JS string sort). */
function listFiles(dir = EVIDENCE_DIR, prefix = "") {
  const out = [];
  for (const e of readdirSync(dir, { withFileTypes: true })) {
    const rel = prefix ? `${prefix}/${e.name}` : e.name;
    if (e.isDirectory()) out.push(...listFiles(path.join(dir, e.name), rel));
    else if (e.isFile() && e.name.endsWith(".json")) out.push(rel);
  }
  return out.sort();
}

function computeRelease() {
  const files = [];
  const bytesBySha = new Map();
  for (const p of listFiles()) {
    const buf = readFileSync(path.join(EVIDENCE_DIR, p));
    try {
      JSON.parse(buf.toString("utf8"));
    } catch {
      fail("EVIDENCE_INVALID_JSON", p);
    }
    const sha = sha256(buf);
    files.push({ path: p, sha256: sha, size: buf.length });
    if (!bytesBySha.has(sha)) bytesBySha.set(sha, { buf, firstPath: p });
  }
  const releaseId = sha256(files.map((f) => `${f.path}\t${f.sha256}\n`).join(""));
  const totalBytes = files.reduce((n, f) => n + f.size, 0);
  const manifest = {
    schemaVersion: MANIFEST_SCHEMA,
    releaseId,
    fileCount: files.length,
    totalBytes,
    files: Object.fromEntries(files.map((f) => [f.path, { sha256: f.sha256, size: f.size }])),
  };
  return { files, bytesBySha, releaseId, totalBytes, manifest, text: `${JSON.stringify(manifest, null, 2)}\n` };
}

function readManifestText() {
  try {
    return readFileSync(MANIFEST_FILE, "utf8");
  } catch {
    return null;
  }
}

function gitCommit() {
  try {
    return execFileSync("git", ["rev-parse", "HEAD"], { cwd: ROOT, stdio: ["ignore", "pipe", "ignore"] }).toString("utf8").trim() || null;
  } catch {
    return null;
  }
}

async function collStats(db, name) {
  try {
    const s = await db.command({ collStats: name });
    return `count=${s.count} size=${s.size} storageSize=${s.storageSize}`;
  } catch (e) {
    try {
      const [s] = await db.collection(name).aggregate([{ $collStats: { storageStats: {} } }]).toArray();
      const st = s?.storageStats ?? {};
      return `count=${st.count} size=${st.size} storageSize=${st.storageSize}`;
    } catch (e2) {
      return `stats_unavailable ${e2?.name ?? e?.name ?? "Error"}`;
    }
  }
}

/** Room under MongoDB's 16 MiB document limit for the other fields of a proof_evidence_documents record. */
const MAX_DOCUMENT_BYTES = 16 * 1024 * 1024 - 64 * 1024;
const CHUNK_BYTES = 8 * 1024 * 1024;
const CHUNKS = "proof_evidence_chunks";
/** One document, _id "site": the release the website builds from (scripts/evidence-pull.mjs). */
const ACTIVE = "proof_evidence_active";

async function upload(release, activate = false) {
  const uri = (process.env.MONGODB_URI ?? "").trim();
  if (!uri) fail("EVIDENCE_SYNC_CONFIG MONGODB_URI required", "", 2);
  const dbName = process.env.MONGODB_DB?.trim() || "veersec_docs";

  let MongoClient, Binary;
  try {
    ({ MongoClient, Binary } = await import("mongodb"));
  } catch (e) {
    fail("EVIDENCE_SYNC_DRIVER_MISSING", e?.name ?? "Error", 2);
  }
  try {
    dns.setDefaultResultOrder("ipv4first");
  } catch {
    /* older runtimes */
  }

  const client = new MongoClient(uri, { maxPoolSize: 5, serverSelectionTimeoutMS: 5000, connectTimeoutMS: 5000, family: 4, appName: "poa-evidence-sync" });
  let stage = "EVIDENCE_SYNC_CONNECT_FAILED";
  try {
    await client.connect();
    const db = client.db(dbName);
    const docs = db.collection(DOCUMENTS);
    const releases = db.collection(RELEASES);
    const now = new Date();

    stage = "EVIDENCE_SYNC_DOCUMENTS_FAILED";
    // A MongoDB document holds at most 16 MiB (BSON). A larger file (pendle's catalog, 28.5 MB, 2026-12-05) is not
    // uploaded: the site serves it from the hash-verified static copy (store.ts rule e). It is named here, never dropped silently.
    const tooLarge = new Set([...release.bytesBySha].filter(([, { buf }]) => buf.length > MAX_DOCUMENT_BYTES).map(([sha]) => sha));
    for (const sha of tooLarge) console.log(`EVIDENCE_SYNC_SKIPPED_TOO_LARGE ${release.bytesBySha.get(sha).firstPath} ${release.bytesBySha.get(sha).buf.length}`);
    const ops = [...release.bytesBySha].filter(([sha]) => !tooLarge.has(sha)).map(([sha, { buf, firstPath }]) => ({
      updateOne: {
        filter: { _id: sha },
        update: { $setOnInsert: { schemaVersion: "poa-evidence-document-v1", bytes: new Binary(buf), size: buf.length, contentType: "application/json", firstPath, createdAt: now } },
        upsert: true,
      },
    }));
    const r = await docs.bulkWrite(ops, { ordered: false });
    // Files over the limit go to proof_evidence_chunks as numbered parts of one sha256 (owner decision 2026-12-08), so
    // every file of a release is in MongoDB. The reader reassembles them and checks the sha256 of the whole file.
    const chunks = db.collection(CHUNKS);
    for (const sha of tooLarge) {
      const { buf, firstPath } = release.bytesBySha.get(sha);
      const n = Math.ceil(buf.length / CHUNK_BYTES);
      const parts = Array.from({ length: n }, (_, i) => ({
        updateOne: {
          filter: { _id: `${sha}:${i}` },
          update: { $setOnInsert: { schemaVersion: "poa-evidence-chunk-v1", sha256: sha, index: i, count: n, size: buf.length, firstPath, bytes: new Binary(buf.subarray(i * CHUNK_BYTES, (i + 1) * CHUNK_BYTES)), createdAt: now } },
          upsert: true,
        },
      }));
      await chunks.bulkWrite(parts, { ordered: false });
      const back = await chunks.find({ sha256: sha }).sort({ index: 1 }).toArray();
      const joined = Buffer.concat(back.map((c) => Buffer.from(c.bytes.buffer.subarray(0, c.bytes.position))));
      if (back.length !== n || sha256(joined) !== sha) {
        console.error(`EVIDENCE_SYNC_CHUNK_READBACK_MISMATCH ${firstPath}`);
        process.exitCode = 1;
      } else console.log(`EVIDENCE_SYNC_CHUNKED ${firstPath} parts=${n}`);
    }
    const inserted = r.upsertedCount;
    const existing = ops.length - inserted;

    stage = "EVIDENCE_SYNC_RELEASE_FAILED";
    await releases.updateOne(
      { _id: release.releaseId },
      {
        $setOnInsert: {
          schemaVersion: "poa-evidence-release-v1",
          createdAt: now,
          gitCommit: gitCommit(),
          builder: "evidence-sync/1",
          fileCount: release.files.length,
          totalBytes: release.totalBytes,
          files: release.files,
        },
      },
      { upsert: true },
    );

    stage = "EVIDENCE_SYNC_READBACK_FAILED";
    const stored = await docs.find({ _id: { $in: [...release.bytesBySha.keys()] } }, { projection: { bytes: 1 } }).toArray();
    const ok = new Set();
    for (const d of stored) {
      const b = d.bytes instanceof Binary ? d.bytes.buffer.subarray(0, d.bytes.position) : null;
      if (b && sha256(b) === d._id) ok.add(d._id);
    }
    const bad = release.files.filter((f) => !ok.has(f.sha256) && !tooLarge.has(f.sha256));
    if (activate && !bad.length && !process.exitCode) {
      stage = "EVIDENCE_SYNC_ACTIVATE_FAILED";
      await db.collection(ACTIVE).updateOne({ _id: "site" }, { $set: { releaseId: release.releaseId, fileCount: release.files.length, activatedAt: now, gitCommit: gitCommit() } }, { upsert: true });
      console.log(`EVIDENCE_SYNC_ACTIVE release=${release.releaseId.slice(0, 8)}`);
    }
    if (bad.length) {
      for (const f of bad) console.error(`EVIDENCE_SYNC_READBACK_MISMATCH ${f.path}`);
      process.exitCode = 1;
    }
    const rel = await releases.findOne({ _id: release.releaseId }, { projection: { fileCount: 1 } });
    if (!rel || rel.fileCount !== release.files.length) {
      console.error("EVIDENCE_SYNC_RELEASE_READBACK_MISMATCH");
      process.exitCode = 1;
    }

    console.log(`release=${release.releaseId.slice(0, 8)} files=${release.files.length} docs=${ops.length} inserted=${inserted} existing=${existing} skippedTooLarge=${tooLarge.size} bytes=${release.totalBytes}`);
    for (const name of [DOCUMENTS, RELEASES]) console.log(`${name} ${await collStats(db, name)}`);
  } catch (e) {
    console.error(`${stage} ${e?.name ?? "Error"}`);
    process.exitCode = 1;
  } finally {
    await client.close().catch(() => {});
  }
}

async function main() {
  const args = new Set(process.argv.slice(2));
  for (const a of args) if (!["--write-manifest", "--check", "--upload", "--activate"].includes(a)) fail("EVIDENCE_SYNC_USAGE", `unknown flag ${a}`, 2);
  if (args.size === 0) args.add("--write-manifest");

  const release = computeRelease();
  if (args.has("--write-manifest")) {
    writeFileSync(MANIFEST_FILE, release.text);
    console.log(`manifest release=${release.releaseId.slice(0, 8)} files=${release.files.length} bytes=${release.totalBytes}`);
  }
  // The site pins the bundled manifest, so check and upload both require the files to match it.
  if (args.has("--check") || args.has("--upload")) {
    if (readManifestText() !== release.text) fail("EVIDENCE_MANIFEST_STALE", "public/evidence differs from src/lib/server/evidence/release.generated.json; run `npm run evidence:manifest`");
    if (args.has("--check")) console.log(`check ok release=${release.releaseId.slice(0, 8)} files=${release.files.length}`);
  }
  if (args.has("--activate") && !args.has("--upload")) fail("EVIDENCE_SYNC_USAGE", "--activate needs --upload", 2);
  if (args.has("--upload")) await upload(release, args.has("--activate"));
}

await main();
