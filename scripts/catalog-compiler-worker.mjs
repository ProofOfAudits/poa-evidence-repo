// Bounded child process. Solidity text is compiler input, never executable JS.
import fs from 'node:fs';
import assert from 'node:assert/strict';
import { pathToFileURL } from 'node:url';

const [snapshotPath, compilerPath, wrapperPath, outputPath] = process.argv.slice(2);
const snapshot = JSON.parse(fs.readFileSync(snapshotPath, 'utf8'));
// Both CommonJS modules are the trusted wrapper and checksum-verified official compiler.
const { default: wrapper } = await import(pathToFileURL(wrapperPath).href);
const { default: binary } = await import(pathToFileURL(compilerPath).href);
const compiler = wrapper(binary);
if (!compiler.version().startsWith(snapshot.compilation.compilerVersion)) throw Error('Compiler identity mismatch');
const compile = compiler.compileStandardWrapper ?? compiler.compile;
// A source that is not a Sourcify match (prepare: sourceRegistry "blockscout") is checked here: the compilation target's
// runtime is compiled too and must equal the onchain runtime byte for byte, metadata included, once the immutable
// ranges the compiler reports are zeroed in the onchain code. Sourcify snapshots compile exactly as before.
const [targetPath, targetName] = snapshot.compilation.fullyQualifiedName.split(':');
// Compound's snapshot shape (registry "blockscout" with sourceUrl); Lido's registry snapshot (registryUrl) compiles as is.
const recompile = ['official-rebuild','blockscout'].includes(snapshot.registry) && !!snapshot.sourceUrl;
const SELECTION = { '': ['ast'], '*': ['abi', 'devdoc', 'userdoc', 'evm.methodIdentifiers'] };
function run(paths) {
  const input = structuredClone(snapshot.stdJsonInput);
  input.sources = Object.fromEntries(paths.map((path) => [path, { content: snapshot.sources[path].content }]));
  input.settings.outputSelection = { '*': structuredClone(SELECTION) };
  // A Blockscout eth-bytecode-db snapshot (sourceRegistry.name, Aave and Euler): the build compares the recompiled runtime.
  if (snapshot.sourceRegistry?.name === 'blockscout') input.settings.outputSelection['*']['*'].push('evm.deployedBytecode.object', 'evm.deployedBytecode.immutableReferences');
  if (recompile) input.settings.outputSelection[targetPath] = { ...structuredClone(SELECTION), [targetName]: ['abi', 'devdoc', 'userdoc', 'evm.methodIdentifiers', 'evm.deployedBytecode.object', 'evm.deployedBytecode.immutableReferences'] };
  const output = JSON.parse(compile(JSON.stringify(input)));
  return { input, output, errors: (output.errors ?? []).filter((e) => e.severity === 'error') };
}
const metadataSources = Object.keys(snapshot.metadata?.sources ?? {});
const metadataUsable = metadataSources.length && metadataSources.length < Object.keys(snapshot.sources).length && metadataSources.every((p) => snapshot.sources[p]);
let result;
let inputSources = null;
if (process.env.CATALOG_WORKER_METADATA_SOURCES === '1') {
  // Rerun of a full input that aborted the compiler (2026-12-03, uniswapv3-factory: Sourcify's 390-file Etherscan-style
  // input makes soljson 0.7.6 trap with "memory access out of bounds"); a fresh process compiles the metadata's list.
  assert(metadataUsable, 'no metadata source list to fall back to');
  result = run(metadataSources);
  inputSources = { basis: 'metadata.sources', files: metadataSources.length, snapshotFiles: Object.keys(snapshot.sources).length, fullInputErrors: 0, fullInputAborted: true };
} else {
  try {
    result = run(Object.keys(snapshot.sources));
  } catch (error) {
    // The compiler aborted on the full input (not a compile error). Only then, and only when the metadata lists fewer
    // sources, compile the metadata's list in a fresh process (the aborted wasm instance is not reused).
    if (!metadataUsable) throw error;
    const { execFileSync } = await import('node:child_process');
    execFileSync(process.execPath, [...process.execArgv, ...process.argv.slice(1)], { env: { ...process.env, CATALOG_WORKER_METADATA_SOURCES: '1' }, stdio: 'inherit' });
    process.exit(0);
  }
}
// Some Sourcify partial matches carry more files than the deployed compilation (an Etherscan-style input with the whole
// project), and those extra files do not compile together. When the full input fails, compile exactly the sources that
// the deployed contract's metadata lists. Inputs that compile as they are keep every file (unchanged output).
if (!inputSources && result.errors.length && metadataUsable) {
  const first = result.errors.length;
  result = run(metadataSources);
  inputSources = { basis: 'metadata.sources', files: metadataSources.length, snapshotFiles: Object.keys(snapshot.sources).length, fullInputErrors: first };
}
if (result.errors.length) throw Error(result.errors.map((e) => e.formattedMessage).join('\n'));
const { input, output } = result;
let runtimeRecompiled;
if (recompile) {
  const deployed = output.contracts[targetPath][targetName].evm.deployedBytecode;
  const compiled = Buffer.from(deployed.object, 'hex');
  const onchain = Buffer.from(snapshot.runtimeBytecode.onchainBytecode.replace(/^0x/, ''), 'hex');
  const ranges = Object.values(deployed.immutableReferences ?? {}).flat();
  for (const { start, length } of ranges) onchain.fill(0, start, start + length);
  // Solidity's library creation code writes the deployed address into the runtime's PUSH20 guard.
  // Substitute it only for a compiler-identified library with the exact PUSH20 <zero> ADDRESS prefix.
  const isLibrary = output.sources[targetPath].ast.nodes.some((node) =>
    node.nodeType === 'ContractDefinition' && node.name === targetName && node.contractKind === 'library');
  const libraryGuard = isLibrary && compiled.subarray(0, 22).equals(Buffer.from(`73${'00'.repeat(20)}30`, 'hex'));
  if (libraryGuard) {
    assert.match(snapshot.address, /^0x[0-9a-fA-F]{40}$/, 'Library deployment address is invalid');
    Buffer.from(snapshot.address.slice(2), 'hex').copy(compiled, 1);
  }
  const exact = compiled.equals(onchain);
  const digestRange = (runtime) => {
    if (runtime.length < 53 || runtime.readUInt16BE(runtime.length - 2) !== 51) return null;
    const start = runtime.length - 53;
    // Canonical Solidity CBOR map: IPFS SHA-256 multihash and three-byte solc version.
    const prefix = Buffer.from('a2646970667358221220', 'hex');
    const suffix = Buffer.from('64736f6c6343', 'hex');
    if (!runtime.subarray(start, start + prefix.length).equals(prefix) ||
        !runtime.subarray(start + 42, start + 48).equals(suffix)) return null;
    return { start: start + prefix.length, end: start + 42 };
  };
  const metadataRange = !exact && snapshot.allowIpfsMetadataDifference && digestRange(compiled);
  const metadataOnly = !!metadataRange && compiled.length === onchain.length &&
    !!digestRange(onchain) && compiled.subarray(0, metadataRange.start).equals(onchain.subarray(0, metadataRange.start)) &&
    compiled.subarray(metadataRange.end).equals(onchain.subarray(metadataRange.end));
  if (!exact && !metadataOnly) throw Error(`${snapshot.compilation.fullyQualifiedName}: recompiled runtime differs from the onchain runtime (${compiled.length} vs ${onchain.length} bytes)`);
  runtimeRecompiled = {
    exact, ...(metadataOnly ? { ipfsMetadataDigestDiffers: true } : {}),
    runtimeBytes: compiled.length, immutableRanges: ranges.length,
    note: metadataOnly
      ? 'The checksum-pinned compiler reproduces all runtime bytes outside the immutable ranges and the IPFS digest in the Solidity CBOR trailer.'
      : 'Recompiled with the checksum-pinned official solc: the runtime equals the onchain runtime byte for byte, metadata included, outside the immutable ranges.'
        + (libraryGuard ? ' The library guard contains the verified deployment address.' : ''),
  };
  delete output.contracts[targetPath][targetName].evm.deployedBytecode;
}
fs.writeFileSync(outputPath, JSON.stringify({ compilerVersion: compiler.version(), input: recompile ? { ...input, settings: { ...input.settings, outputSelection: { '*': SELECTION } } } : input, output, ...(runtimeRecompiled ? { runtimeRecompiled } : {}) }));
// Read by compile-function-catalog.mjs into the provenance record.
const sidecar = outputPath.replace(/\.json$/, '.input-sources.json');
if (inputSources) fs.writeFileSync(sidecar, JSON.stringify(inputSources));
else fs.rmSync(sidecar, { force: true });
