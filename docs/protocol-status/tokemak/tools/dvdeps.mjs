import { readFileSync, writeFileSync } from 'node:fs';
import { Interface } from '/projects/sandbox/work/tokemak/ev/node_modules/ethers/lib.esm/index.js';
const BLOCK = '0x' + (26392435).toString(16);
const P = ['https://mainnet.gateway.tenderly.co', 'https://rpc.mevblocker.io'];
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
    out.push(...a); await new Promise((s) => setTimeout(s, 300));
  }
  return out;
}
const inv = JSON.parse(readFileSync('inventory.json'));
const sigs = ['rewarder()', 'getStats()', 'extension()'];
const reqs = inv.destinations.flatMap((a) => sigs.map((s) => ({ method: 'eth_call', params: [{ to: a, data: new Interface([`function ${s} view returns (address)`]).encodeFunctionData(s.slice(0, -2)) }, BLOCK] })));
const r = await two(reqs);
const rows = inv.destinations.map((a, i) => Object.fromEntries([['address', a], ...sigs.map((s, j) => [s.slice(0, -2), r[3 * i + j]?.error ? null : '0x' + String(r[3 * i + j]).slice(-40)])]));
const uniq = [...new Set(rows.flatMap((x) => [x.rewarder, x.getStats, x.extension]).filter((a) => a && !/^0x0{40}$/.test(a)))];
const codes = await two(uniq.flatMap((a) => [{ method: 'eth_getCode', params: [a, BLOCK] }, { method: 'eth_getStorageAt', params: [a, IMPL, BLOCK] }]));
const kind = {};
uniq.forEach((a, i) => { const c = codes[2 * i]; const m = /^0x363d3d373d3d3d363d73([0-9a-f]{40})5af43d82803e903d91602b57fd5bf3$/i.exec(c); kind[a] = { codeSize: (c.length - 2) / 2, kind: c === '0x' ? 'no-code' : m ? 'eip1167' : BigInt(codes[2 * i + 1]) ? 'eip1967' : 'direct', target: m ? '0x' + m[1].toLowerCase() : null }; });
writeFileSync('dvdeps.json', JSON.stringify({ rows, kind }, null, 1));
const sum = {}; for (const x of rows) for (const s of ['rewarder', 'getStats', 'extension']) { const k = x[s] ? (kind[x[s]]?.kind ?? 'zero') : 'error'; sum[`${s}:${k}`] = (sum[`${s}:${k}`] ?? 0) + 1; }
console.log(sum, 'unique', uniq.length);
