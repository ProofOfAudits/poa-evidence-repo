// Read-only two-provider capture of the Silo market wiring and the EIP-1167 clone runtimes at the pinned block.
// Usage: node capture-markets.mjs <collectionDir> <catalogSourceConfig>
import { readFileSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { Interface } from '/projects/sandbox/work/silo/ev/node_modules/ethers/lib.esm/index.js';

const [dir, configPath] = process.argv.slice(2);
const base = JSON.parse(readFileSync(path.join(dir, 'pinned-state.json')));
const number = base.block.number;
const config = JSON.parse(readFileSync(configPath));
const cfgAbi = JSON.parse(readFileSync(path.join(dir, '0x03c34bdaeef79c201deab697d46437809b12f147.json'))).abi;
const cfg = new Interface(cfgAbi);
const endpoint = 'https://ethereum.drpc.org';
const crossCheckEndpoint = 'https://rpc.mevblocker.io';
const configs = config.instanceEnumerations.find((x) => x.id === 'silo-configs').list.static.map((a) => a.toLowerCase());
const request = []; const labels = [];
const push = (method, params, label) => { request.push({ jsonrpc: '2.0', id: request.length, method, params }); labels.push(label); };
const inv = JSON.parse(readFileSync(new URL('./inventory.json', import.meta.url)));
for (const m of inv.markets) {
  push('eth_call', [{ to: m.config, data: cfg.encodeFunctionData('getSilos', []) }, number], { kind: 'silo-market-read', config: m.config, method: 'getSilos' });
  for (const s of m.sides) push('eth_call', [{ to: m.config, data: cfg.encodeFunctionData('getConfig', [s.silo]) }, number], { kind: 'silo-market-read', config: m.config, method: 'getConfig', silo: s.silo });
}
for (const { address } of config.eip1167Clones) push('eth_getCode', [address, number], { kind: 'eip1167-runtime', protocol: 'silo', address });

async function send(url, batch) {
  for (let attempt = 1; ; attempt++) {
    try {
      const r = await fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(batch), signal: AbortSignal.timeout(30000) });
      if (r.status === 429) throw Error('429');
      if (!r.ok) throw Error(`${url}: HTTP ${r.status}`);
      const body = await r.json();
      if (!Array.isArray(body) || body.length !== batch.length) throw Error('malformed');
      if (body.some((x) => x.error)) throw Error(JSON.stringify(body.find((x) => x.error).error));
      return body.map(({ jsonrpc, id, result }) => ({ jsonrpc, id, result }));
    } catch (e) {
      if (attempt >= 10) throw e;
      await new Promise((s) => setTimeout(s, Math.min(30000, 1500 * 2 ** (attempt - 1))));
    }
  }
}
const response = []; const crossCheckResponse = [];
for (let i = 0; i < request.length; i += 3) {
  const batch = request.slice(i, i + 3);
  const [a, b] = await Promise.all([send(endpoint, batch), send(crossCheckEndpoint, batch)]);
  response.push(...a); crossCheckResponse.push(...b);
  if (i % 150 === 0) console.log(`${i + batch.length} / ${request.length}`);
}
response.sort((a, b) => a.id - b.id); crossCheckResponse.sort((a, b) => a.id - b.id);
const problems = [];
const byId = new Map(response.map((r) => [r.id, r.result]));
for (const r of crossCheckResponse) if (JSON.stringify(r.result) !== JSON.stringify(byId.get(r.id))) problems.push(`request ${r.id} differs between providers`);
// Wiring: getConfig(silo) names every clone and market component the inventory lists; every clone is a canonical EIP-1167 proxy of its configured implementation.
const impl = new Map(config.eip1167Clones.map((c) => [c.address, c.implementation]));
const named = new Set();
for (const [i, l] of labels.entries()) {
  if (l.kind === 'silo-market-read' && l.method === 'getSilos') {
    const [s0, s1] = cfg.decodeFunctionResult('getSilos', byId.get(i)).map((x) => String(x).toLowerCase());
    const m = inv.markets.find((x) => x.config === l.config);
    if (s0 !== m.sides[0].silo || s1 !== m.sides[1].silo) problems.push(`${l.config}: getSilos differs from the inventory`);
    if (!configs.includes(l.config)) problems.push(`${l.config}: not an enumerated SiloConfig`);
  }
  if (l.kind === 'silo-market-read' && l.method === 'getConfig') {
    const k = cfg.decodeFunctionResult('getConfig', byId.get(i))[0];
    for (const f of ['silo', 'protectedShareToken', 'collateralShareToken', 'debtShareToken', 'solvencyOracle', 'maxLtvOracle', 'interestRateModel', 'hookReceiver']) named.add(String(k[f]).toLowerCase());
  }
  if (l.kind === 'eip1167-runtime') {
    const m = /^0x363d3d373d3d3d363d73([0-9a-f]{40})5af43d82803e903d91602b57fd5bf3$/i.exec(byId.get(i));
    if (!m || '0x' + m[1].toLowerCase() !== impl.get(l.address)) problems.push(`${l.address}: not an EIP-1167 proxy of ${impl.get(l.address)}`);
  }
}
for (const { address } of config.eip1167Clones) if (!named.has(address)) problems.push(`${address}: no market getConfig names this clone`);
const out = { schemaVersion: 'poa-pinned-extension-v1', base: { file: 'pinned-state.json', block: number, blockHash: base.block.hash }, endpoint, crossCheckEndpoint, capturedAt: new Date().toISOString(), note: 'Silo V3 market wiring: SiloConfig getSilos() and getConfig(silo) of the 53 markets, and eth_getCode of every EIP-1167 clone they name (silos, share tokens, hook receivers, interest rate models, oracles).', labels, request, response, crossCheckResponse };
writeFileSync(path.join(dir, 'pinned-state-silo-2026-12-09-markets.json'), JSON.stringify(out));
for (const p of problems) console.error(p);
console.log(`${request.length} reads; ${config.eip1167Clones.length} clones; ${problems.length} problems`);
process.exitCode = problems.length ? 1 : 0;
