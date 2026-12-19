// Run with Node 22+ and the Sablier SDK v3.0 SablierFactoryMerkleLT.json path as the first argument.
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { Interface, id, keccak256 } from 'ethers';

const json = path => JSON.parse(readFileSync(path, 'utf8'));
const catalog = file => json(new URL('../../../data/catalog/' + file, import.meta.url));
const sdk = json(process.argv[2]);
const row = catalog('index.json').protocols.find(p => p.id === 'sablierairdrops');
const build = catalog(row.dataUrl.split('/').pop());
const contract = build.contracts.find(c => c.id === 'airdrops-lt');
const bundle = catalog('sources/' + contract.sourceUri.split('/').pop());
assert.equal(keccak256(sdk.deployedBytecode.object), contract.runtimeHash);
assert.equal(bundle.runtimeHash, contract.runtimeHash);
const metadata = JSON.parse(sdk.rawMetadata);
assert.equal(metadata.compiler.version, bundle.compiler.compilerVersion);
assert.deepEqual(metadata.settings.compilationTarget, { 'src/SablierFactoryMerkleLT.sol': 'SablierFactoryMerkleLT' });
assert.deepEqual(Object.keys(metadata.sources).sort(), Object.keys(bundle.sources).sort());
for (const [path, source] of Object.entries(bundle.sources)) {
  assert.equal(id(source.content), metadata.sources[path].keccak256, path);
}
const abi = entries => new Interface(entries).format().sort();
assert.deepEqual(abi(metadata.output.abi), abi(bundle.abi));
// Solidity stores a CIDv0 digest of a UnixFS file, including the protobuf envelope.
function varint(n) {
  return n < 128 ? [n] : [128 + n % 128, ...varint(Math.floor(n / 128))];
}
const raw = Buffer.from(sdk.rawMetadata);
assert(raw.length < 262144);
const file = Buffer.from([8, 2, 18, ...varint(raw.length), ...raw, 24, ...varint(raw.length)]);
const dag = Buffer.from([10, ...varint(file.length), ...file]);
const digest = createHash('sha256').update(dag).digest('hex');
const code = sdk.deployedBytecode.object;
const length = parseInt(code.slice(-4), 16);
assert(code.slice(-4 - length * 2, -4).includes('646970667358221220' + digest));
console.log('LT factory runtime, IPFS metadata, ABI and source hashes verified.');
