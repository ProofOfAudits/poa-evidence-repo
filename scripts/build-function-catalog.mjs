import { readFile, writeFile, readdir, mkdir } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { createHash } from 'node:crypto';
import assert from 'node:assert/strict';
import { Interface, FunctionFragment, keccak256 } from 'ethers';
import { loadCatalogSources } from './catalog-sources.mjs';

// Usage: node scripts/build-function-catalog.mjs <collectionDir> [--only <protocolId>]
// --only rebuilds one plan; every other protocol keeps its committed index entry and files untouched.
const frontend = fileURLToPath(new URL('../', import.meta.url));
const dir = path.resolve(process.argv[2]);
const onlyFlag = process.argv.indexOf('--only');
if (onlyFlag >= 0 && !process.argv[onlyFlag + 1]) throw Error('--only needs a protocol id');
const only = onlyFlag >= 0 ? process.argv[onlyFlag + 1] : null;
const rebuilds = (id) => !only || only.split(',').includes(id);
const out = path.join(frontend, 'public/evidence/catalog');
await mkdir(path.join(out, 'sources'), { recursive: true });
const read = async (file) => JSON.parse(await readFile(path.join(dir, file), 'utf8'));
const hash = (x) => createHash('sha256').update(typeof x === 'string' || Buffer.isBuffer(x) ? x : JSON.stringify(x)).digest('hex');
const sourceConfigs = await loadCatalogSources();
// Interface resolutions at the pinned block (scripts/resolve-external-calls.mjs); getter-at-block edges must agree with it.
const externalCallsFile = 'supplements/external-calls.v1.json';
const externalCalls = JSON.parse(await readFile(path.join(frontend, 'public/evidence', externalCallsFile), 'utf8')).protocols ?? {};
const reports = await read('report-summaries.json');
const pinned = await read('pinned-state.json');
const results = new Map(pinned.response.map((r) => [r.id, r]));
assert.equal(results.get(pinned.labels.findIndex((l) => l.kind === 'chain')).result, '0x1');
// Pinned reads: the base file first, then extension files (pinned-state-<id>-<date>.json) on the same block.
const extensionFiles = (await readdir(dir)).filter((f) => /^pinned-state-.+\.json$/.test(f)).sort();
const snapshotConfigs = sourceConfigs.filter((config) => config.snapshot);
const snapshotFiles = new Map(snapshotConfigs.map((config) => [config.pinnedExtension, config]));
const protocolSnapshots = Object.fromEntries(snapshotConfigs.map((config) => [config.id, config.pinnedExtension]));
const pinnedSets = [{ file: 'pinned-state.json', endpoint: pinned.endpoint, labels: pinned.labels, request: pinned.request, rpc: results, cross: null }];
for (const file of extensionFiles) {
  const ext = await read(file);
  const snapshot = snapshotFiles.get(file)?.snapshot ?? pinned.block;
  assert.equal(ext.base.block, snapshot.number, `${file}: block number differs`);
  assert.equal(ext.base.blockHash, snapshot.hash, `${file}: block hash differs`);
  const cross = new Map((ext.crossCheckResponse ?? []).map((r) => [r.id, r]));
  const rpc = new Map(ext.response.map((r) => [r.id, r]));
  for (const [id, r] of cross) assert.deepEqual(r.result, rpc.get(id)?.result, `${file}: request ${id} differs between providers`);
  pinnedSets.push({ file, endpoint: ext.endpoint, crossCheckEndpoint: ext.crossCheckEndpoint, labels: ext.labels, request: ext.request, rpc, cross, instanceCounts: (ext.instanceCounts ?? []).map((c) => ({ ...c, file })) });
}
const baseSets = pinnedSets.filter((set) => !snapshotFiles.has(set.file));
function protocolReads(config) {
  if (!config.snapshot) return baseSets;
  const selected = pinnedSets.find((set) => set.file === config.pinnedExtension);
  assert.ok(selected, `${config.id}: missing capture for its configured snapshot`);
  return [selected];
}
/** The first pinned read (base, then extensions) whose label matches: { label, result, crossResult, set }. */
function pinnedRead(match, sets = baseSets) {
  for (const set of sets) {
    const i = set.labels.findIndex(match);
    if (i >= 0) { const id = set.request[i].id; return { label: set.labels[i], result: set.rpc.get(id)?.result, crossResult: set.cross?.get(id)?.result, set }; }
  }
  return null;
}
const routes = new Map();
const versions = {};
for (const [i, label] of pinned.labels.entries()) {
  if (label.kind === 'pendle-selector' && results.get(i)?.result) routes.set(label.selector, '0x' + results.get(i).result.slice(-40).toLowerCase());
}
// Version reads (label kind protocol-version) decoded with the configured ABI; the first matching set wins.
for (const config of sourceConfigs) {
  if (!config.versionRead || !rebuilds(config.id)) continue;
  // A read labelled with the configured target (`to`, recorded by newer captures) wins over an older read of the same
  // method on another contract (the base capture's EigenLayer read is StrategyManager.version()).
  const sets = protocolReads(config);
  const found = pinnedRead((l) => l.kind === 'protocol-version' && l.protocol === config.id && l.method === config.versionRead.method && l.to === config.versionRead.to, sets)
    ?? pinnedRead((l) => l.kind === 'protocol-version' && l.protocol === config.id && l.method === config.versionRead.method && l.to === undefined, sets);
  assert.ok(found?.result, `${config.id}: no pinned ${config.versionRead.method} read`);
  const snapshot = await read(`${config.versionRead.abiKey}.json`);
  versions[config.id] = String(new Interface(snapshot.abi).decodeFunctionResult(config.versionRead.method, found.result)[0]);
  if (config.versionRead.pattern) assert.match(versions[config.id], new RegExp(config.versionRead.pattern), `${config.id}: version ${versions[config.id]}`);
  if (config.versionRead.expect) assert.equal(versions[config.id], config.versionRead.expect, `${config.id}: ${config.versionRead.method} at the pinned block is not ${config.versionRead.expect}`);
}
const activeExtension = '0x' + results.get(pinned.labels.findIndex((l) => l.kind === 'comet-extension')).result.slice(-40).toLowerCase();
const plans = sourceConfigs.map((config) => ({
  id: config.id, name: config.name, version: config.version ?? config.versionTemplate.replace('{value}', versions[config.id]),
  keys: config.contracts.map((e) => e.key), contracts: config.contracts, full: config.evidenceMode === 'full', doc: config.deploymentSource, source: config,
}));

function walk(value, fn, conditional = false) {
  if (!value || typeof value !== 'object') return;
  if (Array.isArray(value)) { for (const child of value) walk(child, fn, conditional); return; }
  const condition = conditional || ['IfStatement', 'Conditional', 'ForStatement', 'WhileStatement', 'DoWhileStatement'].includes(value.nodeType);
  fn(value, condition);
  for (const [key, child] of Object.entries(value)) if (key !== 'typeDescriptions') walk(child, fn, condition);
}
function kind(n) { return n.nodeType === 'ModifierDefinition' ? 'modifier' : n.nodeType === 'VariableDeclaration' ? 'getter' : n.kind ?? (n.isConstructor ? 'constructor' : n.name ? 'function' : 'fallback'); }

const index = { schemaVersion: 'poa-function-catalog-index-v1', generatedAt: pinned.capturedAt, protocols: [] };
const committedIndex = JSON.parse(await readFile(path.join(out, 'index.json'), 'utf8').catch(() => '{"protocols":[]}'));
// Older builds kept reachable from the new one (never deleted; the manifest keeps hashing them): config `supersedes`.
const astCache = new Map(); const librariesCache = new Map();
const readAst = (key) => { if (!astCache.has(key)) astCache.set(key, read(`ast/${key}.json`)); return astCache.get(key); };
const sha256Text = (text) => createHash('sha256').update(text, 'utf8').digest('hex');
const word = (hex) => '0x' + String(hex).slice(-40).toLowerCase();
// A runtime read stored as its keccak256 (capture with config storeRuntime "hash"), or the code itself.
const runtimeHashOf = (label, value) => (label?.stored === 'keccak256' ? value : keccak256(value));
for (const plan of plans) {
  if (!rebuilds(plan.id)) {
    const entry = committedIndex.protocols.find((p) => p.id === plan.id);
    assert.ok(entry, `${plan.id}: no committed index entry to keep`);
    index.protocols.push(entry);
    continue;
  }
  const block = plan.source.snapshot ?? pinned.block;
  const sets = protocolReads(plan.source);
  const extensions = sets.filter((set) => set.cross);
  const catalog = { schemaVersion: 'poa-function-catalog-v1', id: plan.id, name: plan.name, version: plan.version, buildId: '', collectedAt: pinned.capturedAt, snapshotBlock: Number(BigInt(block.number)), snapshotHash: block.hash, deploymentSource: plan.doc, contracts: [], functions: [], nodes: {}, bindings: {}, reports: [await primaryReport(plan)].filter(Boolean), limitations: [
    'Scope is the named code targets and their imported ABIs, not every deployment in this protocol family.',
    'Compiler AST edges are static possibilities. Conditional branches, interface targets and inline assembly do not prove execution.',
    'Source-registry identity and pinned runtime observations are not an independently reproduced audited build or released POA coverage.',
    'Public/external ABI entries may require roles, ownership, callbacks or particular contract state; no transaction is submitted here.',
    'Report-derived scope remains candidate evidence. Missing firm authentication, build linkage, exclusions and dependency applicability are not bypassed.',
  ] };
  if (!plan.full) catalog.limitations.push(...plan.source.limitations);
  const selectorsSeen = new Set();
  // Full-evidence plans: external library calls resolved after every key is indexed, and per-key selector indexes.
  const pendingLibraryCalls = []; const librarySelectors = new Map(); const basisCounts = {};
  const pendingInterfaceCalls = [];
  const configAddresses = new Map();
  if (plan.full) for (const e of plan.contracts) configAddresses.set(e.address.toLowerCase(), e.key);
  for (const key of plan.keys) {
    const snapshot = await read(`${key}.json`);
    const entry = plan.contracts.find((e) => e.key === key);
    assert.equal(snapshot.address.toLowerCase(), entry.address.toLowerCase(), `${key}: snapshot address differs from the config`);
    // Comet extension delegate: the base capture's USDC extensionDelegate() read, or (routedBy.at, another market proxy) a
    // two-provider extensionDelegate() read of that address in a pinned-state extension.
    if (entry.routedBy?.kind === 'comet-extension-delegate' && !entry.routedBy.at) assert.equal(snapshot.address.toLowerCase(), activeExtension);
    if (entry.routedBy?.kind === 'comet-extension-delegate' && entry.routedBy.at) {
      const found = pinnedRead((l) => l.kind === 'call' && l.method === 'extensionDelegate' && l.at === entry.routedBy.at.toLowerCase(), extensions);
      assert.ok(found?.result && found.crossResult !== undefined, `${key}: no two-provider extensionDelegate() read of ${entry.routedBy.at}`);
      for (const value of [found.result, found.crossResult]) assert.equal(word(value), snapshot.address.toLowerCase(), `${key}: extensionDelegate() of ${entry.routedBy.at} is ${word(value)}`);
    }
    // routedBy selector-getter: the selectors the router's getter names this facet for (two providers, capture facet-route).
    const getterRoutes = entry.routedBy?.kind === 'selector-getter' ? facetRoutes(entry, snapshot, extensions) : null;
    if (getterRoutes) assert.ok(getterRoutes.length, `${key}: the router's ${entry.routedBy.method} names this facet for no selector at the pinned block`);
    if (entry.routedBy?.kind === 'pendle-selector-storage') assert.ok([...routes.values()].includes(snapshot.address.toLowerCase()), `${key}: no selector routes to this facet at the pinned block`);
    const compiled = await read(`ast/${key}.json`);
    const provenance = await read(`ast/${key}.provenance.json`);
    // Split at the last colon: a source path can itself contain one (Truffle 'project:/contracts/...').
    const fqn = snapshot.compilation.fullyQualifiedName; const rootPath = fqn.slice(0, fqn.lastIndexOf(':')); const rootName = fqn.slice(fqn.lastIndexOf(':') + 1);
    const artifact = compiled.output.contracts[rootPath][rootName];
    const iface = new Interface(snapshot.abi);
    const compiledIface = new Interface(artifact.abi);
    assert.deepEqual(iface.fragments.filter((f) => f.type === 'function').map((f) => f.format('sighash')).sort(), compiledIface.fragments.filter((f) => f.type === 'function').map((f) => f.format('sighash')).sort(), `${key}: compiled ABI differs from registry ABI`);
    const runtimeRead = pinnedRead((l) => l.kind === 'runtime' && l.file === `${key}.json`, sets);
    const runtime = runtimeRead?.result;
    const registryRuntime = snapshot.runtimeBytecode?.onchainBytecode;
    if (runtime && runtimeRead.label.stored === 'keccak256') assert.equal(runtime, keccak256(registryRuntime), `${key}: registry runtime differs at pinned block`);
    else if (runtime) assert.equal(runtime.toLowerCase(), registryRuntime.toLowerCase(), `${key}: registry runtime differs at pinned block`);
    const identityRead = pinnedRead((l) => l.kind === 'implementation' && l.file === `${key}.json`, sets);
    // Sourcify's proxyResolution is recorded when the proxy was verified; a proxy upgraded since then must name its
    // configured proxyOf at the pinned block instead (two providers, capture-catalog-state 'implementation'). Without a
    // registry resolution (KernelProxy, a Blockscout snapshot) the configured proxyOf is the only expectation.
    if (identityRead) {
      const slotImpl = '0x' + identityRead.result.slice(-40).toLowerCase();
      const resolvedImpl = snapshot.proxyResolution?.implementations?.[0]?.address?.toLowerCase() ?? null;
      const configuredImpl = entry.proxyOf ? plan.contracts.find((e) => e.key === entry.proxyOf)?.address.toLowerCase() ?? null : null;
      assert.ok(resolvedImpl || configuredImpl, `${key}: implementation read without a registry resolution or proxyOf`);
      assert.ok(slotImpl === resolvedImpl || slotImpl === configuredImpl, `${key}: proxy implementation changed`);
    }
    if (snapshot.sourceRegistry?.name === 'blockscout') blockscoutRuntimeCheck(key, snapshot, artifact);
    const sourceHash = hash(compiled.input.sources);
    const role = entry.role;
    const contractId = key;
    const sourcePayload = { schemaVersion: 'poa-preserved-source-bundle-v1', address: snapshot.address, chainId: 1, source: snapshot.sourceUrl ?? snapshot.sourceRegistry?.url ?? (snapshot.registry === 'blockscout' ? snapshot.registryUrl : null) ?? `https://sourcify.dev/server/v2/contract/1/${snapshot.address}?fields=all`, compiler: snapshot.compilation, compilerProvenance: provenance, snapshotBlock: catalog.snapshotBlock, snapshotHash: catalog.snapshotHash, runtimeObservedAtBlock: Boolean(runtime), runtimeHash: registryRuntime ? keccak256(registryRuntime) : null, sourceBundleHash: sourceHash, abi: snapshot.abi, sources: compiled.input.sources };
    if (entry.compilerLibraryDispatch) {
      assert.equal(role, 'linked library');
      assert.equal(snapshot.abi.length, 0, `${key}: the compiler-only inventory is for legacy omitted ABIs`);
      sourcePayload.libraryMethodIdentifiers = artifact.evm.methodIdentifiers;
    }
    const sourceText = JSON.stringify(sourcePayload);
    const sourceFile = `${key}-${hash(sourceText).slice(0, 16)}.json`;
    const storageAddress = entry.storage === 'self' ? snapshot.address.toLowerCase() : plan.contracts.some((e) => e.key === entry.storage) ? (await read(`${entry.storage}.json`)).address.toLowerCase() : entry.storage;
    const contract = { id: contractId, name: rootName, address: snapshot.address.toLowerCase(), storageAddress, compiler: snapshot.compilation.compilerVersion, sourceUri: `/evidence/catalog/sources/${sourceFile}`, runtimeHash: registryRuntime ? keccak256(registryRuntime) : null, sourceBundleHash: sourceHash, registryMatch: snapshot.runtimeMatch ?? snapshot.match ?? null, role, functionCount: 0, compilerSha256: provenance.compilerSha256, abiHash: hash(snapshot.abi) };
    if (entry.deploymentState) contract.deploymentState = entry.deploymentState;
    if (plan.full) Object.assign(contract, await contractEvidence(plan, entry, snapshot, compiled, contract, extensions, block));
    catalog.contracts.push(contract);
    await writeFile(path.join(out, 'sources', sourceFile), sourceText);
    if (compiled.language === 'Vyper') { indexVyper(key, compiled, snapshot, catalog, contract, rootPath, rootName, plan.full ? basisCounts : null); continue; }
    const allNodes = new Map(); const definitions = new Map(); const contractNodes = new Map();
    for (const [sourcePath, source] of Object.entries(compiled.output.sources)) {
      walk(source.ast, (n) => { if (Number.isInteger(n.id)) allNodes.set(n.id, n); });
      for (const n of source.ast.nodes ?? []) {
        if (n.nodeType === 'ContractDefinition') {
          contractNodes.set(n.id, n);
          for (const member of n.nodes ?? []) definitions.set(member.id, { node: member, sourcePath, owner: n.name, library: n.contractKind === 'library' });
        } else definitions.set(n.id, { node: n, sourcePath, owner: '(file)', library: false });
      }
    }
    for (const [astId, def] of definitions) {
      const n = def.node;
      if (!['FunctionDefinition', 'ModifierDefinition'].includes(n.nodeType) && !(n.nodeType === 'VariableDeclaration' && n.stateVariable && n.visibility === 'public')) continue;
      const [start, length] = n.src.split(':').map(Number); const bytes = Buffer.from(compiled.input.sources[def.sourcePath].content);
      const source = bytes.subarray(start, start + length).toString('utf8');
      const startLine = bytes.subarray(0, start).toString('utf8').split('\n').length;
      catalog.nodes[`${key}:${astId}`] = { id: `${key}:${astId}`, name: n.name || kind(n), contract: def.owner, contractId, kind: kind(n), visibility: n.visibility ?? 'internal', sourcePath: def.sourcePath, startLine, endLine: startLine + source.split('\n').length - 1, source, modifiers: (n.modifiers ?? []).map((m) => m.modifierName.name ?? m.modifierName.namePath ?? 'modifier'), edges: [] };
      if (plan.full && def.library && n.nodeType === 'FunctionDefinition' && n.functionSelector) {
        if (!librarySelectors.has(key)) librarySelectors.set(key, new Map());
        librarySelectors.get(key).set(`${def.owner}:${n.functionSelector}`, `${key}:${astId}`);
      }
    }
    // Contract names in the root's linearization: an internal call into one of them (from another contract) is inherited.
    const rootBases = new Set(([...contractNodes.values()].find((n) => n.name === rootName && compiled.output.sources[rootPath].ast.nodes.includes(n))?.linearizedBaseContracts ?? []).map((id) => contractNodes.get(id)?.name));
    const linkedAddresses = snapshot.compilation.compilerSettings?.libraries ?? {};
    for (const [astId, def] of definitions) {
      const item = catalog.nodes[`${key}:${astId}`]; if (!item) continue;
      const seen = new Set();
      function edge(target, label, type, resolution, conditional, basis) {
        const identity = JSON.stringify([target, label, type, conditional]); if (seen.has(identity)) return; seen.add(identity);
        const record = { target, label, kind: type, resolution, conditional };
        if (plan.full) {
          record.basis = typeof basis === 'function' ? basis(record) : basis;
          const name = record.basis.kind === 'dynamic' ? `dynamic/${record.basis.reason}` : `${record.basis.kind}/${record.basis.via}`;
          basisCounts[name] = (basisCounts[name] ?? 0) + 1;
        }
        item.edges.push(record);
      }
      walk(def.node, (n, conditional) => {
        if (n.nodeType === 'ModifierInvocation') {
          const ref = n.modifierName.referencedDeclaration; const target = catalog.nodes[`${key}:${ref}`];
          edge(target?.id ?? null, n.modifierName.name ?? 'modifier', 'modifier', target ? 'static' : 'unresolved', conditional, target ? { kind: 'static-ast', via: 'modifier' } : { kind: 'dynamic', reason: 'unresolved-modifier' });
        }
        if (n.nodeType === 'InlineAssembly') edge(null, 'Assembly operations require runtime analysis', 'assembly', 'unresolved', conditional, { kind: 'dynamic', reason: 'assembly' });
        if (n.nodeType !== 'FunctionCall' || n.isTypeConversion || n.isStructConstructorCall || ['typeConversion', 'structConstructorCall'].includes(n.kind)) return;
        const expression = n.expression?.nodeType === 'FunctionCallOptions' ? n.expression.expression : n.expression;
        if (expression?.nodeType === 'NewExpression') {
          const created = contractNodes.get(expression.typeName?.referencedDeclaration);
          if (!created && expression.typeName?.nodeType !== 'UserDefinedTypeName') return;
          const constructor = created?.nodes?.find((n) => n.nodeType === 'FunctionDefinition' && kind(n) === 'constructor');
          const target = constructor ? catalog.nodes[`${key}:${constructor.id}`] : null;
          edge(target?.id ?? null, `new ${created?.name ?? expression.typeName?.name ?? 'contract'}`, 'contract creation', 'dynamic', conditional, { kind: 'static-ast', via: 'contract-creation' });
          return;
        }
        const reference = expression?.referencedDeclaration;
        const targetDef = definitions.get(reference); const target = catalog.nodes[`${key}:${reference}`];
        const member = expression?.memberName;
        if (['call', 'delegatecall', 'staticcall', 'send', 'transfer'].includes(member) && !target) { edge(null, member, member, 'dynamic', conditional, { kind: 'dynamic', reason: 'low-level-call' }); return; }
        if (['EventDefinition', 'ErrorDefinition', 'StructDefinition', 'EnumDefinition'].includes(targetDef?.node.nodeType)) return;
        if (!target || !targetDef) {
          const functionTyped = /^t_function_(internal|external)/.test(expression?.typeDescriptions?.typeIdentifier ?? '');
          if (functionTyped && !(Number.isInteger(reference) && reference < 0) && expression?.expression?.name !== 'abi') edge(null, member ?? expression?.name ?? 'function-valued expression', 'function pointer', 'dynamic', conditional, { kind: 'dynamic', reason: 'function-pointer' });
          return;
        }
        const typeIdentifier = expression?.typeDescriptions?.typeIdentifier ?? '';
        const external = Boolean(typeIdentifier.includes('external')) || !targetDef.node.body;
        edge(target.id, target.name, targetDef.library ? 'library' : external ? 'external interface' : 'internal call', external ? 'dynamic' : 'static', conditional, (record) => {
          const t = targetDef.node;
          if (targetDef.library) {
            // A public library function called from inside its own library is an internal jump, not a DELEGATECALL
            // (config libraryInternalSelfCalls; protocols built before the rule keep their committed dynamic edges).
            if (plan.source.libraryInternalSelfCalls && t.nodeType === 'FunctionDefinition' && t.functionSelector && t.body && !typeIdentifier.startsWith('t_function_delegatecall') && def.library && def.owner === targetDef.owner) return { kind: 'static-ast', via: 'library-internal' };
            if (t.nodeType === 'FunctionDefinition' && t.functionSelector) {
              // External/public library function: a DELEGATECALL to the library linked in this build's Sourcify settings.
              const address = linkedAddresses[targetDef.sourcePath]?.[targetDef.owner];
              if (!address) return { kind: 'dynamic', reason: 'unknown' };
              pendingLibraryCalls.push({ record, from: item.id, key, address: address.toLowerCase(), library: targetDef.owner, selector: t.functionSelector, delegatecall: typeIdentifier.startsWith('t_function_delegatecall') });
              return { kind: 'external-resolved', via: 'linked-library', address: address.toLowerCase(), evidence: `Sourcify compilerSettings.libraries of ${key}` };
            }
            if (t.nodeType === 'FunctionDefinition' && t.body && ['internal', 'private'].includes(t.visibility)) return { kind: 'static-ast', via: 'library-internal' };
            return { kind: 'dynamic', reason: 'unknown' };
          }
          // A call through an external function type goes to whatever address the expression holds. In code that runs
          // in the Pool's storage (the Pool and its linked libraries), an interface that external-calls.v1.json resolves
          // at the pinned block to a contract of this build is resolved to it (getter-at-block). The interface is the
          // receiver's static type (IVariableDebtToken(x).scaledTotalSupply() is IVariableDebtToken, not the declaring
          // IScaledBalanceToken). Every other interface call stays dynamic.
          if (typeIdentifier.includes('external')) {
            const receiver = /^contract (\w+)$/.exec(expression?.expression?.typeDescriptions?.typeString ?? '')?.[1] ?? targetDef.owner;
            const shared = (plan.source.interfacesNotResolved ?? []).some((x) => x.interface === receiver);
            const resolved = plan.source.interfaceResolution && entry.storage === plan.source.interfaceResolution.storage && !shared ? externalCalls[plan.id]?.[receiver] : null;
            const code = resolved?.kind === 'resolved' ? (resolved.implementation ?? resolved.address).toLowerCase() : null;
            const contractId = code ? configAddresses.get(code) : null;
            if (!contractId || !t.functionSelector) return { kind: 'dynamic', reason: 'interface-target' };
            pendingInterfaceCalls.push({ record, contractId, address: code, selector: t.functionSelector });
            return { kind: 'external-resolved', via: 'getter-at-block', address: code, evidence: `${externalCallsFile}#${plan.id}.${receiver} (${resolved.via})` };
          }
          // An internal call to a declaration without a body is a virtual call: the override is not resolved here.
          if (!t.body) return { kind: 'dynamic', reason: 'unknown' };
          return { kind: 'static-ast', via: targetDef.owner !== def.owner && rootBases.has(targetDef.owner) ? 'inherited' : 'internal' };
        });
      });
    }
    const root = [...contractNodes.values()].find((n) => n.name === rootName && compiled.output.sources[rootPath].ast.nodes.includes(n));
    const ordered = (root?.linearizedBaseContracts ?? []).flatMap((id) => (contractNodes.get(id)?.nodes ?? []).map((n) => definitions.get(n.id)).filter(Boolean));
    function canonicalType(n) {
      if (!n) return '?';
      if (n.nodeType === 'ElementaryTypeName') return n.name.replace(' payable', '').replace(/^uint$/, 'uint256').replace(/^int$/, 'int256');
      if (n.nodeType === 'ArrayTypeName') return `${canonicalType(n.baseType)}[${n.length?.value ?? ''}]`;
      if (n.nodeType === 'Mapping') return 'mapping';
      const declaration = allNodes.get(n.referencedDeclaration);
      if (declaration?.nodeType === 'ContractDefinition') return 'address';
      if (declaration?.nodeType === 'EnumDefinition') return 'uint8';
      if (declaration?.nodeType === 'UserDefinedValueTypeDefinition') return canonicalType(declaration.underlyingType);
      if (declaration?.nodeType === 'StructDefinition') return `(${declaration.members.map((p) => canonicalType(p.typeName)).join(',')})`;
      return '?';
    }
    // An extension delegate serves only the selectors its routing implementation does not define (the implementation's
    // fallback DELEGATECALLs the rest): routedBy.contract, or the implementation behind it when it is a proxy.
    let routedSelectors = selectorsSeen;
    if (role === 'extension delegate' && entry.routedBy?.contract) {
      const via = plan.contracts.find((e) => e.key === entry.routedBy.contract);
      const routedKey = via?.proxyOf ?? via?.key;
      assert.ok(routedKey && routedKey !== key, `${key}: routedBy.contract ${entry.routedBy.contract} is not configured`);
      routedSelectors = new Set(new Interface((await read(`${routedKey}.json`)).abi).fragments.filter((f) => f.type === 'function').map((f) => f.selector));
    }
    // A library's ABI writes contract-typed parameters by contract name (getStakedETHBalance(uint256,...,IEigenPodManager,...)),
    // which is also how solc computes a library function's selector; ethers cannot parse such a type, so the entry keeps the
    // signature as written and its selector is keccak256 of it (equal to the compiler AST functionSelector).
    // Reserve (2026-12-05): a library's struct and enum parameters are written by their (qualified) type name in the
    // selector too (RecollateralizationLibP1.prepareRecollateralizationTrade(TradingContext,Registry) = 0xba00555a, the
    // AST functionSelector), which the ABI's internalType records as "struct TradingContext" / "enum X".
    const libraryType = (p) => (/^(struct|enum) /.test(p.internalType ?? '') ? p.internalType.replace(/^(struct|enum) /, '') : p.type);
    const abiFunctions = snapshot.abi.filter((f) => f.type === 'function');
    const regularSignatures = abiFunctions.map((f) => {
      try { return FunctionFragment.from(f).format('sighash'); } catch { return null; }
    }).filter(Boolean);
    const useQualifiedLibraryTypes = role === 'linked library' && new Set(regularSignatures).size !== regularSignatures.length;
    const libraryFragment = (f) => {
      const written = `${f.name}(${f.inputs.map(libraryType).join(',')})`;
      const selector = keccak256(Buffer.from(written)).slice(0, 10);
      if (useQualifiedLibraryTypes) {
        const methods = compiled.output.contracts[rootPath][rootName].evm.methodIdentifiers;
        assert.equal(methods[written], selector.slice(2), `${key}: compiler method identifier for ${written}`);
      }
      return { type: 'function', name: f.name, inputs: f.inputs, stateMutability: f.stateMutability, format: () => written, selector };
    };
    const fragmentOf = (f) => {
      if (useQualifiedLibraryTypes) return libraryFragment(f);
      try { return FunctionFragment.from(f); } catch (error) {
        if (role !== 'linked library' || f.inputs.some((p) => p.type.startsWith('tuple') && !/^struct /.test(p.internalType ?? ''))) throw error;
        return libraryFragment(f);
      }
    };
    const callableAbi = snapshot.abi.filter((fragment) => ['function', 'fallback', 'receive'].includes(fragment.type));
    if (entry.fallbackDispatch) {
      const dispatch = entry.fallbackDispatch;
      const fragment = compiled.output.contracts[rootPath][dispatch.interface].abi.find((item) =>
        item.type === 'function' && FunctionFragment.from(item).format('sighash') === dispatch.signature);
      assert.ok(fragment, `${key}: missing compiler interface entry`);
      assert.ok(!iface.getFunction(dispatch.signature), `${key}: fallback dispatch repeats a declared function`);
      callableAbi.push(fragment);
    }
    for (const fragment of callableAbi.map((f) => f.type === 'function' ? fragmentOf(f) : f)) {
      const signature = fragment.type === 'function' ? fragment.format('sighash') : `${fragment.type}()`;
      const selector = fragment.type === 'function' ? fragment.selector : null;
      if (role === 'selector-routed facet' && getterRoutes && (!selector || !getterRoutes.includes(selector))) continue;
      if (role === 'selector-routed facet' && !getterRoutes && (!selector || routes.get(selector) !== snapshot.address.toLowerCase())) continue;
      if (role === 'extension delegate' && selector && routedSelectors.has(selector)) continue;
      if (selector) selectorsSeen.add(selector);
      let def;
      if (fragment.type === 'function') def = ordered.find((d) => d.node.functionSelector === selector.slice(2)) ?? ordered.find((d) => d.node.nodeType === 'VariableDeclaration' && d.node.visibility === 'public' && d.node.name === fragment.name) ?? ordered.find((d) => d.node.nodeType === 'FunctionDefinition' && `${d.node.name}(${(d.node.parameters?.parameters ?? []).map((p) => canonicalType(p.typeName)).join(',')})` === signature);
      else def = ordered.find((d) => d.node.nodeType === 'FunctionDefinition' && kind(d.node) === fragment.type);
      if (signature === entry.fallbackDispatch?.signature) {
        def = ordered.find((item) => item.owner === rootName && item.node.name === entry.fallbackDispatch.implementation);
        assert.ok(def, `${key}: missing dispatch implementation`);
      }
      const nodeId = def ? `${key}:${def.node.id}` : null;
      const getter = def?.node.nodeType === 'VariableDeclaration';
      const sourceNode = nodeId ? catalog.nodes[nodeId] : null;
      if (fragment.type === 'fallback' && entry.fallbackDispatch) {
        const override = ordered.find((item) => item.owner === rootName && item.node.name === '_fallback');
        const edge = sourceNode?.edges.find((item) => item.label === '_fallback' && item.kind === 'internal call');
        assert.ok(edge && override, `${key}: expected an inherited fallback with a concrete override`);
        edge.target = `${key}:${override.node.id}`;
      }
      const mutability = fragment.stateMutability ?? (fragment.payable ? 'payable' : getter ? 'view' : 'nonpayable');
      catalog.functions.push({ id: `${key}:${selector ?? fragment.type}`, contractId, name: fragment.name || fragment.type, signature, selector, mutability, nodeId: sourceNode ? nodeId : null, inputs: (fragment.inputs ?? []).map((p) => ({ name: p.name, type: typeof p.format === 'function' ? p.format('sighash') : p.type })) });
      contract.functionCount++;
    }
    if (entry.compilerLibraryDispatch) {
      for (const [signature, selectorHex] of Object.entries(artifact.evm.methodIdentifiers)) {
        const [name, typeList] = signature.split('(');
        const types = typeList.slice(0, -1).split(',').filter(Boolean);
        const def = ordered.find((item) => item.owner === rootName && item.node.name === name && item.node.visibility === 'external');
        assert.ok(def, `${key}: compiler dispatch definition missing for ${signature}`);
        const parameters = def.node.parameters.parameters;
        assert.equal(parameters.length, types.length, `${key}: compiler library input count`);
        const selector = '0x' + selectorHex;
        assert.equal(selector, keccak256(Buffer.from(signature)).slice(0, 10));
        catalog.functions.push({ id: `${key}:${selector}`, contractId, name, signature, selector,
          mutability: def.node.stateMutability, nodeId: `${key}:${def.node.id}`,
          inputs: parameters.map((parameter, i) => ({ name: parameter.name, type: types[i] })) });
        contract.functionCount++;
      }
    }
  }
  // External library calls point at the deployed linked library and at its own compile's definition.
  const unlinked = [];
  for (const call of pendingLibraryCalls) {
    const contractId = configAddresses.get(call.address);
    assert.ok(call.delegatecall, `${call.key}: ${call.library} call to selector ${call.selector} is not a DELEGATECALL type`);
    if (!contractId) { unlinked.push(call); continue; }
    call.record.deployedTarget = { contractId, address: call.address, nodeId: librarySelectors.get(contractId)?.get(`${call.library}:${call.selector}`) ?? null };
  }
  // Interface calls resolved at the pinned block point at the target contract's ABI entry for the same selector
  // (null when that contract has no such entry).
  for (const call of pendingInterfaceCalls) {
    const fn = catalog.functions.find((f) => f.contractId === call.contractId && f.selector === `0x${call.selector}`);
    call.record.deployedTarget = { contractId: call.contractId, address: call.address, nodeId: fn?.nodeId ?? null };
  }
  // A verification compilation can include unused aliases/tests. Export only the
  // selected ABI roots and their actual referenced definitions, not unrelated ASTs.
  const reachable = new Set(); const queue = catalog.functions.map((f) => f.nodeId).filter(Boolean);
  while (queue.length) {
    const id = queue.shift(); if (reachable.has(id)) continue; reachable.add(id);
    for (const edge of catalog.nodes[id]?.edges ?? []) {
      if (edge.target && catalog.nodes[edge.target]) queue.push(edge.target);
      if (edge.deployedTarget?.nodeId && catalog.nodes[edge.deployedTarget.nodeId]) queue.push(edge.deployedTarget.nodeId);
    }
  }
  catalog.nodes = Object.fromEntries(Object.entries(catalog.nodes).filter(([id]) => reachable.has(id)));
  assert.deepEqual(unlinked.filter((c) => reachable.has(c.from)).map((c) => `${c.from} -> ${c.library} ${c.address}`), [], 'Reachable external library calls to an address outside the configured contracts');
  const report = catalog.reports[0];
  // catalogReportContracts (config): the catalog report reviewed only these contracts' codebase, so its file-name scope
  // binds only their nodes and the report carries contractIds (the evidence reader applies it to those contracts only).
  const reportContracts = plan.source.catalogReportContracts ?? null;
  if (reportContracts) catalog.reports = [{ ...report, contractIds: reportContracts }];
  // legacyReportRoots (config, optional): the codebase the catalog's own report reviewed. A file-name binding of that
  // report is written only for nodes under one of these roots, so a same-named file of another repository compiled into
  // a full-version contract (v3-core SafeCast.sol next to v4-core SafeCast.sol) is not bound to it.
  const roots = plan.source.legacyReportRoots ?? null;
  // Config reportBindingPath (optional regex): the catalog report's file-name bindings apply only to source paths of
  // the codebase that report reviewed, so a same-named file of another codebase is not bound to it.
  const reportPath = plan.source.reportBindingPath ? new RegExp(plan.source.reportBindingPath) : null;
  for (const node of Object.values(catalog.nodes)) {
    if (reportContracts && !reportContracts.includes(node.contractId)) continue;
    const basename = path.basename(node.sourcePath);
    if (roots && !roots.some((r) => ('/' + node.sourcePath).includes('/' + r))) continue;
    if (report?.scopeCitations?.[basename] && (!reportPath || reportPath.test(node.sourcePath))) {
      const paths = new Set(Object.values(catalog.nodes).filter((n) => n.contractId === node.contractId && path.basename(n.sourcePath) === basename).map((n) => n.sourcePath));
      if (paths.size === 1) catalog.bindings[node.id] = [{ reportId: report.id, file: basename, citation: report.scopeCitations[basename], level: 'documented_file_scope', sourceMatch: 'unresolved' }];
    }
  }
  catalog.functions.sort((a, b) => a.name.localeCompare(b.name) || a.signature.localeCompare(b.signature) || a.contractId.localeCompare(b.contractId));
  if (plan.full) {
    const checks = catalog.contracts.filter((c) => c.librarySourceCheck);
    const differs = checks.filter((c) => !c.librarySourceCheck.identical);
    const same = checks.filter((c) => c.librarySourceCheck.identical);
    const against = [...new Set(checks.map((c) => c.librarySourceCheck.againstContractId))];
    const pool = against.length > 1 || (against.length === 1 && against[0] !== plan.contracts[0].key) ? against.join(', ') : plan.contracts[0].key;
    const computed = {
      'library-source-check': () => [`Library source check against the ${pool} source bundle${against.length > 1 ? 's (the first configured contract that links each library)' : ''}: ${differs.length ? differs.map((c) => `${c.name} (deployed ${c.librarySourceCheck.ownPath}, sha256 ${c.librarySourceCheck.ownSha256.slice(0, 12)}) differs from the bundle copy (${c.librarySourceCheck.bundlePath}, sha256 ${c.librarySourceCheck.bundleSha256.slice(0, 12)})`).join('; ') : 'no deployed library source differs from the bundle copy'}${same.length ? `; ${same.map((c) => c.name).join(', ')} ${same.length === 1 ? 'is' : 'are'} identical to the bundle copy` : ''}.`],
      'interfaces-not-resolved': () => (plan.source.interfacesNotResolved ?? []).map((x) => `${x.interface} calls are not resolved: ${x.reason}`),
      'not-included': () => (plan.source.notIncluded ?? []).length ? [`Not included in this build: ${plan.source.notIncluded.map((n) => n.item).join('; ')}.`] : [],
      'instance-source-check': () => {
        const classes = catalog.contracts.filter((c) => c.routing?.kind === 'instance-class');
        const differs = classes.filter((c) => !c.routing.sourceCheck.identical);
        return classes.length ? [`Instance source check against each factory's source bundle: ${differs.length ? differs.map((c) => `${c.name} (sample ${c.routing.sourceCheck.ownPath}) differs from the ${c.routing.factory.contractId} copy (${c.routing.sourceCheck.factoryPath ?? 'none'})`).join('; ') : 'every sample class source is identical to its factory\'s copy'}.`] : [];
      },
    };
    for (const line of plan.source.limitations) catalog.limitations.push(...(typeof line === 'string' ? [line] : computed[line.computed]()));
    catalog.graphKind = 'static-potential';
    // The source paths the catalog report's file names apply to (config reportBindingPath); callEvidence reads it too.
    if (plan.source.reportBindingPath) catalog.reportBindingPath = plan.source.reportBindingPath;
    catalog.notIncluded = plan.source.notIncluded ?? [];
    catalog.supersedes = plan.source.supersedes ?? [];
    console.log(`${plan.name} edge basis:`, JSON.stringify(basisCounts));
  }
  catalog.buildId = hash(catalog);
  const url = `/evidence/catalog/${plan.id}-${catalog.buildId.slice(0, 16)}.json`;
  await writeFile(path.join(out, path.basename(url)), JSON.stringify(catalog));
  const row = { id: plan.id, name: plan.name, version: plan.version, buildId: catalog.buildId, primaryRuntimeHash: catalog.contracts[0].runtimeHash, functionCount: catalog.functions.length, contractCount: catalog.contracts.length, dataUrl: url, ...(catalog.supersedes ? { supersedes: catalog.supersedes } : {}) };
  // A rebuilt row equal in content to the committed row keeps the committed key order (index.json stays byte-identical).
  const committedRow = committedIndex.protocols.find((p) => p.id === plan.id);
  index.protocols.push(committedRow && sameJson(committedRow, row) ? committedRow : row);
  console.log(`${plan.name}: ${catalog.functions.length} callable entries, ${Object.keys(catalog.nodes).length} source nodes, ${Object.keys(catalog.bindings).length} scope references`);
}
// index.json keeps the committed encoding (non-ASCII as \\u escapes), so kept and content-equal rows stay byte-identical.
const indexText = JSON.stringify(index, null, 2) + '\n';
await writeFile(path.join(out, 'index.json'), indexText.replace(/[\u007f-\uffff]/g, (c) => `\\u${c.charCodeAt(0).toString(16).padStart(4, '0')}`));
if (only) assert.ok((await readFile(path.join(out, 'pinned-state.json'))).equals(await readFile(path.join(dir, 'pinned-state.json'))), '--only: collection pinned-state.json differs from the committed base');
else await writeFile(path.join(out, 'pinned-state.json'), JSON.stringify(pinned));
for (const file of extensionFiles) await writeFile(path.join(out, file), await readFile(path.join(dir, file)));
async function filesUnder(folder) { const entries = await readdir(folder, { withFileTypes: true }); return (await Promise.all(entries.map((e) => e.isDirectory() ? filesUnder(path.join(folder, e.name)) : path.join(folder, e.name)))).flat(); }
const hashes = {};
for (const file of await filesUnder(out)) if (!file.endsWith('/manifest.json')) hashes[path.relative(out, file)] = hash(await readFile(file));
await writeFile(path.join(out, 'manifest.json'), JSON.stringify({ schemaVersion: 'poa-function-catalog-manifest-v1', generatedAt: index.generatedAt, snapshotBlock: pinned.block.number, snapshotHash: pinned.block.hash, ...(snapshotConfigs.length ? { protocolSnapshots } : {}), collector: 'Kiro poa-evidence-collector/1.0', provenance: 'Read-only export of source registry snapshots, checksum-pinned compiler ASTs, pinned RPC observations and original report candidates. No coverage published.', files: hashes }, null, 2) + '\n');

/**
 * Optional per-contract evidence (SHARED_FIELDS.md §1) for plans with a snapshot-source config (aave):
 * source verification, compiler settings, address book entry, two-provider runtime reads, routing,
 * linked libraries and the library source check. Every value comes from the Sourcify snapshot,
 * the official-solc compile or a pinned-state extension read; nothing is inferred.
 */
async function contractEvidence(plan, entry, snapshot, compiled, contract, extensions, block) {
  const key = entry.key;
  const lower = (a) => a.toLowerCase();
  const twoReads = (match, what) => {
    const found = pinnedRead(match, extensions);
    assert.ok(found?.result !== undefined && found.crossResult !== undefined, `${key}: no two-provider ${what} read in a pinned-state extension`);
    return found;
  };
  const code = twoReads((l) => l.kind === 'runtime' && l.file === `${key}.json`, 'runtime');
  const reads = [{ endpoint: code.set.endpoint, runtimeHash: runtimeHashOf(code.label, code.result) }, { endpoint: code.set.crossCheckEndpoint, runtimeHash: runtimeHashOf(code.label, code.crossResult) }];
  for (const r of reads) assert.equal(r.runtimeHash, contract.runtimeHash, `${key}: runtime read from ${r.endpoint} differs from the Sourcify onchain bytecode`);
  const settings = snapshot.compilation.compilerSettings ?? {};
  const match = snapshot.match;
  const evidence = {
    chainId: 1,
    // Source verification. Blockscout snapshot shapes are committed (one per protocol branch that added Blockscout
    // sources); each keeps its recorded form so the committed builds rebuild byte for byte:
    // - prepare's Sourcify-404 + full-verification snapshot (registry "blockscout", sourceUrl): our exact recompilation;
    // - the eth-bytecode-db snapshot (sourceRegistry.name "blockscout"): recompiled runtime compared (blockscoutRuntimeCheck).
    // - the registry snapshot (registry "blockscout", registryUrl; Lido): Blockscout's own match level, url and verifiedAt.
    sourceVerification: snapshot.registry === 'official-rebuild' ? localRecompilation(snapshot, (await read('ast/'+key+'.provenance.json')).runtimeRecompiled) : snapshot.registry === 'sablier-sdk' ? {registry:'sablier-sdk', level:'full',url:snapshot.sourceUrl,match:'published runtime and IPFS metadata verified'} : snapshot.registry === 'blockscout' && snapshot.sourceUrl
      ? await blockscoutVerification(key, snapshot)
      : snapshot.sourceRegistry?.name === 'blockscout'
        ? { registry: 'blockscout', match, level: 'partial', url: snapshot.sourceRegistry.url, runtimeRecompiled: 'equal apart from the metadata hash and immutables' }
        : { registry: snapshot.registry ?? 'sourcify', ...(snapshot.registry === 'blockscout' ? { url: snapshot.registryUrl, verifiedAt: snapshot.verifiedAt } : {}), match, level: match === 'exact_match' ? 'full' : match === 'match' ? 'partial' : 'unknown' },
    compilerSettings: { optimizer: settings.optimizer ? { enabled: Boolean(settings.optimizer.enabled), runs: settings.optimizer.runs } : null, evmVersion: settings.evmVersion ?? null, viaIR: Boolean(settings.viaIR) },
  };
  if (entry.addressBookName) evidence.addressBook = { name: entry.addressBookName, url: plan.source.addressBook.url, ...(entry.addressBookNames?.length ? { otherNames: entry.addressBookNames } : {}) };
  if (entry.deployments) {
    const registry = plan.source.deploymentRegistry;
    const listing = (d) => ({ file: d.file, key: d.key, url: `https://github.com/${registry.repo}/blob/${registry.commit}/${registry.folder}/${d.file}`, network: '1' });
    // json-pointer registries (one deployments JSON, checked by address only) record the pointer; json-key registries
    // (Comet roots.json) name addresses only. Neither lists a codeHash.
    if (registry.kind === 'json-pointer') {
      const { file = registry.file, pointer } = entry.deployments;
      evidence.deploymentRegistry = { file, pointer, url: `https://github.com/${registry.repo}/blob/${registry.commit}/${file}`, network: '1', addressMatches: true };
    }
    else if (registry.format === 'json-key') evidence.deploymentRegistry = [entry.deployments].flat().map(listing);
    else evidence.deploymentRegistry = { file: entry.deployments.file, url: `https://github.com/${registry.repo}/blob/${registry.commit}/${registry.folder}/${entry.deployments.file}`, network: '1', codeHashMatches: true };
  }
  if (entry.deploymentDoc) {
    const doc = plan.source.deploymentDoc;
    evidence.deploymentDoc = { url: `https://github.com/${doc.repo}/blob/${doc.commit}/${doc.file}#L${entry.deploymentDoc.line}`, line: entry.deploymentDoc.line, ...(entry.deploymentDoc.label ? { label: entry.deploymentDoc.label } : {}) };
  }
  if (entry.deploymentNote) evidence.deploymentNote = entry.deploymentNote;
  evidence.onchain = { block: Number(BigInt(block.number)), blockHash: block.hash, runtimeHash: contract.runtimeHash, reads };
  const configured = new Map(plan.contracts.map((e) => [lower(e.address), e.key]));
  // Enumerated classes (instances.enumeration: Aave, Euler) first; factory-counted and listed classes follow.
  if (entry.role === 'proxy class' && entry.proxyKind === 'eip1967-beacon' && entry.instances?.enumeration) {
    // A beacon proxy class: the sample's beacon slot names the configured beacon, whose implementation() names proxyOf;
    // the instances are an enumeration's members with this class's runtime (capture-catalog-state.mjs, two providers).
    const beaconSlot = twoReads((l) => l.kind === 'beacon' && l.file === `${key}.json`, 'beacon slot');
    const beaconImpl = twoReads((l) => l.kind === 'beacon-implementation' && l.file === `${key}.json`, 'beacon implementation()');
    const beacon = { contractId: entry.beacon, address: lower(plan.contracts.find((e) => e.key === entry.beacon).address) };
    const implementation = { contractId: entry.proxyOf, address: lower(plan.contracts.find((e) => e.key === entry.proxyOf).address) };
    for (const value of [beaconSlot.result, beaconSlot.crossResult]) assert.equal(word(value), beacon.address, `${key}: beacon slot does not name ${entry.beacon}`);
    for (const value of [beaconImpl.result, beaconImpl.crossResult]) assert.equal(word(value), implementation.address, `${key}: ${entry.beacon}.implementation() does not name ${entry.proxyOf}`);
    evidence.routing = {
      kind: 'beacon-proxy-class', beaconSlot: '0xa3f0ad74e5423aebfd80d3ef4346578335a9a72aeaee59ff6cb3582b35133d50', beacon, implementation, implementations: [implementation],
      sample: { address: contract.address, note: entry.sampleNote ?? null, beaconReads: [{ endpoint: beaconSlot.set.endpoint, value: beaconSlot.result }, { endpoint: beaconSlot.set.crossCheckEndpoint, value: beaconSlot.crossResult }], implementationReads: [{ endpoint: beaconImpl.set.endpoint, value: beaconImpl.result }, { endpoint: beaconImpl.set.crossCheckEndpoint, value: beaconImpl.crossResult }] },
      instances: enumerationInstances(plan, entry, extensions),
    };
  } else if (entry.role === 'instance class' && entry.instances?.enumeration) {
    // Contracts a factory creates (not proxies): this entry is one sample instance; the instances are an enumeration's
    // members whose runtime equals the sample's (outside the immutable ranges where the enumeration says so).
    evidence.routing = { kind: 'instance-class', note: entry.routingNote ?? null, sample: { address: contract.address, note: entry.sampleNote ?? null }, instances: enumerationInstances(plan, entry, extensions) };
  } else if (entry.role === 'proxy class' && entry.proxyKind === 'eip1967' && entry.instances?.enumeration) {
    // An EIP-1967 proxy class: the sample's slot names one of the class implementations; the instances are the members
    // of a configured enumeration whose runtime equals the sample's (capture-catalog-state.mjs, two providers).
    const slot = twoReads((l) => l.kind === 'proxy-class-implementation' && l.file === `${key}.json`, 'EIP-1967 slot');
    // A deployment-class implementation contributes its sameSource deployments too (same verified source and settings).
    const allowed = entry.implementations.flatMap((k) => { const e = plan.contracts.find((x) => x.key === k); return [e.address, ...(e.sameSource ?? []).map((d) => d.address)].map((a) => ({ contractId: k, address: lower(a) })); });
    for (const value of [slot.result, slot.crossResult]) assert.ok(allowed.some((a) => a.address === word(value)), `${key}: EIP-1967 slot ${word(value)} names no class implementation`);
    const count = extensions.flatMap((set) => set.instanceCounts ?? []).find((c) => c.key === key) ?? null;
    assert.ok(count && count.method === 'enumeration', `${key}: no enumeration count in a pinned-state extension`);
    const enumeration = plan.source.instanceEnumerations.find((x) => x.id === entry.instances.enumeration);
    evidence.routing = {
      kind: 'proxy-class', slot: '0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc', implementations: allowed,
      sample: { address: contract.address, implementation: allowed.find((a) => a.address === word(slot.result)), note: entry.sampleNote ?? null, reads: [{ endpoint: slot.set.endpoint, value: slot.result }, { endpoint: slot.set.crossCheckEndpoint, value: slot.crossResult }] },
      instances: { method: 'enumeration', enumeration: enumeration.id, note: enumeration.note ?? null, count: count.total, listed: count.listed, byImplementation: Object.fromEntries(Object.entries(count.byImplementation).sort(([a], [b]) => a.localeCompare(b))), endpoint: count.endpoint, crossCheckEndpoint: count.crossCheckEndpoint, singleProvider: false, file: count.file },
    };
  } else if (entry.role === 'deployment class') {
    // One source deployed at several addresses: this entry is the sample; every other deployment has the same verified
    // sources, compiler and settings (prepare-catalog-collection.mjs) and its runtime was read from two providers.
    const same = await read(`${key}.instances.json`);
    const instances = [];
    for (const d of same.instances) {
      const r = twoReads((l) => l.kind === 'same-source-runtime' && l.key === key && l.address.toLowerCase() === d.address.toLowerCase(), `same-source runtime ${d.address}`);
      const expected = r.label.stored === 'keccak256' ? keccak256(d.onchainBytecode) : d.onchainBytecode.toLowerCase();
      for (const v of [r.result, r.crossResult]) assert.equal(v.toLowerCase(), expected, `${key}: ${d.address} runtime differs from its registry onchain bytecode`);
      assert.equal(d.sourcesSha256, same.sample.sourcesSha256, `${key}: ${d.address} sources differ from the sample`);
      instances.push({ address: lower(d.address), addressBookNames: d.addressBookNames, sourceVerification: { registry: d.registry, match: d.match }, sourcesSha256: d.sourcesSha256, settingsSha256: d.settingsSha256, runtimeHash: runtimeHashOf(r.label, r.result), reads: [{ endpoint: r.set.endpoint, runtimeHash: runtimeHashOf(r.label, r.result) }, { endpoint: r.set.crossCheckEndpoint, runtimeHash: runtimeHashOf(r.label, r.crossResult) }] });
    }
    evidence.routing = { kind: 'deployment-class', note: entry.routingNote ?? null, sample: { address: contract.address, addressBookNames: [entry.addressBookName, ...(entry.addressBookNames ?? [])].filter(Boolean), sourcesSha256: same.sample.sourcesSha256, settingsSha256: same.sample.settingsSha256 }, instances };
  } else if (entry.proxyKind === 'safe-singleton-slot0') {
    // Safe proxies keep the singleton in slot 0. The class entry is one sample instance; its slot 0 must name a configured singleton.
    const slot = twoReads((l) => l.kind === 'safe-singleton' && l.file === `${key}.json`, 'slot 0');
    const allowed = (entry.singletons ?? [entry.proxyOf]).map((k) => ({ contractId: k, address: lower(plan.contracts.find((e) => e.key === k).address) }));
    for (const value of [slot.result, slot.crossResult]) assert.ok(allowed.some((a) => a.address === word(value)), `${key}: slot 0 ${word(value)} names no configured singleton`);
    const sample = allowed.find((a) => a.address === word(slot.result));
    const count = extensions.flatMap((set) => set.instanceCounts ?? []).find((c) => c.key === key) ?? null;
    evidence.routing = {
      kind: 'proxy-class', slot: '0x0', implementations: allowed, sample: { address: contract.address, implementation: sample, note: entry.sampleNote ?? null, reads: [{ endpoint: slot.set.endpoint, value: slot.result }, { endpoint: slot.set.crossCheckEndpoint, value: slot.crossResult }] },
      instances: count ? { factory: { contractId: count.factory, address: count.factoryAddress }, event: count.event, fromBlock: count.fromBlock, toBlock: count.toBlock, count: count.total, createdForSingleton: Object.fromEntries(Object.entries(count.createdForSingleton ?? {}).sort(([a], [b]) => a.localeCompare(b))), endpoint: count.endpoint, singleProvider: count.singleProvider, file: count.file } : null,
    };
    // Listed instances (sameCode) of a Safe proxy class: same runtime, slot 0 naming a class singleton (two providers each).
    if (entry.sameCode) evidence.routing.instances = { source: 'list', listSource: entry.instancesSource ?? null, count: entry.sameCode.length + 1, members: sameCodeInstances(entry, contract, allowed, extensions) };
  } else if (entry.role === 'instance class') {
    // Factory-created instances (not proxies): one sample instance, confirmed by the factory's isX(sample) getter on two
    // providers and found among the factory's creation events; the class source is compared with the factory's copy.
    const factory = plan.contracts.find((e) => e.key === entry.instances.factory);
    const check = twoReads((l) => l.kind === 'instance-factory-check' && l.file === `${key}.json`, `${entry.factoryCheck}(sample)`);
    for (const value of [check.result, check.crossResult]) assert.equal(BigInt(value), 1n, `${key}: ${factory.key}.${entry.factoryCheck}(sample) is not true`);
    const count = extensions.flatMap((set) => set.instanceCounts ?? []).find((c) => c.key === key) ?? null;
    if (count) assert.equal(count.sampleCreated, true, `${key}: the sample is not among the ${factory.key} creation events`);
    const ownPath = snapshot.compilation.fullyQualifiedName.split(':')[0];
    const factoryCompiled = await readAst(factory.key);
    const strip = (p) => p.replace(/^(\.\.\/)+/, '');
    const copies = Object.keys(factoryCompiled.input.sources).filter((p) => path.basename(p) === path.basename(ownPath));
    // The copy the factory compiles: under the factory target's own source root (".../src/"), then by path.
    const target = (await read(`${factory.key}.json`)).compilation.fullyQualifiedName.split(':')[0];
    const root = target.includes('src/') ? target.slice(0, target.lastIndexOf('src/') + 4) : '';
    const ranked = [...copies.filter((p) => root && p.startsWith(root)), ...copies];
    const factoryPath = ranked.find((p) => strip(p).endsWith(path.basename(ownPath)) && root && p.startsWith(root)) ?? ranked.find((p) => p === ownPath) ?? ranked.find((p) => strip(p) === strip(ownPath)) ?? ranked[0] ?? null;
    const ownSha256 = sha256Text(compiled.input.sources[ownPath].content);
    const factorySha256 = factoryPath ? sha256Text(factoryCompiled.input.sources[factoryPath].content) : null;
    evidence.routing = {
      kind: 'instance-class',
      factory: { contractId: factory.key, address: lower(factory.address) },
      sample: { address: contract.address, note: entry.sampleNote ?? null, factoryCheck: { method: entry.factoryCheck, reads: [{ endpoint: check.set.endpoint, value: check.result }, { endpoint: check.set.crossCheckEndpoint, value: check.crossResult }] } },
      sourceCheck: { againstContractId: factory.key, ownPath, factoryPath, identical: factorySha256 === ownSha256, ownSha256, factorySha256 },
      instances: count ? { factory: { contractId: count.factory, address: count.factoryAddress }, event: count.event, fromBlock: count.fromBlock, toBlock: count.toBlock, count: count.total, sampleCreated: count.sampleCreated, endpoint: count.endpoint, singleProvider: count.singleProvider, file: count.file } : null,
    };
  } else if (entry.proxyKind === 'eip1967-beacon' && beaconImplementationExtraRead(plan.source, entry)) {
    // A beacon proxy class (e.g. Lido stVaults): the sample instance's EIP-1967 beacon slot names the configured beacon,
    // and the beacon's implementation() names proxyOf, both read from two providers.
    const BEACON_SLOT = '0xa3f0ad74e5423aebfd80d3ef4346578335a9a72aeaee59ff6cb3582b35133d50';
    const beacon = plan.contracts.find((e) => e.key === entry.beacon);
    const slot = twoReads((l) => l.kind === 'beacon' && l.file === `${key}.json`, 'EIP-1967 beacon slot');
    for (const value of [slot.result, slot.crossResult]) assert.equal(word(value), lower(beacon.address), `${key}: beacon slot does not name ${entry.beacon}`);
    const address = lower(plan.contracts.find((e) => e.key === entry.proxyOf).address);
    const impl = twoReads((l) => l.kind === 'call' && l.contract === entry.beacon && l.method === 'implementation' && l.expectKey === entry.proxyOf, `${entry.beacon}.implementation()`);
    for (const value of [impl.result, impl.crossResult]) assert.equal(word(value), address, `${key}: ${entry.beacon}.implementation() does not name ${entry.proxyOf}`);
    const count = extensions.flatMap((set) => set.instanceCounts ?? []).find((c) => c.key === key) ?? null;
    evidence.routing = {
      kind: 'proxy-class', slot: BEACON_SLOT, beacon: { contractId: entry.beacon, address: lower(beacon.address), reads: [{ endpoint: slot.set.endpoint, value: slot.result }, { endpoint: slot.set.crossCheckEndpoint, value: slot.crossResult }] },
      implementations: [{ contractId: entry.proxyOf, address }],
      sample: { address: contract.address, implementation: { contractId: entry.proxyOf, address }, note: entry.sampleNote ?? null, reads: [{ endpoint: impl.set.endpoint, value: impl.result }, { endpoint: impl.set.crossCheckEndpoint, value: impl.crossResult }] },
      instances: count ? { factory: { contractId: count.factory, address: count.factoryAddress }, event: count.event, fromBlock: count.fromBlock, toBlock: count.toBlock, count: count.total, endpoint: count.endpoint, singleProvider: count.singleProvider, file: count.file } : null,
    };
  } else if (entry.proxyKind === 'eip1967-beacon') {
    // Beacon proxy class: the sample's beacon slot names the configured beacon, and the beacon's implementation() names
    // proxyOf (two providers each). Every instance created by the factory reads the same beacon.
    const beaconSlot = twoReads((l) => l.kind === 'beacon' && l.file === `${key}.json`, 'beacon slot');
    const beacon = { contractId: entry.beacon, address: lower(plan.contracts.find((e) => e.key === entry.beacon).address) };
    for (const value of [beaconSlot.result, beaconSlot.crossResult]) assert.equal(word(value), beacon.address, `${key}: beacon slot does not name ${entry.beacon}`);
    const implementationRead = twoReads((l) => l.kind === 'beacon-implementation' && l.file === `${key}.json`, 'beacon implementation()');
    const implementation = { contractId: entry.proxyOf, address: lower(plan.contracts.find((e) => e.key === entry.proxyOf).address) };
    for (const value of [implementationRead.result, implementationRead.crossResult]) assert.equal(word(value), implementation.address, `${key}: ${entry.beacon} implementation() does not name ${entry.proxyOf}`);
    const count = extensions.flatMap((set) => set.instanceCounts ?? []).find((c) => c.key === key) ?? null;
    evidence.routing = {
      kind: 'proxy-class', slot: '0xa3f0ad74e5423aebfd80d3ef4346578335a9a72aeaee59ff6cb3582b35133d50', beacon, implementations: [implementation],
      sample: { address: contract.address, implementation, note: entry.sampleNote ?? null, beaconSlotReads: [{ endpoint: beaconSlot.set.endpoint, value: beaconSlot.result }, { endpoint: beaconSlot.set.crossCheckEndpoint, value: beaconSlot.crossResult }], reads: [{ endpoint: implementationRead.set.endpoint, value: implementationRead.result }, { endpoint: implementationRead.set.crossCheckEndpoint, value: implementationRead.crossResult }] },
      instances: count ? { factory: { contractId: count.factory, address: count.factoryAddress }, event: count.event, fromBlock: count.fromBlock, toBlock: count.toBlock, count: count.total, endpoint: count.endpoint, singleProvider: count.singleProvider, file: count.file } : null,
    };
  } else if (entry.proxyOf && entry.role === 'proxy class') {
    // EIP-1967 proxy class: prove the sample's implementation slot on two providers. A configured sameCode list
    // also proves each member's runtime and slot. Factory event counts describe deployments represented by the sample.
    const slot = twoReads((l) => l.kind === 'implementation' && l.file === `${key}.json`, 'EIP-1967 slot');
    const allowed = (entry.implementations ?? [entry.proxyOf]).map((k) => ({ contractId: k, address: lower(plan.contracts.find((e) => e.key === k).address) }));
    const sampleImpl = allowed.find((a) => a.contractId === entry.proxyOf);
    for (const value of [slot.result, slot.crossResult]) assert.equal(word(value), sampleImpl.address, `${key}: EIP-1967 slot does not name ${entry.proxyOf}`);
    const count = extensions.flatMap((set) => set.instanceCounts ?? []).find((c) => c.key === key);
    const instances = entry.sameCode ? sameCodeInstances(entry, contract, allowed, extensions) : null;
    if (count && entry.instances?.requireSample) assert.equal(count.sampleCreated, true, `${key}: sample missing from factory creation events`);
    evidence.routing = {
      kind: 'proxy-class', slot: '0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc', implementations: allowed,
      sample: { address: contract.address, implementation: sampleImpl, note: entry.sampleNote ?? null, reads: [{ endpoint: slot.set.endpoint, value: slot.result }, { endpoint: slot.set.crossCheckEndpoint, value: slot.crossResult }] },
      instances: instances ? { source: 'list', listSource: entry.instancesSource ?? null, count: instances.length + 1, members: instances }
        : count ? { factory: { contractId: count.factory, address: count.factoryAddress }, event: count.event, fromBlock: count.fromBlock, toBlock: count.toBlock, count: count.total, sampleCreated: count.sampleCreated, endpoint: count.endpoint, singleProvider: count.singleProvider, file: count.file } : null,
    };
  } else if (entry.proxyKind === 'aragon-app' || entry.proxyKind === 'owned-upgradeability') {
    // aragonOS proxies (AppProxyUpgradeable, AppProxyPinned, KernelProxy) and the Nexus Mutual OwnedUpgradeabilityProxy
    // (2026-12-05) keep the implementation in their own storage, not the EIP-1967 slot; implementation() is read from two providers.
    const read = twoReads((l) => l.kind === 'implementation' && l.file === `${key}.json`, 'implementation()');
    const address = lower(plan.contracts.find((e) => e.key === entry.proxyOf).address);
    for (const value of [read.result, read.crossResult]) assert.equal(word(value), address, `${key}: implementation() does not name ${entry.proxyOf}`);
    evidence.routing = { kind: entry.proxyKind === 'aragon-app' ? 'aragon-proxy' : 'owned-upgradeability-proxy', implementation: { contractId: entry.proxyOf, address }, method: 'implementation()', reads: [{ endpoint: read.set.endpoint, value: read.result }, { endpoint: read.set.crossCheckEndpoint, value: read.crossResult }] };
  } else if (entry.proxyOf) {
    const slot = twoReads((l) => l.kind === 'implementation' && l.file === `${key}.json`, 'EIP-1967 slot');
    const address = lower(plan.contracts.find((e) => e.key === entry.proxyOf).address);
    for (const value of [slot.result, slot.crossResult]) assert.equal(word(value), address, `${key}: EIP-1967 slot does not name ${entry.proxyOf}`);
    evidence.routing = { kind: 'eip1967-proxy', implementation: { contractId: entry.proxyOf, address }, slot: '0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc', reads: [{ endpoint: slot.set.endpoint, value: slot.result }, { endpoint: slot.set.crossCheckEndpoint, value: slot.crossResult }] };
  } else if (entry.role === 'singleton template') {
    const classes = plan.contracts.filter((e) => e.proxyKind === 'safe-singleton-slot0' && (e.singletons ?? [e.proxyOf]).includes(key)).map((e) => ({ contractId: e.key }));
    evidence.routing = { kind: 'singleton', proxyClasses: classes };
  } else if (entry.role === 'implementation') {
    const proxies = plan.contracts.filter((e) => e.proxyOf === key).map((e) => ({ contractId: e.key, address: lower(e.address) }));
    // Instances of an EIP-1967 proxy class (sameCode) whose implementation is this contract.
    for (const e of plan.contracts) for (const i of e.sameCode ?? []) if (e.proxyOf && i.implementation === key) proxies.push({ contractId: e.key, address: lower(i.address) });
    assert.ok(proxies.length, `${key}: implementation without a configured proxy`);
    evidence.routing = { kind: 'implementation', proxies };
  } else if (entry.role === 'implementation template') {
    const sample = twoReads((l) => l.kind === 'reserve-token-implementation' && l.expectKey === key, 'reserve token implementation slot');
    for (const value of [sample.result, sample.crossResult]) assert.equal(word(value), contract.address, `${key}: ${sample.label.token} implementation slot does not name this template`);
    evidence.routing = { kind: 'template', note: `${entry.storage}. At the pinned block the EIP-1967 implementation slot of the ${sample.label.token} proxy ${sample.label.proxy} names this template (read from ${sample.set.endpoint} and ${sample.set.crossCheckEndpoint}).` };
  } else if (entry.role === 'linked library') {
    const linkedBy = [];
    for (const other of plan.contracts) {
      const libraries = (await librariesOf(other.key));
      for (const [sourcePath, byName] of Object.entries(libraries)) for (const [name, address] of Object.entries(byName)) {
        if (lower(address) === contract.address) linkedBy.push({ contractId: other.key, settingsPath: `${sourcePath}:${name}` });
      }
    }
    // Linked by the configured contract linkedByKey names, or else by the first configured contract (the Aave Pool), or
    // (librariesLinkedByAny) by another configured contract (Lido's StakingRouter, the CSM modules); the source check
    // below compares with the contract that links it.
    assert.ok(linkedBy.length, `${key}: not linked by any configured contract`);
    if (entry.linkedByKey) assert.ok(linkedBy.some((l) => l.contractId === entry.linkedByKey), `${key}: not linked by ${entry.linkedByKey}`);
    else if (!plan.source.librariesLinkedByAny) assert.ok(linkedBy.some((l) => l.contractId === plan.contracts[0].key), `${key}: not linked by ${plan.contracts[0].key}`);
    evidence.routing = { kind: 'linked-library', linkedBy };
  } else if (entry.routedBy?.kind === 'selector-getter') {
    const router = plan.contracts.find((e) => e.key === entry.routedBy.contract);
    evidence.routing = { kind: 'selector-getter-facet', router: { contractId: router.key, address: lower(router.address) }, method: `${entry.routedBy.method}(bytes4)`, selectors: facetRoutes(entry, snapshot, extensions), note: entry.routingNote ?? null };
  } else evidence.routing = entry.routingNote ? { kind: 'direct', note: entry.routingNote } : { kind: 'direct' };
  // Other deployments of exactly this runtime (not a proxy class): listed with their two-provider runtime reads.
  if (entry.sameCode && entry.role !== 'proxy class') evidence.sameCode = { count: entry.sameCode.length + 1, members: sameCodeInstances(entry, contract, [], extensions) };
  for (const r of entry.slotReads ?? []) {
    const read = twoReads((l) => l.kind === 'slot' && l.file === `${key}.json` && l.slot === r.slot, `slot ${r.slot}`);
    for (const value of [read.result, read.crossResult]) if (r.expect === 'zero') assert.match(String(value), /^0x0*$/, `${key}: slot ${r.slot} is not zero`);
    // expectKey: the slot holds the address of another configured contract (for example a proxy's EIP-1967 admin slot).
    // Two recorded shapes, both kept so committed builds rebuild byte for byte: with `expect: "address"` (Uniswap) the
    // read carries `names: {contractId, address}`; without `expect` (Compound, EigenLayer) it carries expectKey and
    // expectAddress. verify-function-catalog.mjs checks both.
    // expect: an address (Aave, Euler) is the slot's value itself.
    if (r.expect && r.expect !== 'zero' && r.expect !== 'address') for (const value of [read.result, read.crossResult]) assert.equal(word(value), r.expect.toLowerCase(), `${key}: slot ${r.slot} does not name ${r.expect}`);
    const expectAddress = r.expectKey ? lower(plan.contracts.find((e) => e.key === r.expectKey).address) : null;
    if (expectAddress) for (const value of [read.result, read.crossResult]) assert.equal(word(value), expectAddress, `${key}: slot ${r.slot} does not name ${r.expectKey}`);
    const named = !r.expectKey ? {} : r.expect === 'address' ? { names: { contractId: r.expectKey, address: expectAddress } } : { expectKey: r.expectKey, expectAddress };
    (evidence.slotReads ??= []).push({ slot: r.slot, expect: r.expect, ...named, note: r.note ?? null, reads: [{ endpoint: read.set.endpoint, value: read.result }, { endpoint: read.set.crossCheckEndpoint, value: read.crossResult }] });
  }
  const libraries = Object.entries(settings.libraries ?? {}).flatMap(([sourcePath, byName]) => Object.entries(byName).map(([name, address]) => ({ name, sourcePath, address: lower(address), contractId: configured.get(lower(address)) ?? null })));
  if (libraries.length) evidence.linkedLibraries = libraries;
  if (entry.role === 'linked library') {
    const linksIt = async (k) => Object.values(await librariesOf(k)).some((byName) => Object.values(byName).some((a) => lower(a) === contract.address));
    let pool = entry.linkedByKey ?? plan.contracts[0].key;
    if (!entry.linkedByKey && !(await linksIt(pool))) for (const other of plan.contracts) if (await linksIt(other.key)) { pool = other.key; break; }
    const [linkPath, linkNames] = Object.entries(await librariesOf(pool)).find(([, byName]) => Object.values(byName).some((a) => lower(a) === contract.address));
    const poolCompiled = await readAst(pool);
    // Aave V2 (2026-12-05): a library linked under the empty source path (solc settings.libraries {"": {Name: address}},
    // unqualified names) is the source file of the linking build named after the library.
    let bundlePath = linkPath;
    if (bundlePath === '') {
      const name = Object.entries(linkNames).find(([, a]) => lower(a) === contract.address)[0];
      const named = Object.entries(poolCompiled.output.sources)
        .filter(([, file]) => file.ast.nodes.some((node) =>
          node.nodeType === 'ContractDefinition' && node.contractKind === 'library' && node.name === name))
        .map(([file]) => file);
      assert.equal(named.length, 1, `${key}: ${named.length} sources of ${pool} define ${name}`);
      bundlePath = named[0];
    }
    const ownPath = snapshot.compilation.fullyQualifiedName.slice(0, snapshot.compilation.fullyQualifiedName.lastIndexOf(':'));
    const bundleSha256 = sha256Text(poolCompiled.input.sources[bundlePath].content);
    const ownSha256 = sha256Text(compiled.input.sources[ownPath].content);
    evidence.librarySourceCheck = { againstContractId: pool, bundlePath, ownPath, identical: bundleSha256 === ownSha256, bundleSha256, ownSha256 };
  }
  // The address read from another configured contract at the pinned block (config addressRead), e.g. a module an
  // implementation names in an immutable getter.
  if (entry.addressRead) {
    const read = twoReads((l) => l.kind === 'address-read' && l.key === key, `${entry.addressRead.method} read`);
    for (const value of [read.result, read.crossResult]) assert.equal(word(value), contract.address, `${key}: ${entry.addressRead.contract}.${entry.addressRead.method} does not name this contract`);
    evidence.addressRead = { contractId: entry.addressRead.contract, address: lower(plan.contracts.find((e) => e.key === entry.addressRead.contract)?.address ?? entry.addressRead.at), method: entry.addressRead.method, reads: [{ endpoint: read.set.endpoint, value: read.result }, { endpoint: read.set.crossCheckEndpoint, value: read.crossResult }] };
  }
  evidence.upgradeAuthority = null;
  return evidence;
}

/**
 * sameCode instances of an entry, each with its two-provider runtime read (must equal the entry's runtime) and, for a
 * proxy class, its two-provider implementation slot read (must name the configured class implementation). For a Safe
 * proxy class the instance's slot 0 must name one of the class singletons.
 */
function sameCodeInstances(entry, contract, allowed, extensions) {
  const two = (kind, address) => {
    const found = pinnedRead((l) => l.kind === kind && l.file === `${entry.key}.json` && l.instance === address, extensions);
    assert.ok(found?.result !== undefined && found.crossResult !== undefined, `${entry.key}: no two-provider ${kind} read of ${address}`);
    return found;
  };
  return entry.sameCode.map((i) => {
    const address = i.address.toLowerCase();
    const code = two('same-code-runtime', address);
    for (const value of [code.result, code.crossResult]) assert.equal(runtimeHashOf(code.label, value), contract.runtimeHash, `${entry.key}: instance ${address} runtime differs`);
    const member = { address, label: i.label ?? null, note: i.note ?? null, runtimeReads: [{ endpoint: code.set.endpoint, runtimeHash: runtimeHashOf(code.label, code.result) }, { endpoint: code.set.crossCheckEndpoint, runtimeHash: runtimeHashOf(code.label, code.crossResult) }] };
    if (i.deployments) member.deploymentRegistry = [i.deployments].flat().map((d) => (d.pointer ? { pointer: d.pointer } : { file: d.file, key: d.key }));
    if (i.implementation) {
      const impl = allowed.find((a) => a.contractId === i.implementation);
      assert.ok(impl, `${entry.key}: instance ${address} implementation ${i.implementation} is not a class implementation`);
      const slot = two('instance-implementation', address);
      for (const value of [slot.result, slot.crossResult]) assert.equal(word(value), impl.address, `${entry.key}: instance ${address} implementation slot does not name ${i.implementation}`);
      Object.assign(member, { implementation: impl, slotReads: [{ endpoint: slot.set.endpoint, value: slot.result }, { endpoint: slot.set.crossCheckEndpoint, value: slot.crossResult }] });
    } else {
      const slot = two('instance-eip1967-implementation-slot', address);
      for (const value of [slot.result, slot.crossResult]) assert.match(String(value), /^0x0*$/, `${entry.key}: instance ${address} EIP-1967 slot is not zero`);
    }
    if (entry.proxyKind === 'safe-singleton-slot0') {
      const slot = two('instance-safe-singleton', address);
      const singleton = allowed.find((a) => a.address === word(slot.result));
      for (const value of [slot.result, slot.crossResult]) assert.ok(singleton && word(value) === singleton.address, `${entry.key}: instance ${address} slot 0 names no class singleton`);
      Object.assign(member, { implementation: singleton, slotReads: [{ endpoint: slot.set.endpoint, value: slot.result }, { endpoint: slot.set.crossCheckEndpoint, value: slot.crossResult }] });
    }
    return member;
  });
}

/** Source verification of a Blockscout-sourced snapshot: Blockscout full match, Sourcify none, and our own exact recompilation. */
async function blockscoutVerification(key, snapshot) {
  const provenance = await read(`ast/${key}.provenance.json`);
  assert.ok(provenance.runtimeRecompiled?.exact, `${key}: Blockscout source without an exact runtime recompilation`);
  return { registry: 'blockscout', match: 'full', level: 'full', url: snapshot.sourceUrl, verifiedAt: snapshot.blockscout.verifiedAt, sourcify: `no match (HTTP ${snapshot.sourcifyLookup.status})`, recompiled: provenance.runtimeRecompiled };
}

/**
 * Selectors a router's getter (routedBy {kind: 'selector-getter', contract, method}, e.g. facetAddress(bytes4)) names
 * this facet for at the pinned block: both providers must return the facet address (capture-catalog-state facet-route).
 */
function facetRoutes(entry, snapshot, extensions) {
  const selectors = [];
  for (const set of extensions) for (const [i, l] of set.labels.entries()) {
    if (l.kind !== 'facet-route' || l.file !== `${entry.key}.json`) continue;
    const id = set.request[i].id; const value = set.rpc.get(id)?.result; const cross = set.cross?.get(id)?.result;
    assert.ok(value !== undefined && cross !== undefined, `${entry.key}: facet route ${l.selector} lacks a two-provider read`);
    assert.equal(value, cross, `${entry.key}: facet route ${l.selector} differs between providers`);
    if (word(value) === snapshot.address.toLowerCase()) selectors.push(l.selector);
  }
  return [...new Set(selectors)].sort();
}

/** The enumeration count of an instance or beacon proxy class (capture-catalog-state.mjs instanceCounts, two providers). */
function enumerationInstances(plan, entry, extensions) {
  const count = extensions.flatMap((set) => set.instanceCounts ?? []).find((c) => c.key === entry.key) ?? null;
  assert.ok(count && count.method === 'enumeration', `${entry.key}: no enumeration count in a pinned-state extension`);
  const enumeration = plan.source.instanceEnumerations.find((x) => x.id === entry.instances.enumeration);
  const list = enumeration.list.static ? { static: true, source: enumeration.list.source } : { contractId: enumeration.list.contract, method: enumeration.list.method, args: enumeration.list.args ?? [] };
  return {
    method: 'enumeration', enumeration: enumeration.id, note: enumeration.note ?? null, list, maps: (enumeration.maps ?? []).map((m) => ({ method: m.method, on: m.on ?? null, contractId: m.contract ?? null })),
    compare: count.compare ?? 'exact', listed: count.listed, count: count.total, byImplementation: Object.fromEntries(Object.entries(count.byImplementation).sort(([a], [b]) => a.localeCompare(b))),
    others: count.others ? { note: count.others.note, count: count.others.members.length } : null,
    endpoint: count.endpoint, crossCheckEndpoint: count.crossCheckEndpoint, singleProvider: false, file: count.file,
  };
}

/** The catalog's primary report: the config's reportSummary file (under public/evidence/catalog) or the collection's report summary. */
async function primaryReport(plan) {
  if (!plan.source.reportSummary) return reports[plan.id];
  return JSON.parse(await readFile(path.join(out, plan.source.reportSummary), 'utf8'));
}

/**
 * Vyper (the pinned vyper release binary's --standard-json AST, compile-function-catalog.mjs): one node per FunctionDef
 * and public storage variable of the module. Edges: self.<fn>() internal calls (static), raw_call / send (low-level,
 * dynamic) and calls on an interface value (dynamic interface target). An ABI function maps to the FunctionDef of
 * the same name (Vyper has no overloading), the fallback to __default__, a getter to the public variable.
 */
function indexVyper(key, compiled, snapshot, catalog, contract, rootPath, rootName, basisCounts) {
  const bytes = Buffer.from(compiled.input.sources[rootPath].content);
  const moduleAst = compiled.output.sources[rootPath].ast;
  const span = (n) => {
    const [start, length] = n.src.split(':').map(Number);
    const source = bytes.subarray(start, start + length).toString('utf8');
    const startLine = bytes.subarray(0, start).toString('utf8').split('\n').length;
    return { startLine, endLine: startLine + source.split('\n').length - 1, source };
  };
  const byName = new Map();
  for (const n of moduleAst.body) {
    let item = null;
    if (n.ast_type === 'FunctionDef') {
      const decorators = n.decorator_list.map((d) => d.id ?? d.func?.id).filter(Boolean);
      const kindName = n.name === '__init__' ? 'constructor' : n.name === '__default__' ? 'fallback' : 'function';
      item = { name: n.name, kind: kindName, visibility: decorators.includes('external') ? 'external' : 'internal' };
    } else if (n.ast_type === 'VariableDecl' && n.is_public) item = { name: n.target.id, kind: 'getter', visibility: 'public' };
    if (!item) continue;
    const { startLine, endLine, source } = span(n);
    const node = { id: `${key}:${n.node_id}`, name: item.name, contract: rootName, contractId: key, kind: item.kind, visibility: item.visibility, sourcePath: rootPath, startLine, endLine, source, modifiers: [], edges: [] };
    catalog.nodes[node.id] = node;
    byName.set(item.name, { node, ast: n });
  }
  for (const { node, ast } of byName.values()) {
    if (node.kind === 'getter') continue;
    const seen = new Set();
    const edge = (target, label, type, resolution, conditional, basis) => {
      const identity = JSON.stringify([target, label, type, conditional]); if (seen.has(identity)) return; seen.add(identity);
      const record = { target, label, kind: type, resolution, conditional };
      if (basisCounts) {
        record.basis = basis;
        const name = basis.kind === 'dynamic' ? `dynamic/${basis.reason}` : `${basis.kind}/${basis.via}`;
        basisCounts[name] = (basisCounts[name] ?? 0) + 1;
      }
      node.edges.push(record);
    };
    const visit = (value, conditional) => {
      if (!value || typeof value !== 'object') return;
      if (Array.isArray(value)) { for (const child of value) visit(child, conditional); return; }
      const condition = conditional || ['If', 'For', 'IfExp'].includes(value.ast_type);
      if (value.ast_type === 'Call') {
        const f = value.func;
        if (f?.ast_type === 'Attribute' && f.value?.ast_type === 'Name' && f.value.id === 'self') {
          const target = byName.get(f.attr)?.node;
          edge(target?.id ?? null, f.attr, 'internal call', target ? 'static' : 'unresolved', condition, target ? { kind: 'static-ast', via: 'internal' } : { kind: 'dynamic', reason: 'unknown' });
        } else if (f?.ast_type === 'Name' && ['raw_call', 'send'].includes(f.id)) edge(null, f.id, f.id === 'send' ? 'send' : 'call', 'dynamic', condition, { kind: 'dynamic', reason: 'low-level-call' });
        else if (f?.ast_type === 'Attribute' && f.value?.ast_type === 'Call') edge(null, f.attr, 'external interface', 'dynamic', condition, { kind: 'dynamic', reason: 'interface-target' });
      }
      for (const [k, child] of Object.entries(value)) if (k !== 'decorator_list') visit(child, condition);
    };
    visit(ast.body, false);
  }
  for (const fragment of snapshot.abi.filter((f) => ['function', 'fallback', 'receive'].includes(f.type)).map((f) => f.type === 'function' ? FunctionFragment.from(f) : f)) {
    const signature = fragment.type === 'function' ? fragment.format('sighash') : `${fragment.type}()`;
    const selector = fragment.type === 'function' ? fragment.selector : null;
    const found = fragment.type === 'function' ? byName.get(fragment.name) : byName.get('__default__');
    const nodeId = found && (fragment.type !== 'function' || ['function', 'getter'].includes(found.node.kind)) ? found.node.id : null;
    const mutability = fragment.stateMutability ?? (fragment.payable ? 'payable' : 'nonpayable');
    catalog.functions.push({ id: `${key}:${selector ?? fragment.type}`, contractId: key, name: fragment.name || fragment.type, signature, selector, mutability, nodeId, inputs: (fragment.inputs ?? []).map((p) => ({ name: p.name, type: typeof p.format === 'function' ? p.format('sighash') : p.type })) });
    contract.functionCount++;
  }
}

/** compilerSettings.libraries of a collection snapshot (read once per key). */
async function librariesOf(key) {
  if (!librariesCache.has(key)) librariesCache.set(key, (await read(`${key}.json`)).compilation.compilerSettings?.libraries ?? {});
  return librariesCache.get(key);
}

/** Key-order-insensitive comparison of two JSON values. */
function sameJson(a, b) {
  if (a === null || b === null || typeof a !== 'object' || typeof b !== 'object') return a === b;
  if (Array.isArray(a) !== Array.isArray(b)) return false;
  const keys = Object.keys(a);
  return keys.length === Object.keys(b).length && keys.every((k) => Object.hasOwn(b, k) && sameJson(a[k], b[k]));
}

/**
 * A Blockscout-sourced contract (no Sourcify match): the recompiled runtime must equal the onchain runtime once the
 * CBOR metadata tail is removed from both and the immutable ranges of the onchain code are zeroed.
 */
function blockscoutRuntimeCheck(key, snapshot, artifact) {
  const compiled = artifact.evm?.deployedBytecode?.object;
  assert.ok(compiled, `${key}: no recompiled runtime (compile with the Blockscout output selection)`);
  const onchain = Buffer.from(snapshot.runtimeBytecode.onchainBytecode.slice(2), 'hex');
  const rebuilt = Buffer.from(compiled, 'hex');
  for (const ranges of Object.values(artifact.evm.deployedBytecode.immutableReferences ?? {})) for (const r of ranges) onchain.fill(0, r.start, r.start + r.length);
  const strip = (b) => b.subarray(0, b.length - 2 - b.readUInt16BE(b.length - 2));
  assert.ok(strip(onchain).equals(strip(rebuilt)), `${key}: recompiled runtime differs from the onchain runtime (metadata and immutables excluded)`);
}

/**
 * A beacon proxy class whose beacon implementation() is a configured extraRead (kind "call", Lido): the build reads it
 * there and records the beacon's own slot reads. Without one (EigenLayer) capture reads it as kind "beacon-implementation".
 */
function beaconImplementationExtraRead(config, entry) {
  return (config.extraReads ?? []).some((x) => x.kind === 'call' && x.contract === entry.beacon && x.method === 'implementation' && x.expectKey === entry.proxyOf);
}

function localRecompilation(snapshot, recompiled) {
  return {
    registry: 'local-recompilation',
    level: recompiled.exact ? 'full' : 'partial',
    url: snapshot.sourceUrl,
    recompiled,
  };
}
