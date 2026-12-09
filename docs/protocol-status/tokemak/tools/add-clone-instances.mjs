// Records the Tokemak EIP-1167 clones as instances of their template class in the catalog that
// build-function-catalog.mjs wrote (the builder has no clone-instance role). For every clone in the two-provider capture
// pinned-state-tokemak-2026-12-09-clones.json whose embedded target is a catalog contract, the template contract gets an
// `eip1167Instances` record: the clone address, where it is listed, and its runtime hash on both providers. No callables
// are added (instance-class representation). buildId, index.json and manifest.json are recomputed the way the builder does.
// Usage (in the website frontend folder): node add-clone-instances.mjs <catalogDir>
import { readFile, writeFile, readdir, rm } from 'node:fs/promises';
import path from 'node:path';
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { keccak256 } from 'ethers';
import { eip1167Target } from './catalog-eip1167.mjs';

const [out] = process.argv.slice(2);
const FILE = 'pinned-state-tokemak-2026-12-09-clones.json';
const hash = (x) => createHash('sha256').update(typeof x === 'string' || Buffer.isBuffer(x) ? x : JSON.stringify(x)).digest('hex');
const index = JSON.parse(await readFile(path.join(out, 'index.json'), 'utf8'));
const row = index.protocols.find((p) => p.id === 'tokemak');
const file = path.join(out, path.basename(row.dataUrl));
const catalog = JSON.parse(await readFile(file, 'utf8'));
assert.ok(!catalog.contracts.some((c) => c.eip1167Instances), 'clone instances already added');
const capture = JSON.parse(await readFile(path.join(out, FILE), 'utf8'));
const primary = new Map(capture.response.map((r) => [r.id, r.result]));
const cross = new Map(capture.crossCheckResponse.map((r) => [r.id, r.result]));
const byAddress = new Map(catalog.contracts.map((c) => [c.address, c]));
const outside = [];
for (const [i, label] of capture.labels.entries()) {
  assert.equal(label.kind, 'eip1167-instance');
  const { id } = capture.request[i];
  const code = primary.get(id);
  assert.equal(cross.get(id), code, `${label.address}: providers differ`);
  const target = eip1167Target(code);
  assert.ok(target, `${label.address}: not a canonical EIP-1167 runtime`);
  const template = byAddress.get(target);
  if (!template) { outside.push(label.address); continue; }
  assert.ok(!byAddress.has(label.address), `${label.address}: clone is also a catalog contract`);
  const runtimeHash = keccak256(code);
  template.eip1167Instances ??= { file: FILE, count: 0, members: [] };
  template.eip1167Instances.members.push({ address: label.address, listedBy: label.listedBy, runtimeHash, reads: [{ endpoint: capture.endpoint, runtimeHash }, { endpoint: capture.crossCheckEndpoint, runtimeHash: keccak256(cross.get(id)) }] });
  template.eip1167Instances.count++;
}
for (const c of catalog.contracts) if (c.eip1167Instances) c.eip1167Instances.members.sort((a, b) => a.address.localeCompare(b.address));
catalog.limitations.push(`EIP-1167 clones: ${capture.labels.length - outside.length} clones (destinations, autopools, stats calculators, autopool strategies) are instances of ${catalog.contracts.filter((c) => c.eip1167Instances).length} template classes (eip1167Instances, read on ${capture.endpoint} and ${capture.crossCheckEndpoint}); ${outside.length} clones of templates that are not in this build are listed in notIncluded.`);
catalog.buildId = '';
catalog.buildId = hash(catalog);
const url = `/evidence/catalog/tokemak-${catalog.buildId.slice(0, 16)}.json`;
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
console.log(`tokemak: ${capture.labels.length - outside.length} clone instances on ${catalog.contracts.filter((c) => c.eip1167Instances).length} classes; ${outside.length} clones outside the build (${outside.join(', ')}); build ${catalog.buildId}`);
