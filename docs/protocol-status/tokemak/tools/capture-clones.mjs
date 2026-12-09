// Read-only two-provider capture of the Tokemak EIP-1167 clones at the pinned block: eth_getCode of every clone found on
// the docs Eth Mainnet list, in DestinationVaultRegistry/AutopoolRegistry.listVaults(), in a destination's getStats() or
// an autopool's autoPoolStrategy() (inventory/clones.json). Each runtime must be the canonical 45-byte EIP-1167 proxy.
// Usage: node capture-clones.mjs <collectionDir> <clones.json>
import { readFileSync, writeFileSync } from 'node:fs';
import path from 'node:path';

const [dir, clonesPath] = process.argv.slice(2);
const base = JSON.parse(readFileSync(path.join(dir, 'pinned-state.json')));
const number = base.block.number;
const clones = JSON.parse(readFileSync(clonesPath));
const endpoint = 'https://mainnet.gateway.tenderly.co';
const crossCheckEndpoint = 'https://rpc.mevblocker.io';
const request = []; const labels = [];
for (const [address, c] of Object.entries(clones)) {
  request.push({ jsonrpc: '2.0', id: request.length, method: 'eth_getCode', params: [address, number] });
  labels.push({ kind: 'eip1167-instance', protocol: 'tokemak', address, listedBy: c.sources });
}
async function send(url, batch) {
  for (let attempt = 1; ; attempt++) {
    try {
      const r = await fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(batch), signal: AbortSignal.timeout(30000) });
      if (!r.ok) throw Error(`${url}: HTTP ${r.status}`);
      const body = await r.json();
      if (!Array.isArray(body) || body.length !== batch.length || body.some((x) => x.error)) throw Error(`${url}: ${JSON.stringify(body).slice(0, 200)}`);
      return body.map(({ jsonrpc, id, result }) => ({ jsonrpc, id, result }));
    } catch (e) {
      if (attempt >= 12) throw e;
      await new Promise((s) => setTimeout(s, Math.min(30000, 2000 * attempt)));
    }
  }
}
const response = []; const crossCheckResponse = [];
for (let i = 0; i < request.length; i += 3) {
  const batch = request.slice(i, i + 3);
  const [a, b] = await Promise.all([send(endpoint, batch), send(crossCheckEndpoint, batch)]);
  response.push(...a); crossCheckResponse.push(...b);
  await new Promise((s) => setTimeout(s, 200));
}
response.sort((a, b) => a.id - b.id); crossCheckResponse.sort((a, b) => a.id - b.id);
const problems = [];
const cross = new Map(crossCheckResponse.map((r) => [r.id, r.result]));
for (const r of response) {
  const l = labels[r.id];
  if (r.result !== cross.get(r.id)) problems.push(`${l.address}: providers differ`);
  const m = /^0x363d3d373d3d3d363d73([0-9a-f]{40})5af43d82803e903d91602b57fd5bf3$/i.exec(r.result);
  if (!m || '0x' + m[1].toLowerCase() !== clones[l.address].target) problems.push(`${l.address}: not an EIP-1167 proxy of ${clones[l.address].target}`);
}
const out = { schemaVersion: 'poa-pinned-extension-v1', base: { file: 'pinned-state.json', block: number, blockHash: base.block.hash }, endpoint, crossCheckEndpoint, capturedAt: new Date().toISOString(),
  note: 'Tokemak Autopilot EIP-1167 clones (destinations, autopools, stats calculators, autopool strategies): eth_getCode at the pinned block on two providers. Each clone is an instance of the catalog class its runtime names.', labels, request, response, crossCheckResponse };
writeFileSync(path.join(dir, 'pinned-state-tokemak-2026-12-09-clones.json'), JSON.stringify(out));
for (const p of problems) console.error(p);
console.log(`${request.length} clone runtimes; ${problems.length} problems`);
process.exitCode = problems.length ? 1 : 0;
