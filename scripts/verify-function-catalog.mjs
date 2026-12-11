import { readFile, readdir } from 'node:fs/promises';
import path from 'node:path';
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { eip1167Callable, eip1167Reads, eip1167Target } from './catalog-eip1167.mjs';
import { FunctionFragment, Interface, keccak256 } from 'ethers';

// Usage: node scripts/verify-function-catalog.mjs [--dir <catalogDir>] (default public/evidence/catalog).
const frontend = fileURLToPath(new URL('../', import.meta.url));
// POA_EVIDENCE_DIR: the evidence root (default public/evidence), so the public poa-evidence repo runs the same checks.
const evidenceRoot = process.env.POA_EVIDENCE_DIR ? path.resolve(process.env.POA_EVIDENCE_DIR) : path.join(frontend, 'public/evidence');
const dirFlag = process.argv.indexOf('--dir');
if (dirFlag >= 0 && !process.argv[dirFlag + 1]) throw new Error('--dir needs a catalog directory');
const dir = dirFlag >= 0 ? path.resolve(process.argv[dirFlag + 1]) : path.join(evidenceRoot, 'catalog');
const cache = new Map();
const read = (file) => {
  if (!cache.has(file)) cache.set(file, readFile(path.join(dir, file), 'utf8').then(JSON.parse));
  return cache.get(file);
};
const digest = (bytes) => createHash('sha256').update(bytes).digest('hex');
const manifest = await read('manifest.json');
for (const [file, expected] of Object.entries(manifest.files)) assert.equal(digest(await readFile(path.join(dir, file))), expected, file);
const index = await read('index.json');
assert.equal(index.schemaVersion, 'poa-function-catalog-index-v1');
assert.deepEqual(index.protocols.map((p) => p.id).sort(), ['aave', 'aavev2', 'aavev4', 'acrossv3', 'alchemixv2', 'angletransmuter', 'arbitrum-bridge', 'balancer', 'balancerv3', 'base-bridge', 'circle-cctp-v2', 'compound', 'compoundv2', 'convex', 'cooler', 'cow', 'defisaver', 'eigenlayer', 'entrypoint-v08', 'ethena', 'etherfi', 'euler', 'falcon', 'fluid', 'frankencoin', 'frax', 'fxprotocol', 'gearbox', 'infinifi', 'inversefirm', 'kelp', 'lagoon', 'layerzero-v2', 'lido', 'liquidcollective', 'liquityv1', 'liquityv2', 'llamapay', 'm0', 'maple', 'mellow', 'meth', 'morpho', 'nexusmutual', 'obol', 'origin', 'pendle', 'polygon-pos-bridge', 'pooltogetherv5', 'pyth-core-evm', 're', 'renzo', 'reserve', 'resolv', 'rocketpool', 'sablierlockup', 'safe', 'seaport-v16', 'silo', 'sky', 'spark', 'ssv', 'stader', 'stargate-v2', 'superfluid', 'superformv1', 'swell', 'symbiotic', 'theo', 'tokemak', 'uma-oov3', 'uniswap', 'uniswapv2', 'uniswapv3', 'uniswapx-v2', 'upshift', 'usdt0', 'veda', 'wbeth', 'zerox-exchange-proxy']);
const pinned = await read('pinned-state.json');
// Per-catalog block (backward compatible): every catalog is checked at the manifest block unless the manifest lists it in
// protocolBlocks ({ <protocolId>: { snapshotBlock, snapshotHash } }), which then names that catalog's own block. A
// protocolBlocks entry must differ from the manifest block, so a stray block mismatch still fails.
const protocolBlocks = manifest.protocolBlocks ?? {};
const blockOf = (id) => protocolBlocks[id] ?? manifest;
for (const [id, b] of Object.entries(protocolBlocks)) {
  assert.ok(index.protocols.some((p) => p.id === id), `${id}: protocolBlocks names no catalog`);
  assert.ok(/^0x[0-9a-f]+$/.test(b.snapshotBlock) && /^0x[0-9a-f]{64}$/.test(b.snapshotHash), `${id}: protocolBlocks entry needs snapshotBlock and snapshotHash as hex`);
  assert.notEqual(b.snapshotHash, manifest.snapshotHash, `${id}: protocolBlocks entry equals the manifest block; remove it`);
}
const responses = (state) => new Map(state.response.map((r) => [r.id, r]));
// Pinned reads: the base file, then extension files (pinned-state-<id>-<date>.json) whose base is the manifest block, or
// the block that protocolBlocks names for <id>. Each set records its block hash; a catalog uses only the sets at its block.
const pinnedSets = [{ file: 'pinned-state.json', blockHash: manifest.snapshotHash, labels: pinned.labels, request: pinned.request, rpc: responses(pinned) }];
for (const file of (await readdir(dir)).filter((f) => /^pinned-state-.+\.json$/.test(f)).sort()) {
  const ext = await read(file);
  assert.ok(manifest.files[file], `${file}: pinned-state extension is not in the manifest`);
  const extensionOf = /^pinned-state-(.+)-\d{4}-\d{2}-\d{2}\.json$/.exec(file)?.[1];
  const own = protocolBlocks[extensionOf];
  assert.ok(ext.base?.blockHash === manifest.snapshotHash || (own && ext.base?.blockHash === own.snapshotHash && ext.base?.block === own.snapshotBlock), `${file}: base block hash differs from the manifest snapshot${own ? ' and from protocolBlocks' : ''}`);
  const rpc = responses(ext);
  // An extension at its catalog's own block reads that block only (state reads) and records its hash from the block read.
  if (ext.base.blockHash !== manifest.snapshotHash) {
    for (const q of ext.request) {
      const at = { eth_getCode: q.params?.[1], eth_getStorageAt: q.params?.[2], eth_call: q.params?.[1], eth_getBlockByNumber: q.params?.[0] }[q.method];
      if (q.method in { eth_getCode: 1, eth_getStorageAt: 1, eth_call: 1, eth_getBlockByNumber: 1 }) assert.equal(at, own.snapshotBlock, `${file}: request ${q.id} (${q.method}) is not at ${own.snapshotBlock}`);
      if (q.method === 'eth_getLogs') assert.ok(Number(BigInt(q.params[0].toBlock)) <= Number(BigInt(own.snapshotBlock)), `${file}: request ${q.id} (eth_getLogs) reads past ${own.snapshotBlock}`);
    }
    const blockRead = ext.labels.findIndex((l) => l.kind === 'block');
    assert.equal(rpc.get(ext.request[blockRead]?.id)?.result?.hash, own.snapshotHash, `${file}: block read hash differs from protocolBlocks`);
  }
  // Two providers or nothing: every primary response needs a cross-check response from the second endpoint.
  assert.ok(Array.isArray(ext.crossCheckResponse) && ext.crossCheckResponse.length > 0, `${file}: pinned-state extension has no cross-check response`);
  const crossIds = new Set(ext.crossCheckResponse.map((r) => r.id));
  for (const id of rpc.keys()) assert.ok(crossIds.has(id), `${file}: request ${id} has no cross-check response from ${ext.crossCheckEndpoint}`);
  for (const cross of ext.crossCheckResponse) {
    assert.ok(rpc.has(cross.id), `${file}: cross-check response ${cross.id} has no primary response`);
    assert.deepEqual(cross.result, rpc.get(cross.id).result, `${file}: request ${cross.id} differs between ${ext.endpoint} and ${ext.crossCheckEndpoint}`);
  }
  pinnedSets.push({ file, blockHash: ext.base.blockHash, block: ext.base.block, labels: ext.labels, request: ext.request, rpc, endpoint: ext.endpoint, crossCheckEndpoint: ext.crossCheckEndpoint, cross: new Map(ext.crossCheckResponse.map((r) => [r.id, r])) });
}
// The pinned sets of the catalog being verified (those at its block); all of them unless the catalog has its own block.
let catalogSets = pinnedSets;
/** The pinned response of the first label (base, then extensions) that matches, or null. */
const pinnedRead = (match) => {
  for (const set of catalogSets) {
    const i = set.labels.findIndex(match);
    if (i >= 0) return { label: set.labels[i], response: set.rpc.get(set.request?.[i]?.id ?? i) ?? null };
  }
  return null;
};
// Interface resolutions at the pinned block (scripts/resolve-external-calls.mjs), the reference for getter-at-block edges.
const externalCalls = JSON.parse(await readFile(path.join(evidenceRoot, 'supplements/external-calls.v1.json'), 'utf8')).protocols ?? {};
const word = (hex) => '0x' + String(hex).slice(-40).toLowerCase();
const EIP1967_IMPLEMENTATION_SLOT = '0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc';
const EIP1967_BEACON_SLOT = '0xa3f0ad74e5423aebfd80d3ef4346578335a9a72aeaee59ff6cb3582b35133d50';
let functions = 0; let nodes = 0; let bindings = 0;
for (const protocol of index.protocols) {
  const catalog = await read(path.basename(protocol.dataUrl));
  assert.equal(catalog.id, protocol.id); assert.equal(catalog.buildId, protocol.buildId);
  assert.equal(protocol.primaryRuntimeHash, catalog.contracts[0].runtimeHash);
  assert.equal(digest(JSON.stringify({ ...catalog, buildId: '' })), catalog.buildId, 'Snapshot content drifted');
  assert.equal(catalog.functions.length, protocol.functionCount); assert.equal(catalog.contracts.length, protocol.contractCount);
  // Superseded builds are no longer checked against pinned reads; they must still match their recorded buildId.
  for (const old of protocol.supersedes ?? []) {
    const earlier = await read(path.basename(old.dataUrl));
    assert.equal(earlier.buildId, old.buildId, `${old.dataUrl}: buildId differs from the supersedes entry`);
    assert.equal(digest(JSON.stringify({ ...earlier, buildId: '' })), earlier.buildId, `${old.dataUrl}: superseded build content drifted`);
  }
  const block = blockOf(catalog.id);
  const snapshotBlock = Number(BigInt(block.snapshotBlock));
  assert.equal(catalog.snapshotHash, block.snapshotHash); assert.equal(catalog.snapshotBlock, snapshotBlock, `${catalog.id}: snapshotBlock differs from its block`); assert.ok(catalog.version && catalog.buildId.length === 64);
  assert.equal(new Set(catalog.functions.map((f) => f.id)).size, catalog.functions.length, 'Duplicate callable ID');
  catalogSets = pinnedSets.filter((s) => s.blockHash === block.snapshotHash);
  const cloneReads = eip1167Reads(catalogSets, catalog.id, block.snapshotBlock);
  const clones = catalog.contracts.filter((c) => c.routing?.kind === 'eip1167-proxy');
  const contractsById = new Map(catalog.contracts.map((c) => [c.id, c]));
  const functionsById = new Map(catalog.functions.map((f) => [f.id, f]));
  assert.deepEqual(clones.map((c) => c.address).sort(), [...cloneReads.keys()].sort(), `${catalog.id}: EIP-1167 catalog addresses differ from pinned captures`);
  const configuredClones = new Map();
  if (clones.length || catalog.id === 'superformv1') {
    const config = JSON.parse(await readFile(path.join(frontend, `scripts/catalog-sources/${catalog.id}.json`), 'utf8'));
    for (const { address, implementation } of config.eip1167Clones) {
      assert.ok(!configuredClones.has(address), `${catalog.id}: duplicate configured EIP-1167 clone ${address}`);
      configuredClones.set(address, implementation);
    }
    assert.deepEqual([...configuredClones.keys()].sort(), [...cloneReads.keys()].sort(), `${catalog.id}: EIP-1167 config addresses differ from pinned captures`);
    if (catalog.id === 'superformv1') assert.equal(clones.length, 503, 'superformv1: pinned EIP-1167 inventory must contain 503 clones');
    assert.equal(contractsById.size, catalog.contracts.length, `${catalog.id}: duplicate contract ID`);
    assert.equal(new Set(catalog.contracts.map((c) => c.address)).size, catalog.contracts.length, `${catalog.id}: duplicate deployment address`);
  }
  const implementationOf = (proxy) => catalog.contracts.find((c) => c.id !== proxy.id && ((c.role === 'implementation' && c.storageAddress === proxy.address) || (c.routing?.kind === 'implementation' && c.routing.proxies.some((p) => p.address.toLowerCase() === proxy.address))));
  // EIP-1167 clones recorded as instances of their template class (eip1167Instances; Tokemak): each member's runtime is
  // read on two providers in the named pinned-state extension, is the canonical EIP-1167 proxy of this contract, and
  // its hash is the recorded one. A clone is never also a catalog contract or a member of two classes.
  const cloneMembers = new Set();
  for (const contract of catalog.contracts.filter((c) => c.eip1167Instances)) {
    const { file, count, members } = contract.eip1167Instances;
    assert.ok(manifest.files[file] && /^pinned-state-.+\.json$/.test(file), `${contract.id}: clone instance file ${file} is not a pinned-state extension in the manifest`);
    const set = catalogSets.find((s) => s.file === file);
    assert.ok(set.endpoint && set.crossCheckEndpoint && set.endpoint !== set.crossCheckEndpoint, `${contract.id}: clone instances need two distinct providers`);
    assert.equal(members.length, count, `${contract.id}: clone instance count`);
    assert.ok(contract.routing?.kind === 'direct' && contract.storageAddress === contract.address, `${contract.id}: clone instances belong to a direct template contract`);
    for (const m of members) {
      assert.ok(!cloneMembers.has(m.address) && !catalog.contracts.some((c) => c.address === m.address), `${contract.id}: clone ${m.address} is listed twice or is a catalog contract`);
      cloneMembers.add(m.address);
      const i = set.labels.findIndex((l) => l.kind === 'eip1167-instance' && l.protocol === catalog.id && l.address === m.address);
      assert.ok(i >= 0, `${contract.id}: clone ${m.address} has no capture in ${file}`);
      const request = set.request[i];
      assert.equal(request.method, 'eth_getCode'); assert.deepEqual(request.params, [m.address, block.snapshotBlock], `${m.address}: clone capture address or block`);
      const code = set.rpc.get(request.id)?.result;
      assert.equal(set.cross.get(request.id)?.result, code, `${m.address}: clone runtime differs between providers`);
      assert.equal(eip1167Target(code), contract.address, `${m.address}: clone runtime does not name ${contract.id}`);
      assert.equal(keccak256(code), m.runtimeHash, `${m.address}: clone runtime hash`);
      assert.deepEqual(m.reads, [{ endpoint: set.endpoint, runtimeHash: m.runtimeHash }, { endpoint: set.crossCheckEndpoint, runtimeHash: m.runtimeHash }], `${m.address}: clone runtime reads`);
    }
  }
  for (const contract of catalog.contracts) {
    const source = await read(contract.sourceUri.replace('/evidence/catalog/', ''));
    assert.equal(source.runtimeObservedAtBlock, true, `${contract.id}: runtime not observed at pinned block`);
    const code = pinnedRead((l) => l.kind === 'runtime' && l.address.toLowerCase() === contract.address);
    const clone = contract.routing?.kind === 'eip1167-proxy';
    if (clone) {
      const { address, id, routing } = contract;
      const captured = cloneReads.get(address);
      const implementation = configuredClones.get(address);
      assert.equal(routing.implementation.contractId, implementation, `${id}: EIP-1167 route differs from configured implementation`);
      const template = contractsById.get(implementation);
      assert.ok(template?.role === 'direct contract' && template.routing?.kind === 'direct' && template.storageAddress === template.address, `${id}: EIP-1167 target is not a direct catalog implementation`);
      assert.equal(routing.implementation.address, template.address, `${id}: EIP-1167 routing address differs from implementation`);
      assert.equal(captured.target, template.address, `${id}: embedded EIP-1167 target differs from implementation`);
      assert.equal(contract.runtimeHash, captured.runtimeHash, `${id}: EIP-1167 runtime hash differs from captured code`);
      assert.equal(contract.role, 'proxy surface', `${id}: EIP-1167 role`);
      assert.equal(id, address, `${id}: EIP-1167 ID must be its address`);
      assert.equal(contract.storageAddress, address, `${id}: EIP-1167 storage must be its address`);
      assert.equal(contract.chainId, 1, `${id}: EIP-1167 chain ID`);
      assert.equal(contract.registryMatch, null, `${id}: EIP-1167 source registry match belongs to the implementation`);
      assert.equal(contract.sourceVerification, undefined, `${id}: EIP-1167 source verification belongs to the implementation`);
      assert.ok(manifest.files[contract.sourceUri.replace('/evidence/catalog/', '')], `${id}: EIP-1167 template source is missing from the manifest`);
      for (const field of ['sourceUri', 'sourceBundleHash', 'compiler', 'compilerSha256', 'abiHash']) assert.equal(contract[field], template[field], `${id}: EIP-1167 implementation ${field} differs`);
      assert.equal(source.address.toLowerCase(), template.address, `${id}: EIP-1167 source address differs from implementation`);
      assert.equal(source.runtimeHash, template.runtimeHash, `${id}: EIP-1167 source runtime differs from implementation`);
      assert.equal(digest(JSON.stringify(source.abi)), contract.abiHash, `${id}: EIP-1167 implementation ABI hash differs`);
      assert.deepEqual(contract.onchain?.reads, captured.reads, `${id}: EIP-1167 runtime reads differ from capture`);
      const templateFunctions = catalog.functions.filter((f) => f.contractId === template.id);
      assert.equal(templateFunctions.length, contract.functionCount, `${id}: EIP-1167 callable count differs from implementation`);
      for (const fn of templateFunctions) {
        const expected = eip1167Callable(fn, address);
        assert.deepEqual(functionsById.get(expected.id), expected, `${id}: EIP-1167 callable differs from implementation for ${fn.signature}`);
        assert.equal(catalog.nodes[fn.nodeId]?.contractId, template.id, `${id}: EIP-1167 source node belongs to another contract`);
      }
    } else {
      assert.ok(code?.response?.result, `${contract.id}: pinned runtime capture missing`);
      // storeRuntime "hash" (capture): the read is stored as the keccak256 of the returned code.
      assert.equal(code.label.stored === 'keccak256' ? code.response.result : keccak256(code.response.result), contract.runtimeHash, `${contract.id}: runtime hash differs from captured code`);
      assert.equal(source.runtimeHash, contract.runtimeHash);
    }
    // A proxy is paired with its own implementation (storageAddress or routing), never the first one listed.
    const slot = pinnedRead((l) => l.kind === 'implementation' && l.address.toLowerCase() === contract.address);
    const implementation = implementationOf(contract);
    if (slot) {
      assert.ok(implementation, `${contract.id}: no catalog implementation is paired with this proxy`);
      assert.ok(slot.response?.result, `${contract.id}: pinned implementation slot read missing`);
      assert.equal(word(slot.response.result), implementation.address, `${contract.id}: pinned EIP-1967 implementation ${word(slot.response.result)} differs from the catalog implementation ${implementation.id} (${implementation.address})`);
    }
    if (contract.routing?.kind === 'eip1967-proxy') {
      const routed = contract.routing.implementation;
      const expected = routed.contractId === null ? routed.address.toLowerCase() : implementation?.address;
      assert.ok(routed.contractId === null || (implementation && implementation.id === routed.contractId), `${contract.id}: routing implementation ${routed.contractId} is not the paired catalog implementation ${implementation?.id}`);
      assert.equal(routed.address.toLowerCase(), expected, `${contract.id}: routing implementation address differs from the catalog implementation`);
      assert.equal(String(contract.routing.slot).toLowerCase(), EIP1967_IMPLEMENTATION_SLOT, `${contract.id}: routing slot ${contract.routing.slot} is not the EIP-1967 implementation slot`);
      assert.ok(contract.routing.reads.length > 0, `${contract.id}: routing has no implementation slot reads`);
      for (const r of contract.routing.reads) assert.equal(word(r.value), expected, `${contract.id}: implementation slot read from ${r.endpoint} differs`);
    }
    if (contract.onchain) {
      assert.equal(contract.onchain.block, snapshotBlock, `${contract.id}: onchain block ${contract.onchain.block} is not the pinned block ${snapshotBlock}`);
      assert.equal(String(contract.onchain.blockHash).toLowerCase(), block.snapshotHash.toLowerCase(), `${contract.id}: onchain block hash differs from the catalog block`);
      assert.ok(contract.onchain.reads.length > 0, `${contract.id}: onchain has no reads`);
      assert.equal(contract.onchain.runtimeHash, contract.runtimeHash, `${contract.id}: onchain runtime hash differs`);
      for (const r of contract.onchain.reads) assert.equal(r.runtimeHash, contract.runtimeHash, `${contract.id}: runtime hash read from ${r.endpoint} differs`);
    }
    if (contract.onchain?.reads) assert.ok(new Set(contract.onchain.reads.map((r) => r.endpoint)).size >= 2, `${contract.id}: onchain reads come from fewer than two endpoints`);
    if (contract.routing?.kind === 'aragon-proxy' || contract.routing?.kind === 'owned-upgradeability-proxy') {
      // aragonOS proxy or Nexus Mutual OwnedUpgradeabilityProxy: implementation() names the paired catalog implementation on two providers.
      const r = contract.routing;
      assert.ok(implementation && implementation.id === r.implementation.contractId && implementation.address === r.implementation.address, `${contract.id}: aragon proxy implementation ${r.implementation.contractId} is not the paired catalog implementation`);
      assert.ok(new Set(r.reads.map((x) => x.endpoint)).size >= 2, `${contract.id}: implementation() reads come from fewer than two endpoints`);
      for (const x of r.reads) assert.equal(word(x.value), r.implementation.address, `${contract.id}: implementation() read from ${x.endpoint} differs`);
    }
    if (contract.routing?.kind === 'proxy-class' && contract.routing.beacon?.reads) {
      // A beacon proxy class with its beacon slot reads on routing.beacon (Lido): the sample's beacon slot names a catalog beacon whose implementation() is the class implementation.
      const r = contract.routing;
      assert.equal(catalog.contracts.find((c) => c.id === r.beacon.contractId)?.address, r.beacon.address, `${contract.id}: beacon ${r.beacon.contractId} is not a catalog contract`);
      const pinnedBeacon = pinnedRead((l) => l.kind === 'beacon' && l.address.toLowerCase() === contract.address);
      assert.equal(word(pinnedBeacon?.response?.result), r.beacon.address, `${contract.id}: pinned beacon slot read differs from the routing`);
      assert.ok(new Set(r.beacon.reads.map((x) => x.endpoint)).size >= 2, `${contract.id}: beacon slot reads come from fewer than two endpoints`);
      for (const x of r.beacon.reads) assert.equal(word(x.value), r.beacon.address, `${contract.id}: beacon slot read from ${x.endpoint} differs`);
    }
    if (contract.routing?.kind === 'proxy-class') {
      // A proxy class (Safe): one sample instance whose slot 0 names a catalog singleton, read from two providers.
      // A beacon class: the sample's implementation comes from the beacon's implementation(), read from two providers.
      const r = contract.routing;
      // An implementation address is the catalog contract's own, or one of its deployment-class (same-source) deployments.
      for (const impl of r.implementations) {
        const c = catalog.contracts.find((x) => x.id === impl.contractId);
        assert.ok(c && (c.address === impl.address || (c.routing?.kind === 'deployment-class' && c.routing.instances.some((d) => d.address === impl.address))), `${contract.id}: proxy-class implementation ${impl.contractId} is not a catalog contract at ${impl.address}`);
      }
      assert.ok(r.implementations.some((i) => i.contractId === r.sample.implementation.contractId && i.address === r.sample.implementation.address), `${contract.id}: sample implementation is not one of the class implementations`);
      assert.equal(r.sample.address, contract.address, `${contract.id}: sample address differs from the contract address`);
      assert.ok(new Set(r.sample.reads.map((x) => x.endpoint)).size >= 2, `${contract.id}: slot 0 reads come from fewer than two endpoints`);
      for (const x of r.sample.reads) assert.equal(word(x.value), r.sample.implementation.address, `${contract.id}: slot 0 read from ${x.endpoint} differs`);
      // Safe classes keep the singleton in slot 0; an EIP-1967 class (routing.slot) in the implementation slot; a beacon
      // class names its beacon in the beacon slot, and the beacon's implementation() names the class implementation.
      const eip1967Class = String(r.slot).toLowerCase() === EIP1967_IMPLEMENTATION_SLOT;
      const beaconClass = String(r.slot).toLowerCase() === EIP1967_BEACON_SLOT;
      // An enumerated EIP-1967 class (Aave, Euler) reads its sample at kind 'proxy-class-implementation'.
      const enumerated = r.instances?.method === 'enumeration';
      // A beacon class whose implementation() is a configured extraRead (Lido) keeps its beacon slot reads on routing.beacon.
      const beaconCall = beaconClass && !r.sample.beaconSlotReads;
      const pinnedSlot = beaconCall
        ? pinnedRead((l) => l.kind === 'call' && l.method === 'implementation' && l.contract === r.beacon.contractId && catalog.contracts.find((c) => c.id === l.contract)?.address === r.beacon.address)
        : pinnedRead((l) => l.kind === (beaconClass ? 'beacon-implementation' : eip1967Class ? (enumerated ? 'proxy-class-implementation' : 'implementation') : 'safe-singleton') && l.address.toLowerCase() === contract.address);
      assert.equal(word(pinnedSlot?.response?.result), r.sample.implementation.address, `${contract.id}: pinned slot 0 read differs from the routing`);
      if (beaconClass) {
        assert.equal(catalog.contracts.find((c) => c.id === r.beacon?.contractId)?.address, r.beacon?.address, `${contract.id}: beacon ${r.beacon?.contractId} is not a catalog contract at ${r.beacon?.address}`);
        const beaconSlot = pinnedRead((l) => l.kind === 'beacon' && l.address.toLowerCase() === contract.address);
        assert.equal(word(beaconSlot?.response?.result), r.beacon.address, `${contract.id}: pinned beacon slot read differs from the routing`);
        if (!beaconCall) assert.equal(pinnedSlot.label.beacon, r.beacon.address, `${contract.id}: implementation() was not read from the routing beacon`);
        const beaconSlotReads = beaconCall ? r.beacon.reads : r.sample.beaconSlotReads;
        assert.ok(new Set(beaconSlotReads.map((x) => x.endpoint)).size >= 2, `${contract.id}: beacon slot reads come from fewer than two endpoints`);
        for (const x of beaconSlotReads) assert.equal(word(x.value), r.beacon.address, `${contract.id}: beacon slot read from ${x.endpoint} differs`);
      }
      if (r.instances?.source === 'list') {
        // Listed instances (sameCode): same runtime, and a class implementation in the EIP-1967 slot (or a class
        // singleton in slot 0 for a Safe class), both pinned reads.
        assert.equal(r.instances.count, r.instances.members.length + 1, `${contract.id}: instance count is not the listed members plus the sample`);
        for (const m of r.instances.members) {
          const code = pinnedRead((l) => l.kind === 'same-code-runtime' && l.instance === m.address && l.address.toLowerCase() === contract.address);
          assert.equal(keccak256(code?.response?.result ?? '0x'), contract.runtimeHash, `${contract.id}: instance ${m.address} runtime differs`);
          const slot = pinnedRead((l) => l.kind === (eip1967Class ? 'instance-implementation' : 'instance-safe-singleton') && l.instance === m.address && l.address.toLowerCase() === contract.address);
          assert.ok(r.implementations.some((i) => i.address === m.implementation?.address), `${contract.id}: instance ${m.address} implementation is not a class implementation`);
          assert.equal(word(slot?.response?.result), m.implementation.address, `${contract.id}: instance ${m.address} pinned implementation slot differs`);
          assert.ok(new Set([...m.runtimeReads, ...m.slotReads].map((x) => x.endpoint)).size >= 2, `${contract.id}: instance ${m.address} reads come from fewer than two endpoints`);
        }
      } else if (enumerated) {
        // Enumerated at the pinned block on two providers: every member's runtime equals this class's, and its
        // implementation slot names one of the class implementations.
        assert.ok(manifest.files[r.instances.file], `${contract.id}: instance count file ${r.instances.file} is not in the manifest`);
        const ext = await read(r.instances.file);
        const counted = ext.instanceCounts?.find((c) => c.key === contract.id);
        assert.equal(counted?.total, r.instances.count, `${contract.id}: instance count differs from ${r.instances.file}`);
        assert.equal(counted.members.length, counted.total, `${contract.id}: enumerated members do not add up`);
        const extRpc = responses(ext);
        const at = (kind, address) => { const i = ext.labels.findIndex((l) => l.kind === kind && l.enumeration === counted.enumeration && l.address === address); return i >= 0 ? extRpc.get(ext.request[i].id)?.result : undefined; };
        // Member runtimes (exact, or outside the sample's immutable ranges; stored code or its keccak256): verifyEnumeration.
        await verifyEnumeration(contract, r.instances, {});
        const byImplementation = {};
        for (const [address, , , implementation] of counted.members) {
          assert.equal(word(at('instance-implementation', address)), implementation, `${contract.id}: member ${address} implementation slot differs`);
          const impl = r.implementations.find((x) => x.address === implementation);
          assert.ok(impl, `${contract.id}: member ${address} implementation ${implementation} is not a class implementation`);
          byImplementation[impl.contractId] = (byImplementation[impl.contractId] ?? 0) + 1;
        }
        assert.deepEqual(byImplementation, r.instances.byImplementation, `${contract.id}: instances by implementation differ from the enumeration`);
      } else if (r.instances) {
        assert.ok(Number.isInteger(r.instances.count) && r.instances.count >= 0, `${contract.id}: instance count`);
        assert.ok(manifest.files[r.instances.file], `${contract.id}: instance count file ${r.instances.file} is not in the manifest`);
        const counted = (await read(r.instances.file)).instanceCounts?.find((c) => c.key === contract.id);
        assert.equal(counted?.total, r.instances.count, `${contract.id}: instance count differs from ${r.instances.file}`);
        assert.equal(counted.windows.reduce((n, w) => n + w[2], 0), counted.total, `${contract.id}: instance count windows do not add up`);
        if (r.instances.sampleCreated !== undefined) {
          assert.equal(counted.factoryAddress, r.instances.factory.address, `${contract.id}: instance count factory differs`);
          assert.equal(counted.sample, contract.address, `${contract.id}: instance count sample differs`);
          assert.equal(counted.sampleCreated, true, `${contract.id}: sample missing from factory creation events`);
        }
      }
    }
    if (contract.routing?.kind === 'instance-class' && contract.routing.factory) {
      // A factory-counted instance class (Morpho): one sample instance that the catalog factory's isX getter confirms (two providers) and whose
      // address is among the counted creation events.
      const r = contract.routing;
      assert.equal(catalog.contracts.find((c) => c.id === r.factory.contractId)?.address, r.factory.address, `${contract.id}: instance-class factory ${r.factory.contractId} is not a catalog contract at ${r.factory.address}`);
      assert.equal(r.sample.address, contract.address, `${contract.id}: sample address differs from the contract address`);
      assert.ok(new Set(r.sample.factoryCheck.reads.map((x) => x.endpoint)).size >= 2, `${contract.id}: factory check reads come from fewer than two endpoints`);
      for (const x of r.sample.factoryCheck.reads) assert.equal(BigInt(x.value), 1n, `${contract.id}: ${r.factory.contractId}.${r.sample.factoryCheck.method}(sample) read from ${x.endpoint} is not true`);
      const pinnedCheck = pinnedRead((l) => l.kind === 'instance-factory-check' && l.address.toLowerCase() === contract.address);
      assert.equal(BigInt(pinnedCheck?.response?.result ?? 0), 1n, `${contract.id}: pinned factory check read differs from the routing`);
      if (r.instances) {
        assert.ok(Number.isInteger(r.instances.count) && r.instances.count >= 1, `${contract.id}: instance count`);
        assert.ok(manifest.files[r.instances.file], `${contract.id}: instance count file ${r.instances.file} is not in the manifest`);
        const counted = (await read(r.instances.file)).instanceCounts?.find((c) => c.key === contract.id);
        assert.equal(counted?.total, r.instances.count, `${contract.id}: instance count differs from ${r.instances.file}`);
        assert.equal(counted.windows.reduce((n, w) => n + w[2], 0), counted.total, `${contract.id}: instance count windows do not add up`);
        assert.equal(counted.factoryAddress, r.factory.address, `${contract.id}: instance count factory differs`);
        assert.equal(counted.sampleCreated, true, `${contract.id}: the sample is not among the counted creation events`);
      }
    }
    if (contract.routing?.kind === 'beacon-proxy-class') {
      // A beacon proxy class (Euler BeaconProxy): the sample's beacon slot names the catalog beacon, whose implementation()
      // names the catalog implementation, each read from two providers and present in the pinned reads.
      const r = contract.routing;
      assert.equal(catalog.contracts.find((c) => c.id === r.beacon.contractId)?.address, r.beacon.address, `${contract.id}: beacon ${r.beacon.contractId} is not a catalog contract at ${r.beacon.address}`);
      assert.equal(catalog.contracts.find((c) => c.id === r.implementation.contractId)?.address, r.implementation.address, `${contract.id}: implementation ${r.implementation.contractId} is not a catalog contract at ${r.implementation.address}`);
      assert.equal(r.sample.address, contract.address, `${contract.id}: sample address differs from the contract address`);
      for (const [reads, expected, kind] of [[r.sample.beaconReads, r.beacon.address, 'beacon'], [r.sample.implementationReads, r.implementation.address, 'beacon-implementation']]) {
        assert.ok(new Set(reads.map((x) => x.endpoint)).size >= 2, `${contract.id}: ${kind} reads come from fewer than two endpoints`);
        for (const x of reads) assert.equal(word(x.value), expected, `${contract.id}: ${kind} read from ${x.endpoint} differs`);
        assert.equal(word(pinnedRead((l) => l.kind === kind && l.address.toLowerCase() === contract.address)?.response?.result), expected, `${contract.id}: pinned ${kind} read differs from the routing`);
      }
      await verifyEnumeration(contract, r.instances, { beacon: r.beacon.address, implementation: null });
    }
    if (contract.routing?.kind === 'instance-class' && !contract.routing.factory) await verifyEnumeration(contract, contract.routing.instances, { beacon: null, implementation: '0x0000000000000000000000000000000000000000' });
    if (contract.addressRead) {
      assert.ok(new Set(contract.addressRead.reads.map((x) => x.endpoint)).size >= 2, `${contract.id}: addressRead from fewer than two endpoints`);
      for (const x of contract.addressRead.reads) assert.equal(word(x.value), contract.address, `${contract.id}: ${contract.addressRead.method} read from ${x.endpoint} does not name this contract`);
      assert.equal(word(pinnedRead((l) => l.kind === 'address-read' && l.key === contract.id)?.response?.result), contract.address, `${contract.id}: pinned ${contract.addressRead.method} read differs`);
    }
    if (contract.routing?.kind === 'deployment-class') {
      // One source deployed at several addresses: each other deployment shares the sample's verified sources and was
      // read from two providers at the pinned block.
      for (const d of contract.routing.instances) {
        assert.equal(d.sourcesSha256, contract.routing.sample.sourcesSha256, `${contract.id}: same-source deployment ${d.address} has other sources`);
        assert.ok(new Set(d.reads.map((x) => x.endpoint)).size >= 2, `${contract.id}: same-source deployment ${d.address} read from fewer than two endpoints`);
        const code = pinnedRead((l) => l.kind === 'same-source-runtime' && l.key === contract.id && l.address.toLowerCase() === d.address);
        assert.ok(code?.response?.result, `${contract.id}: no pinned runtime read of same-source deployment ${d.address}`);
        assert.equal(code.label.stored === 'keccak256' ? code.response.result : keccak256(code.response.result), d.runtimeHash, `${contract.id}: same-source deployment ${d.address} runtime hash differs from the pinned read`);
        for (const x of d.reads) assert.equal(x.runtimeHash, d.runtimeHash, `${contract.id}: same-source deployment ${d.address} read from ${x.endpoint} differs`);
      }
    }
    if (contract.sameCode) {
      // Other deployments of exactly this runtime: pinned two-provider runtime reads, EIP-1967 slot zero.
      assert.equal(contract.sameCode.count, contract.sameCode.members.length + 1, `${contract.id}: sameCode count`);
      for (const m of contract.sameCode.members) {
        const code = pinnedRead((l) => l.kind === 'same-code-runtime' && l.instance === m.address && l.address.toLowerCase() === contract.address);
        assert.equal(keccak256(code?.response?.result ?? '0x'), contract.runtimeHash, `${contract.id}: sameCode ${m.address} runtime differs`);
        assert.ok(new Set(m.runtimeReads.map((x) => x.endpoint)).size >= 2, `${contract.id}: sameCode ${m.address} reads come from fewer than two endpoints`);
      }
    }
    if (contract.routing?.kind === 'singleton') for (const c of contract.routing.proxyClasses) assert.equal(catalog.contracts.find((x) => x.id === c.contractId)?.routing?.kind, 'proxy-class', `${contract.id}: singleton class ${c.contractId} is not a proxy class`);
    for (const r of contract.slotReads ?? []) for (const x of r.reads) if (r.expect === 'zero') assert.match(String(x.value), /^0x0*$/, `${contract.id}: slot ${r.slot} read from ${x.endpoint} is not zero`);
    for (const r of (contract.slotReads ?? []).filter((s) => s.names)) {
      assert.equal(catalog.contracts.find((c) => c.id === r.names.contractId)?.address, r.names.address, `${contract.id}: slot ${r.slot} names ${r.names.contractId}, which is not a catalog contract at ${r.names.address}`);
      for (const x of r.reads) assert.equal(word(x.value), r.names.address, `${contract.id}: slot ${r.slot} read from ${x.endpoint} does not name ${r.names.contractId}`);
    }
    for (const r of (contract.slotReads ?? []).filter((s) => s.expectKey)) {
      assert.equal(catalog.contracts.find((c) => c.id === r.expectKey)?.address, r.expectAddress, `${contract.id}: slot ${r.slot} expects ${r.expectKey}, which is not a catalog contract at ${r.expectAddress}`);
      for (const x of r.reads) assert.equal(word(x.value), r.expectAddress, `${contract.id}: slot ${r.slot} read from ${x.endpoint} does not name ${r.expectKey}`);
    }
    assert.equal(digest(JSON.stringify(source.sources)), contract.sourceBundleHash);
    const declared = source.abi.filter((f) => ['function', 'fallback', 'receive'].includes(f.type));
    const actual = catalog.functions.filter((f) => f.contractId === contract.id);
    // A linked library's ABI can write contract-typed parameters by contract name, which ethers cannot parse: such an entry is
    // compared as written (build-function-catalog.mjs keeps that signature; its selector is keccak256 of it). Struct and enum
    // parameters are written by their type name, as solc does for library selectors (Reserve, 2026-12-05).
    const sighash = (entry) => { try { return FunctionFragment.from(entry).format('sighash'); } catch (error) { if (contract.role !== 'linked library') throw error; return `${entry.name}(${entry.inputs.map((p) => (/^(struct|enum) /.test(p.internalType ?? '') ? p.internalType.replace(/^(struct|enum) /, '') : p.type)).join(',')})`; } };
    for (const f of actual) assert.ok(declared.some((entry) => entry.type === 'function' ? sighash(entry) === f.signature : `${entry.type}()` === f.signature), `${f.signature}: not in preserved ABI`);
    for (const f of actual.filter((x) => x.selector)) assert.equal(f.selector, keccak256(Buffer.from(f.signature)).slice(0, 10), `${f.signature}: selector`);
    assert.equal(contract.functionCount, actual.length);
    if (contract.role === 'selector-routed facet' && contract.routing?.kind === 'selector-getter-facet') {
      // A facet routed by the router's getter (facetAddress(bytes4)): every catalog function's pinned read names this facet.
      for (const f of actual) {
        const query = pinnedRead((l) => l.kind === 'facet-route' && l.router === contract.routing.router.address && l.selector === f.selector);
        assert.equal(word(query?.response?.result), contract.address, `${contract.id}: ${f.signature} is not routed to this facet at the pinned block`);
        assert.ok(contract.routing.selectors.includes(f.selector), `${contract.id}: ${f.signature} is not in the routing selectors`);
      }
    } else if (contract.role === 'selector-routed facet') {
      for (const f of actual) {
        const query = pinnedRead((l) => l.kind === 'pendle-selector' && l.selector === f.selector);
        assert.ok(query?.response?.result, 'Unresolved routed selector');
        assert.equal(word(query.response.result), contract.address, `${f.signature}: wrong active facet`);
      }
    }
    if (!['selector-routed facet', 'extension delegate'].includes(contract.role)) assert.equal(actual.length, declared.length, `${contract.id}: callable ABI inventory incomplete`);
  }
  if (['lido', 'eigenlayer'].includes(catalog.id)) {
    // A read labelled with its target contract (`to`, newer captures) is decoded with its own ABI (`abiKey`) and checked
    // against the config's versionTemplate; an older unlabelled read is the <id>-implementation's.
    const config = JSON.parse(await readFile(path.join(frontend, `scripts/catalog-sources/${catalog.id}.json`), 'utf8'));
    const query = pinnedRead((l) => l.kind === 'protocol-version' && l.protocol === catalog.id && l.to !== undefined && l.to === config.versionRead?.to)
      ?? pinnedRead((l) => l.kind === 'protocol-version' && l.protocol === catalog.id && l.to === undefined);
    const target = catalog.contracts.find((c) => c.id === (query.label.abiKey ?? `${catalog.id}-implementation`));
    const source = await read(target.sourceUri.replace('/evidence/catalog/', ''));
    const value = String(new Interface(source.abi).decodeFunctionResult(query.label.method, query.response.result)[0]);
    assert.equal(catalog.version, query.label.to ? config.versionTemplate.replace('{value}', value) : catalog.id === 'lido' ? `stETH core · revision ${value}` : `${value} · StrategyManager`);
  }
  // Upgrade records (capture extraReads kind upgrade-event): a successful receipt whose log of the proxy names the catalog
  // implementation, and the proxy's Upgraded logs over contiguous windows from the previous catalog block to this block:
  // exactly one, in that transaction. Both providers agree on every response (checked above for every extension).
  const upgrades = new Map();
  for (const set of catalogSets.filter((s) => s.file.startsWith(`pinned-state-${catalog.id}-`))) for (const [i, label] of set.labels.entries()) {
    if (!['upgrade-receipt', 'upgrade-log'].includes(label.kind)) continue;
    const request = set.request[i]; const result = set.rpc.get(request.id)?.result;
    const proxy = catalog.contracts.find((c) => c.id === label.contract); const implementation = catalog.contracts.find((c) => c.id === label.expectKey);
    assert.ok(proxy && implementation, `${catalog.id}: ${label.kind} names ${label.contract} / ${label.expectKey}, which is not in the catalog`);
    assert.equal(implementation.storageAddress, proxy.address, `${label.contract}: upgrade record is not about the proxy of ${label.expectKey}`);
    const names = (log) => log.address.toLowerCase() === proxy.address && log.topics[0] === label.topic0 && word(log.topics[1]) === implementation.address;
    if (label.kind === 'upgrade-receipt') {
      assert.equal(request.method, 'eth_getTransactionReceipt'); assert.deepEqual(request.params, [label.tx]);
      assert.ok(result.status === '0x1' && result.transactionHash === label.tx && Number(BigInt(result.blockNumber)) === label.block, `${label.tx}: upgrade receipt is not a successful transaction in block ${label.block}`);
      assert.ok(result.logs.some(names), `${label.tx}: receipt has no ${label.event} log of ${label.contract} naming ${label.expectKey}`);
      upgrades.set(`${label.contract} ${label.event}`, { ...upgrades.get(`${label.contract} ${label.event}`), label, receipt: true, windows: upgrades.get(`${label.contract} ${label.event}`)?.windows ?? [] });
    } else {
      const to = Number(BigInt(request.params[0].toBlock));
      assert.equal(request.method, 'eth_getLogs'); assert.deepEqual(request.params[0].topics, [label.topic0]);
      assert.equal(request.params[0].address.toLowerCase(), proxy.address, `${label.contract}: upgrade-log window address`);
      assert.ok(Number(BigInt(request.params[0].fromBlock)) === label.fromBlock && to === label.toBlock, `${label.contract}: upgrade-log window range`);
      const entry = upgrades.get(`${label.contract} ${label.event}`) ?? { label, windows: [] };
      entry.windows.push({ from: label.fromBlock, to, logs: result }); upgrades.set(`${label.contract} ${label.event}`, entry);
    }
  }
  // A catalog at its own block (protocolBlocks) replaces an earlier build, so it must carry the upgrade record, and the log
  // windows must start at the block of the build it supersedes (the first entry of its supersedes list).
  const previousBuild = protocolBlocks[catalog.id] ? protocol.supersedes?.[0] : undefined;
  const previousBlock = previousBuild ? (await read(path.basename(previousBuild.dataUrl))).snapshotBlock : undefined;
  if (protocolBlocks[catalog.id]) {
    assert.ok(previousBlock, `${catalog.id}: a catalog in protocolBlocks must name the build it supersedes`);
    assert.ok(upgrades.size > 0, `${catalog.id}: a catalog in protocolBlocks needs an upgrade record (upgrade-receipt and upgrade-log reads)`);
  }
  for (const [name, entry] of upgrades) {
    assert.ok(entry.receipt && entry.windows.length, `${catalog.id}: ${name}: upgrade record needs the receipt and log windows`);
    entry.windows.sort((a, b) => a.from - b.from);
    if (previousBlock !== undefined) {
      assert.equal(entry.windows[0].from, previousBlock, `${name}: upgrade-log windows start at ${entry.windows[0].from}, not at the superseded build block ${previousBlock}`);
      assert.ok(entry.label.block > previousBlock && entry.label.block <= snapshotBlock, `${name}: upgrade block ${entry.label.block} is not after ${previousBlock} and up to ${snapshotBlock}`);
    }
    entry.windows.forEach((w, n) => n && assert.equal(w.from, entry.windows[n - 1].to + 1, `${name}: upgrade-log windows are not contiguous`));
    assert.equal(entry.windows.at(-1).to, snapshotBlock, `${name}: upgrade-log windows end at ${entry.windows.at(-1).to}, not at the catalog block ${snapshotBlock}`);
    const logs = entry.windows.flatMap((w) => w.logs);
    assert.ok(logs.length === 1 && logs[0].transactionHash === entry.label.tx && Number(BigInt(logs[0].blockNumber)) === entry.label.block, `${name}: expected exactly one log, in ${entry.label.tx}, found ${logs.length}`);
  }
  // PoolAddressesProvider getters and reserve-token implementation slots (Aave, and the Aave V3 fork Spark) name the
  // catalog contracts. An extension's reads belong to the protocol it is named for (pinned-state-<id>-<date>.json).
  for (const set of catalogSets.filter((s) => s.file.startsWith(`pinned-state-${catalog.id}-`))) for (const [i, label] of set.labels.entries()) {
    if (!['aave-address', 'reserve-token-implementation'].includes(label.kind)) continue;
    const expected = catalog.contracts.find((c) => c.id === label.expectKey);
    const result = set.rpc.get(set.request?.[i]?.id ?? i)?.result;
    assert.ok(expected, `${catalog.id}: ${label.getter ?? label.token} expects ${label.expectKey}, which is not in the catalog`);
    assert.equal(word(result), expected.address, `${catalog.id}: ${label.getter ?? label.token} at the pinned block is ${word(result)}, not ${label.expectKey}`);
  }
  if (catalog.id === 'aave') {
    // The version is the Pool's POOL_REVISION read at the pinned block.
    const query = pinnedRead((l) => l.kind === 'protocol-version' && l.protocol === 'aave');
    const pool = catalog.contracts.find((c) => c.id === 'aave-implementation');
    const poolSource = await read(pool.sourceUri.replace('/evidence/catalog/', ''));
    if (query || catalog.contracts.length > 2) {
      assert.ok(query?.response?.result, 'aave: POOL_REVISION read missing');
      const revision = String(new Interface(poolSource.abi).decodeFunctionResult(query.label.method, query.response.result)[0]);
      assert.equal(catalog.version, `V3 · Pool revision ${revision}`, 'aave: version differs from the pinned POOL_REVISION');
    }
    // Every linked library is linked by the Pool implementation at the same address.
    const linked = Object.values(poolSource.compiler?.compilerSettings?.libraries ?? {}).flatMap((byName) => Object.values(byName)).map((a) => String(a).toLowerCase());
    for (const contract of catalog.contracts.filter((c) => c.role === 'linked library' || c.routing?.kind === 'linked-library')) {
      assert.ok(linked.includes(contract.address), `aave: linked library ${contract.id} (${contract.address}) is not in aave-implementation compilerSettings.libraries`);
    }
    // Two-provider reads: at least two distinct endpoints per contract, all agreeing (agreement is checked above).
    for (const contract of catalog.contracts.filter((c) => c.onchain?.reads)) {
      assert.ok(new Set(contract.onchain.reads.map((r) => r.endpoint)).size >= 2, `aave: ${contract.id} onchain reads come from fewer than two endpoints`);
      if (contract.routing?.kind === 'eip1967-proxy') assert.ok(new Set(contract.routing.reads.map((r) => r.endpoint)).size >= 2, `aave: ${contract.id} slot reads come from fewer than two endpoints`);
    }
    // Interface calls resolved at the pinned block (getter-at-block) agree with supplements/external-calls.v1.json:
    // the target is that file's code address (implementation ?? address) for the edge's interface, and every
    // interface the file resolves to a catalog contract has such edges.
    const resolvedCalls = Object.entries(externalCalls.aave ?? {}).filter(([, c]) => c.kind === 'resolved');
    const codeOf = (c) => (c.implementation ?? c.address).toLowerCase();
    const seenInterfaces = new Set();
    for (const node of Object.values(catalog.nodes)) for (const edge of node.edges) {
      if (edge.basis?.via !== 'getter-at-block') continue;
      const iface = /#aave\.(\w+) /.exec(edge.basis.evidence ?? '')?.[1];
      const entry = (externalCalls.aave ?? {})[iface];
      assert.ok(entry?.kind === 'resolved', `${node.id}: getter-at-block edge names ${iface}, which external-calls.v1.json does not resolve`);
      assert.equal(edge.basis.address, codeOf(entry), `${node.id}: getter-at-block address for ${iface} differs from external-calls.v1.json`);
      assert.equal(edge.deployedTarget?.address, codeOf(entry), `${node.id}: deployedTarget for ${iface} differs from external-calls.v1.json`);
      seenInterfaces.add(iface);
    }
    // Interfaces left dynamic on purpose (scripts/catalog-sources/aave.json interfacesNotResolved) need a limitation line.
    const notResolved = JSON.parse(await readFile(path.join(frontend, 'scripts/catalog-sources/aave.json'), 'utf8')).interfacesNotResolved ?? [];
    for (const x of notResolved) {
      assert.ok(!seenInterfaces.has(x.interface), `aave: ${x.interface} is listed as not resolved but has getter-at-block edges`);
      if (catalog.contracts.length > 2) assert.ok(catalog.limitations.some((l) => l.startsWith(`${x.interface} calls are not resolved`)), `aave: no limitation states why ${x.interface} is not resolved`);
    }
    for (const [iface, c] of resolvedCalls) {
      if (notResolved.some((x) => x.interface === iface)) continue;
      if (catalog.contracts.some((x) => x.address === codeOf(c))) assert.ok(seenInterfaces.has(iface), `aave: ${iface} resolves to a catalog contract in external-calls.v1.json but no edge records it`);
    }
  }
  for (const f of catalog.functions) {
    assert.ok(f.nodeId && catalog.nodes[f.nodeId], `${protocol.name}: source binding missing for ${f.signature}`);
    assert.ok(catalog.contracts.some((c) => c.id === f.contractId));
  }
  for (const node of Object.values(catalog.nodes)) {
    const contract = catalog.contracts.find((c) => c.id === node.contractId);
    const source = await read(contract.sourceUri.replace('/evidence/catalog/', ''));
    const lines = source.sources[node.sourcePath].content.split('\n').slice(node.startLine - 1, node.endLine).join('\n');
    assert.ok(lines.includes(node.source), `${node.id}: source span differs from preserved compiler source`);
    for (const edge of node.edges) {
      assert.ok(edge.target === null || catalog.nodes[edge.target], `${node.id}: orphan dependency`);
      if (edge.deployedTarget) {
        const target = catalog.contracts.find((c) => c.id === edge.deployedTarget.contractId);
        assert.ok(target, `${node.id}: deployedTarget contract ${edge.deployedTarget.contractId} is not in the catalog`);
        assert.equal(edge.deployedTarget.address.toLowerCase(), target.address, `${node.id}: deployedTarget address differs from ${target.id}`);
        assert.ok(edge.deployedTarget.nodeId === null || catalog.nodes[edge.deployedTarget.nodeId], `${node.id}: deployedTarget node ${edge.deployedTarget.nodeId} missing`);
      }
      if (edge.basis?.kind === 'external-resolved' && edge.basis.via === 'linked-library') {
        const libraries = Object.values(source.compiler?.compilerSettings?.libraries ?? {}).flatMap((byName) => Object.values(byName)).map((a) => String(a).toLowerCase());
        assert.ok(libraries.includes(edge.basis.address.toLowerCase()), `${node.id}: linked library ${edge.basis.address} is not in ${contract.id} compilerSettings.libraries`);
      }
    }
  }
  for (const report of catalog.reports) {
    const envelope = await read(report.candidateUrl.replace('/evidence/catalog/', ''));
    assert.equal(envelope.candidate.publicationState, 'candidate'); assert.equal(envelope.validation.valid, true);
    assert.equal(envelope.candidate.origin.contentSha256, report.sha256);
    assert.ok(envelope.candidate.blockers.some((b) => b.code === 'firm_attestation_missing'));
    assert.equal(digest(report.dateCitation.quote), report.dateCitation.quoteSha256);
    for (const claim of envelope.candidate.claims) assert.ok(!claim.evidenceLevel.includes('firm_attested'));
  }
  for (const [id, scope] of Object.entries(catalog.bindings)) {
    assert.ok(catalog.nodes[id]);
    for (const binding of scope) {
      const report = catalog.reports.find((r) => r.id === binding.reportId);
      assert.equal(binding.level, 'documented_file_scope'); assert.equal(binding.citation.documentSha256, report.sha256);
      assert.equal(digest(binding.citation.quote), binding.citation.quoteSha256);
      assert.equal(path.basename(catalog.nodes[id].sourcePath), binding.file);
    }
  }
  // Older builds kept reachable: present, hash-pinned in the manifest and content-addressed by their own buildId.
  for (const old of [...(protocol.supersedes ?? []), ...(catalog.supersedes ?? [])]) {
    const file = path.basename(old.dataUrl);
    assert.ok(manifest.files[file], `${catalog.id}: superseded build ${file} is not in the manifest`);
    const prior = await read(file);
    assert.equal(prior.buildId, old.buildId, `${catalog.id}: superseded build ${file} has another buildId`);
    assert.equal(digest(JSON.stringify({ ...prior, buildId: '' })), prior.buildId, `${catalog.id}: superseded build ${file} content drifted`);
  }
  functions += catalog.functions.length; nodes += Object.keys(catalog.nodes).length; bindings += Object.keys(catalog.bindings).length;
}
/**
 * An enumerated class (instance class or beacon proxy class): the count file is in the manifest, its members add up,
 * every member has its pinned runtime and slot reads, and each member's runtime matches the class sample (exactly, or
 * outside the sample's immutable ranges: the sample's masked hash is recomputed from its pinned runtime).
 */
async function verifyEnumeration(contract, instances, expect) {
  assert.equal(instances?.method, 'enumeration', `${contract.id}: no enumeration`);
  assert.ok(manifest.files[instances.file], `${contract.id}: instance count file ${instances.file} is not in the manifest`);
  const ext = await read(instances.file);
  const counted = ext.instanceCounts?.find((c) => c.key === contract.id);
  assert.equal(counted?.total, instances.count, `${contract.id}: instance count differs from ${instances.file}`);
  assert.equal(counted.members.length, counted.total, `${contract.id}: enumerated members do not add up`);
  const extRpc = responses(ext);
  const at = (kind, address) => { const i = ext.labels.findIndex((l) => l.kind === kind && l.enumeration === counted.enumeration && l.address === address); return i >= 0 ? { label: ext.labels[i], result: extRpc.get(ext.request[i].id)?.result } : null; };
  const masked = counted.compare === 'outside-immutables';
  if (masked) {
    const sample = Buffer.from(pinnedRead((l) => l.kind === 'runtime' && l.address.toLowerCase() === contract.address).response.result.slice(2), 'hex');
    for (const [start, length] of counted.immutableRanges) if (start + length <= sample.length) sample.fill(0, start, start + length);
    assert.equal(keccak256(sample), counted.sampleMaskedRuntimeHash, `${contract.id}: sample masked runtime hash differs`);
  }
  for (const [address, , , implementation, runtimeHash, maskedHash] of counted.members) {
    const code = at('instance-runtime', address);
    assert.ok(code?.result, `${contract.id}: member ${address} has no pinned runtime read`);
    const stored = code.label.stored === 'keccak256' ? code.result : keccak256(code.result);
    if (masked) {
      assert.equal(stored, runtimeHash, `${contract.id}: member ${address} runtime hash differs from its pinned read`);
      assert.equal(maskedHash, counted.sampleMaskedRuntimeHash, `${contract.id}: member ${address} masked runtime differs from the class sample`);
    } else assert.equal(stored, contract.runtimeHash, `${contract.id}: member ${address} runtime differs from the class runtime`);
    assert.equal(word(at('instance-implementation', address)?.result), implementation, `${contract.id}: member ${address} implementation slot differs`);
    if (expect.implementation) assert.equal(implementation, expect.implementation, `${contract.id}: member ${address} has an implementation slot, but the class is not a proxy`);
    if (expect.beacon) assert.equal(word(at('instance-beacon', address)?.result), expect.beacon, `${contract.id}: member ${address} beacon slot differs from the class beacon`);
  }
}
console.log(`Verified ${index.protocols.length} exact protocol builds, ${functions} callable entries, ${nodes} source nodes and ${bindings} scope references, including manifest hashes, ABI completeness, source spans, candidate gates and pinned facet routes, with ${pinnedSets.length - 1} pinned-state extension files.`);
