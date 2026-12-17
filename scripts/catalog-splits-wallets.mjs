// SplitMain emits a 93-byte proxy with its own empty-calldata handler.
// All other calls use the existing SplitWallet template's ABI and source nodes.
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { id, keccak256 } from 'ethers';

const hash = (value) => createHash('sha256').update(JSON.stringify(value)).digest('hex');
const sourcePath = 'contracts/libraries/Clones.sol';
const key = 'splits-wallet-clone';
const nodeId = key + ':receive';

export function walletClass(factory, template, bundle, config, capture) {
  const { labels, enumeration, endpoint, crossCheckEndpoint, base } = capture;
  assert.equal(enumeration.factory, factory.address);
  assert.equal(enumeration.topic0, id('CreateSplit(address)'));
  assert.equal(enumeration.fromBlock, config.fromBlock);
  assert.equal(enumeration.toBlock, factory.onchain.block);
  assert.equal(Number(base.block), factory.onchain.block);
  assert.equal(base.blockHash, factory.onchain.blockHash);
  assert.ok(endpoint && crossCheckEndpoint && endpoint !== crossCheckEndpoint);
  assert.equal(labels.length, config.count);
  assert.equal(new Set(labels.map((l) => l.address)).size, config.count);
  assert.equal(labels[0].address, config.sample);
  for (const rows of [capture.request, capture.response, capture.crossCheckResponse]) assert.equal(rows.length, config.count);

  // Reassemble the runtime from the factory's mstore words, skipping its 10-byte init code.
  const lines = bundle.sources[sourcePath].content.split('\n');
  const source = lines.slice(75, 93).join('\n');
  const words = [...source.matchAll(/0x([a-f0-9]{64})/g)].map((m) => m[1]);
  assert.equal(words.length, 4);
  assert.ok(source.includes('mstore(add(ptr, 0x46), shl(0x60, implementation))'));
  const runtime = '0x' + words[0].slice(20, 38) + words[1] + words[2].slice(0, 38)
    + template.address.slice(2) + words[3].slice(0, 26);
  assert.equal(runtime.slice(0, 20), '0x36603057343d52307f');
  assert.equal('0x' + words[1], id('ReceiveETH(address,uint256)'));
  assert.equal(runtime.slice(84, 98), '60203da23d3df3');
  const runtimeHash = keccak256(runtime);
  for (const [i, { address, createdAtBlock, kind }] of labels.entries()) {
    assert.equal(kind, i ? 'split-wallet-instance' : 'runtime');
    assert.match(address, /^0x[a-f0-9]{40}$/);
    assert.ok(address !== factory.address && address !== template.address);
    assert.ok(Number.isInteger(createdAtBlock) && createdAtBlock >= enumeration.fromBlock && createdAtBlock <= enumeration.toBlock);
    assert.deepEqual(capture.request[i], { jsonrpc: '2.0', id: i, method: 'eth_getCode', params: [address, base.block] });
    for (const rows of [capture.response, capture.crossCheckResponse]) {
      assert.equal(rows[i].id, i);
      assert.equal(rows[i].result, runtime, address + ' differs from the factory runtime');
    }
  }

  const address = config.sample;
  const abi = [{ type: 'receive', stateMutability: 'payable' }];
  const preserved = {
    ...bundle, address, runtimeHash, abi,
    factoryAddress: factory.address,
    compilerProvenance: { ...bundle.compilerProvenance,
      analysis: 'Compiler and sources belong to SplitMain. The receive ABI follows from the empty-calldata branch of the emitted runtime.' }
  };
  const sourceUri = '/evidence/catalog/sources/' + key + '-' + hash(preserved).slice(0, 16) + '.json';
  const contract = {
    id: key, name: 'SplitWallet proxy', address, storageAddress: address, chainId: 1,
    compiler: factory.compiler, compilerSha256: factory.compilerSha256, compilerSettings: factory.compilerSettings,
    sourceUri, sourceBundleHash: factory.sourceBundleHash, runtimeHash, abiHash: hash(abi), registryMatch: null,
    role: 'proxy surface', functionCount: 1, upgradeAuthority: null,
    onchain: { block: factory.onchain.block, blockHash: base.blockHash, runtimeHash,
      reads: [endpoint, crossCheckEndpoint].map((provider) => ({ endpoint: provider, runtimeHash })) },
    routing: { kind: 'direct', note: 'Empty calldata emits ReceiveETH here. All nonempty calls delegate to SplitWallet.' },
    walletInstances: { file: config.file, count: config.count, implementation: template.id, factory: factory.id }
  };
  const node = { id: nodeId, name: 'receive', contract: 'Clones', contractId: key, kind: 'receive',
    visibility: 'external', sourcePath, startLine: 76, endLine: 93, source, modifiers: [], edges: [] };
  const callable = { id: nodeId, contractId: key, name: 'receive', signature: 'receive()', selector: null,
    mutability: 'payable', nodeId, inputs: [] };
  return { preserved, contract, node, callable };
}
