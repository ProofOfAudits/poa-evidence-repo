// Adds the Silo EIP-1167 clones to the catalog that build-function-catalog.mjs wrote (the builder has no clone role).
// Each clone becomes a 'proxy surface' contract routed to its implementation, with the implementation's callables
// (catalog-eip1167.mjs eip1167Callable), and its runtime from the two-provider capture
// pinned-state-silo-2026-12-09-markets.json. buildId, index.json and manifest.json are recomputed the way the builder does.
// Usage (in the website frontend folder): node add-eip1167-clones.mjs <catalogDir> <catalogSourceConfig>
import { readFile, writeFile, readdir, rm } from 'node:fs/promises';
import path from 'node:path';
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { keccak256 } from 'ethers';
import { eip1167Callable, eip1167Target } from './catalog-eip1167.mjs';

const [out, configPath] = process.argv.slice(2);
const hash = (x) => createHash('sha256').update(typeof x === 'string' || Buffer.isBuffer(x) ? x : JSON.stringify(x)).digest('hex');
const config = JSON.parse(await readFile(configPath, 'utf8'));
const index = JSON.parse(await readFile(path.join(out, 'index.json'), 'utf8'));
const row = index.protocols.find((p) => p.id === config.id);
const file = path.join(out, path.basename(row.dataUrl));
const catalog = JSON.parse(await readFile(file, 'utf8'));
assert.ok(!catalog.contracts.some((c) => c.routing?.kind === 'eip1167-proxy'), 'clones already added');
const capture = JSON.parse(await readFile(path.join(out, `pinned-state-${config.id}-2026-12-09-markets.json`), 'utf8'));
const primary = new Map(capture.response.map((r) => [r.id, r.result]));
const cross = new Map(capture.crossCheckResponse.map((r) => [r.id, r.result]));
const byId = new Map(catalog.contracts.map((c) => [c.id, c]));
const clones = [];
const functions = [];
for (const { address, implementation } of config.eip1167Clones) {
  const i = capture.labels.findIndex((l) => l.kind === 'eip1167-runtime' && l.address === address);
  const { id } = capture.request[i];
  const code = primary.get(id);
  assert.equal(cross.get(id), code, `${address}: providers differ`);
  assert.equal(eip1167Target(code), implementation, `${address}: clone target`);
  const t = byId.get(implementation);
  assert.ok(t && t.role === 'direct contract' && t.routing?.kind === 'direct', `${address}: implementation ${implementation} is not a direct catalog contract`);
  const runtimeHash = keccak256(code);
  const own = catalog.functions.filter((f) => f.contractId === t.id);
  clones.push({
    id: address, name: t.name, address, storageAddress: address, compiler: t.compiler, sourceUri: t.sourceUri, sourceBundleHash: t.sourceBundleHash,
    compilerSha256: t.compilerSha256, abiHash: t.abiHash, role: 'proxy surface', functionCount: own.length, registryMatch: null, runtimeHash, chainId: 1,
    routing: { kind: 'eip1167-proxy', implementation: { contractId: t.id, address: t.address } },
    onchain: { block: catalog.snapshotBlock, blockHash: catalog.snapshotHash, runtimeHash, reads: [{ endpoint: capture.endpoint, runtimeHash }, { endpoint: capture.crossCheckEndpoint, runtimeHash: keccak256(cross.get(id)) }] },
  });
  for (const fn of own) functions.push(eip1167Callable(fn, address));
}
catalog.contracts.push(...clones);
catalog.functions.push(...functions);
catalog.functions.sort((a, b) => a.name.localeCompare(b.name) || a.signature.localeCompare(b.signature) || a.contractId.localeCompare(b.contractId));
assert.equal(new Set(catalog.functions.map((f) => f.id)).size, catalog.functions.length, 'duplicate callable id');
catalog.buildId = '';
catalog.buildId = hash(catalog);
const url = `/evidence/catalog/${config.id}-${catalog.buildId.slice(0, 16)}.json`;
await rm(file);
await writeFile(path.join(out, path.basename(url)), JSON.stringify(catalog));
Object.assign(row, { buildId: catalog.buildId, primaryRuntimeHash: catalog.contracts[0].runtimeHash, functionCount: catalog.functions.length, contractCount: catalog.contracts.length, dataUrl: url });
const indexText = JSON.stringify(index, null, 2) + '\n';
await writeFile(path.join(out, 'index.json'), indexText.replace(/[\u007f-\uffff]/g, (c) => `\\u${c.charCodeAt(0).toString(16).padStart(4, '0')}`));
async function filesUnder(folder) { const entries = await readdir(folder, { withFileTypes: true }); return (await Promise.all(entries.map((e) => (e.isDirectory() ? filesUnder(path.join(folder, e.name)) : path.join(folder, e.name))))).flat(); }
const manifest = JSON.parse(await readFile(path.join(out, 'manifest.json'), 'utf8'));
const hashes = {};
for (const f of await filesUnder(out)) if (!f.endsWith('/manifest.json')) hashes[path.relative(out, f)] = hash(await readFile(f));
manifest.files = hashes;
await writeFile(path.join(out, 'manifest.json'), JSON.stringify(manifest, null, 2) + '\n');
console.log(`${config.id}: ${clones.length} EIP-1167 clones, ${functions.length} clone callables; ${catalog.contracts.length} contracts, ${catalog.functions.length} callables; build ${catalog.buildId}`);
