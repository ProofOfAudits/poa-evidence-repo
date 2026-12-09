// Read-only dependency discovery at block 26,392,435 on two providers: SystemRegistry address getters, each autopool's
// rewarder/strategy/factory, each proxy's EIP-1967 admin slot, each destination vault's factory/getSystemRegistry, and
// the runtime kind of every new address found.
import { readFileSync, writeFileSync } from 'node:fs';
import { Interface } from '/projects/sandbox/work/tokemak/ev/node_modules/ethers/lib.esm/index.js';

const BLOCK = '0x' + (26392435).toString(16);
const P = ['https://mainnet.gateway.tenderly.co', 'https://rpc.mevblocker.io'];
const ADMIN = '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103';
const IMPL = '0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc';
async function send(url, batch) {
  for (let a = 1; ; a++) {
    try {
      const r = await fetch(url, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(batch), signal: AbortSignal.timeout(30000) });
      if (!r.ok) throw Error(`HTTP ${r.status}`);
      const b = await r.json();
      if (!Array.isArray(b) || b.length !== batch.length) throw Error(JSON.stringify(b).slice(0, 200));
      return b.sort((x, y) => x.id - y.id).map((x) => (x.error ? { error: x.error.message } : x.result));
    } catch (e) { if (a > 20) throw e; await new Promise((s) => setTimeout(s, Math.min(30000, 2000 * a))); }
  }
}
async function two(reqs) {
  const out = [];
  for (let i = 0; i < reqs.length; i += 5) {
    const batch = reqs.slice(i, i + 5).map((r, j) => ({ jsonrpc: '2.0', id: j, ...r }));
    const [a, b] = await Promise.all(P.map((u) => send(u, batch)));
    a.forEach((v, j) => { if (JSON.stringify(v) !== JSON.stringify(b[j])) throw Error(`provider mismatch ${JSON.stringify(batch[j])}`); });
    out.push(...a); await new Promise((s) => setTimeout(s, 400));
  }
  return out;
}
const inv = JSON.parse(readFileSync('inventory.json'));
const abiOf = async (a) => (await (await fetch(`https://sourcify.dev/server/v2/contract/1/${a}?fields=abi`)).json()).abi;
const sr = new Interface(await abiOf('0x2218F90A98b0C070676f249EF44834686dAa4285'));
const getters = sr.fragments.filter((f) => f.type === 'function' && f.inputs.length === 0 && f.outputs.length === 1 && f.outputs[0].type === 'address' && ['view', 'pure'].includes(f.stateMutability));
const calls = [];
const q = (to, sig, label) => { const i = new Interface([`function ${sig} view returns (address)`]); calls.push({ label: { to, sig, ...label }, req: { method: 'eth_call', params: [{ to, data: i.encodeFunctionData(sig.split('(')[0]) }, BLOCK] } }); };
for (const g of getters) q('0x2218f90a98b0c070676f249ef44834686daa4285', `${g.name}()`, { from: 'SystemRegistry' });
for (const a of inv.autopools) for (const s of ['rewarder()', 'autoPoolStrategy()', 'factory()', 'getSystemRegistry()']) q(a, s, { from: 'autopool' });
for (const a of inv.destinations) for (const s of ['getSystemRegistry()']) q(a, s, { from: 'destination' });
for (const x of inv.list.filter((x) => x.kind === 'eip1967')) calls.push({ label: { to: x.address, sig: 'adminSlot', from: 'proxy' }, req: { method: 'eth_getStorageAt', params: [x.address, ADMIN, BLOCK] } });
const res = await two(calls.map((c) => c.req));
const found = calls.map((c, i) => ({ ...c.label, value: res[i]?.error ? null : '0x' + String(res[i]).slice(-40), error: res[i]?.error ?? null }));
const known = new Set(inv.list.map((x) => x.address));
const fresh = [...new Set(found.filter((f) => f.value && !/^0x0{40}$/.test(f.value) && f.value !== '0x000000000000000000000000000000000000dead' && !known.has(f.value)).map((f) => f.value))];
const codes = await two(fresh.flatMap((a) => [{ method: 'eth_getCode', params: [a, BLOCK] }, { method: 'eth_getStorageAt', params: [a, IMPL, BLOCK] }]));
const extra = fresh.map((a, i) => {
  const code = codes[2 * i];
  const m = /^0x363d3d373d3d3d363d73([0-9a-f]{40})5af43d82803e903d91602b57fd5bf3$/i.exec(code);
  return { address: a, codeSize: (code.length - 2) / 2, kind: code === '0x' ? 'no-code' : m ? 'eip1167' : BigInt(codes[2 * i + 1]) ? 'eip1967' : 'direct', target: m ? '0x' + m[1].toLowerCase() : BigInt(codes[2 * i + 1]) ? '0x' + codes[2 * i + 1].slice(-40) : null, via: found.filter((f) => f.value === a).map((f) => `${f.from} ${f.to}.${f.sig}`) };
});
writeFileSync('deps.json', JSON.stringify({ found, extra }, null, 1));
for (const e of extra) console.log(e.address, e.kind, e.target, e.codeSize, e.via.slice(0, 2).join('; '), e.via.length);
const dvsr = new Set(found.filter((f) => f.from === 'destination').map((f) => f.value));
console.log('destination getSystemRegistry values', [...dvsr]);
