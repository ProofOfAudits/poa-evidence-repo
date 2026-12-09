// Read-only inventory of the Tokemak Autopilot Ethereum deployment at block 26,392,435 (two providers).
// Classifies every docs-listed address, every DestinationVaultRegistry vault and every AutopoolRegistry vault.
import { readFileSync, writeFileSync } from 'node:fs';
import { Interface } from '/projects/sandbox/work/tokemak/ev/node_modules/ethers/lib.esm/index.js';

const BLOCK = '0x' + (26392435).toString(16);
const P = ['https://mainnet.gateway.tenderly.co', 'https://rpc.mevblocker.io'];
const IMPL = '0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc';
const BEACON = '0xa3f0ad74e5423aebfd80d3ef4346578335a9a72aeaee59ff6cb3582b35133d50';
async function send(url, batch) {
  for (let a = 1; ; a++) {
    try {
      const r = await fetch(url, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(batch), signal: AbortSignal.timeout(30000) });
      if (!r.ok) throw Error(`HTTP ${r.status}`);
      const b = await r.json();
      if (!Array.isArray(b) || b.length !== batch.length || b.some((x) => x.error)) throw Error(JSON.stringify(b).slice(0, 200));
      return b.sort((x, y) => x.id - y.id).map((x) => x.result);
    } catch (e) { if (a > 20) throw e; await new Promise((s) => setTimeout(s, Math.min(30000, 2000 * a))); }
  }
}
async function two(reqs) {
  const out = [];
  for (let i = 0; i < reqs.length; i += 10) {
    const batch = reqs.slice(i, i + 10).map((r, j) => ({ jsonrpc: '2.0', id: j, ...r }));
    const [a, b] = await Promise.all(P.map((u) => send(u, batch)));
    a.forEach((v, j) => { if (JSON.stringify(v) !== JSON.stringify(b[j])) throw Error(`provider mismatch ${JSON.stringify(batch[j])}`); });
    out.push(...a);
  }
  return out;
}
const reg = new Interface(['function listVaults() view returns (address[])']);
const [dvs, pools] = await two([
  { method: 'eth_call', params: [{ to: '0x3AaC1CE01127593CA0c7f87b1Aedb1E153e152aE', data: reg.encodeFunctionData('listVaults') }, BLOCK] },
  { method: 'eth_call', params: [{ to: '0x7E5828a3A6Ae75426d739E798140513A2E2964E4', data: reg.encodeFunctionData('listVaults') }, BLOCK] },
]);
const destinations = [...reg.decodeFunctionResult('listVaults', dvs)[0]].map((a) => a.toLowerCase());
const autopools = [...reg.decodeFunctionResult('listVaults', pools)[0]].map((a) => a.toLowerCase());
const docs = JSON.parse(readFileSync('docs-eth.json'));
const all = new Map();
for (const d of docs) all.set(d.address, { address: d.address, docs: { section: d.section, label: d.label } });
for (const a of destinations) (all.get(a) ?? all.set(a, { address: a }).get(a)).destinationRegistry = true;
for (const a of autopools) (all.get(a) ?? all.set(a, { address: a }).get(a)).autopoolRegistry = true;
const list = [...all.values()];
const reqs = list.flatMap((x) => [
  { method: 'eth_getCode', params: [x.address, BLOCK] },
  { method: 'eth_getStorageAt', params: [x.address, IMPL, BLOCK] },
  { method: 'eth_getStorageAt', params: [x.address, BEACON, BLOCK] },
]);
const res = await two(reqs);
list.forEach((x, i) => {
  const code = res[3 * i];
  const m = /^0x363d3d373d3d3d363d73([0-9a-f]{40})5af43d82803e903d91602b57fd5bf3$/i.exec(code);
  x.codeSize = (code.length - 2) / 2;
  x.kind = code === '0x' ? 'no-code' : m ? 'eip1167' : BigInt(res[3 * i + 1]) ? 'eip1967' : BigInt(res[3 * i + 2]) ? 'beacon' : 'direct';
  if (m) x.target = '0x' + m[1].toLowerCase();
  if (x.kind === 'eip1967') x.target = '0x' + res[3 * i + 1].slice(-40);
  if (x.kind === 'beacon') x.beacon = '0x' + res[3 * i + 2].slice(-40);
  x.code = code;
});
writeFileSync('inventory.json', JSON.stringify({ block: 26392435, providers: P, destinations, autopools, list }, null, 1));
const c = {}; for (const x of list) c[x.kind] = (c[x.kind] ?? 0) + 1;
console.log(destinations.length, autopools.length, list.length, c);
