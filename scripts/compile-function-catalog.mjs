import { readFile, writeFile, mkdir, rm } from 'node:fs/promises';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { execFile } from 'node:child_process';
import { promisify } from 'node:util';
import { fileURLToPath } from 'node:url';

const exec = promisify(execFile);
const dir = path.resolve(process.argv[2]);
const wrapper = path.resolve(process.argv[3]);
const manifest = JSON.parse(await readFile(path.join(dir, 'compilers/list.json')));
// Vyper release binaries pinned by sha256 in the protocol config (prepare-catalog-collection writes compilers/vyper.json).
const vyperList = JSON.parse(await readFile(path.join(dir, 'compilers/vyper.json'), 'utf8').catch(() => '{}'));
const worker = fileURLToPath(new URL('./catalog-compiler-worker.mjs', import.meta.url));
await mkdir(path.join(dir, 'ast'), { recursive: true });
for (const name of process.argv.slice(4)) {
  const snapshotPath = path.join(dir, `${name}.json`);
  const snapshot = JSON.parse(await readFile(snapshotPath));
  if (snapshot.compilation.language === 'Vyper') { await compileVyper(name, snapshot); continue; }
  const build = manifest.builds.find((b) => b.longVersion === snapshot.compilation.compilerVersion);
  if (!build) throw Error(`Unknown official compiler: ${snapshot.compilation.compilerVersion}`);
  const compilerPath = path.join(dir, 'compilers', build.path);
  const hash = '0x' + createHash('sha256').update(await readFile(compilerPath)).digest('hex');
  if (hash !== build.sha256) throw Error('Official compiler checksum mismatch');
  const output = path.join(dir, 'ast', `${name}.json`);
  try {
    await exec(process.execPath, ['--max-old-space-size=768', worker, snapshotPath, compilerPath, wrapper, output], { timeout: 90000, maxBuffer: 2 * 1024 * 1024 });
    const provenance = { compiler: build.longVersion, compilerSha256: build.sha256, compilerSource: `https://raw.githubusercontent.com/ethereum/solc-bin/gh-pages/bin/${build.path}`, analysis: 'ABI and compiler AST only; no deployment bytecode rebuilt' };
    // Present only when the worker compiled the metadata's source list instead of the full Sourcify input.
    const inputSources = await readFile(path.join(dir, 'ast', `${name}.input-sources.json`), 'utf8').then(JSON.parse, () => null);
    if (inputSources) provenance.inputSources = inputSources;
    // Non-Sourcify sources (snapshot.registry "blockscout"): the worker also rebuilt the runtime and matched it to the onchain code.
    if (['official-rebuild','blockscout'].includes(snapshot.registry) && snapshot.sourceUrl) {
      const { runtimeRecompiled } = JSON.parse(await readFile(output));
      if (!runtimeRecompiled?.exact && !runtimeRecompiled?.ipfsMetadataDigestDiffers) throw Error(`${name}: no matching runtime recompilation recorded`);
      Object.assign(provenance, { analysis: 'ABI and compiler AST; runtime bytecode rebuilt and matched to the onchain runtime', runtimeRecompiled });
    }
    await writeFile(path.join(dir, 'ast', `${name}.provenance.json`), JSON.stringify(provenance, null, 2));
    console.log(`${name}: compiler ABI and AST indexed`);
  } catch (error) {
    console.error(`${name}: ${error.stderr || error.message}`);
    process.exitCode = 1;
  }
}

/** Vyper: the pinned release binary's --standard-json with ast and abi output (no bytecode rebuilt). */
async function compileVyper(name, snapshot) {
  const version = snapshot.compilation.compilerVersion;
  const pinned = vyperList[version];
  if (!pinned) throw Error(`${name}: no pinned Vyper ${version} in compilers/vyper.json`);
  const compilerPath = path.join(dir, 'compilers', pinned.path);
  const hash = createHash('sha256').update(await readFile(compilerPath)).digest('hex');
  if (hash !== pinned.sha256) throw Error(`${name}: Vyper ${version} checksum mismatch`);
  const input = structuredClone(snapshot.stdJsonInput);
  input.sources = Object.fromEntries(Object.entries(snapshot.sources).map(([p, value]) => [p, { content: value.content }]));
  input.settings = { ...(input.settings ?? {}), outputSelection: { '*': ['ast', 'abi'] } };
  const inputPath = path.join(dir, 'ast', `${name}.vyper-input.json`);
  await writeFile(inputPath, JSON.stringify(input));
  try {
    const { stdout } = await exec(compilerPath, ['--version']);
    if (!stdout.trim().startsWith(version)) throw Error(`Compiler identity mismatch: ${stdout.trim()}`);
    const result = await exec(compilerPath, ['--standard-json', inputPath], { timeout: 90000, maxBuffer: 64 * 1024 * 1024 });
    const output = JSON.parse(result.stdout);
    const errors = (output.errors ?? []).filter((e) => e.severity === 'error');
    if (errors.length) throw Error(errors.map((e) => e.message).join('\n'));
    await writeFile(path.join(dir, 'ast', `${name}.json`), JSON.stringify({ compilerVersion: version, language: 'Vyper', input, output }));
    await writeFile(path.join(dir, 'ast', `${name}.provenance.json`), JSON.stringify({ compiler: `vyper-${version}`, compilerSha256: `0x${pinned.sha256}`, compilerSource: pinned.url, analysis: 'ABI and compiler AST only; no deployment bytecode rebuilt' }, null, 2));
    console.log(`${name}: Vyper ABI and AST indexed`);
  } catch (error) {
    console.error(`${name}: ${error.stderr || error.message}`);
    process.exitCode = 1;
  } finally {
    await rm(inputPath, { force: true });
  }
}
