// Groups enumeration members into classes the way capture-catalog-state.mjs does (runtime equal to a verified sample's
// outside the sample's immutable ranges), so the config names one sample per class and no member is left without one.
// Read-only: Sourcify runtimeBytecode of the verified candidates, eth_getCode of every member on two providers.
import { readFileSync, writeFileSync } from 'node:fs';
import { keccak256 } from '/projects/sandbox/work/tokemak/ev/node_modules/ethers/lib.esm/index.js';

const BLOCK = '0x' + (26392435).toString(16);
const P = ['https://mainnet.gateway.tenderly.co', 'https://rpc.mevblocker.io'];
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
async function codes(addrs) {
  const out = {};
  for (let i = 0; i < addrs.length; i += 5) {
    const batch = addrs.slice(i, i + 5).map((a, j) => ({ jsonrpc: '2.0', id: j, method: 'eth_getCode', params: [a, BLOCK] }));
    const [x, y] = await Promise.all(P.map((u) => send(u, batch)));
    x.forEach((v, j) => { if (v !== y[j]) throw Error(`mismatch ${addrs[i + j]}`); out[addrs[i + j]] = v; });
    await new Promise((s) => setTimeout(s, 300));
  }
  return out;
}
const src = JSON.parse(readFileSync('sourcify.json'));
const inv = JSON.parse(readFileSync('inventory.json'));
const deps = JSON.parse(readFileSync('deps.json'));
const dvd = JSON.parse(readFileSync('dvdeps.json'));
const verified = (a) => ['match', 'exact_match'].includes(src[a]?.match);
const ranges = {};
async function immutables(a) {
  if (ranges[a]) return ranges[a];
  const j = await (await fetch(`https://sourcify.dev/server/v2/contract/1/${a}?fields=runtimeBytecode`)).json();
  ranges[a] = { refs: Object.values(j.runtimeBytecode.immutableReferences ?? {}).flat(), onchain: j.runtimeBytecode.onchainBytecode };
  return ranges[a];
}
const masked = (hex, refs) => { const b = Buffer.from(hex.slice(2), 'hex'); for (const r of refs) if (r.start + r.length <= b.length) b.fill(0, r.start, r.start + r.length); return keccak256(b); };
async function group(name, members) {
  members = [...new Set(members)];
  const code = await codes(members);
  const classes = [];
  for (const a of members.filter(verified)) {
    const im = await immutables(a);
    if (im.onchain.toLowerCase() !== code[a].toLowerCase()) throw Error(`${a}: Sourcify onchain differs from eth_getCode`);
    if (classes.some((c) => masked(code[a], c.refs) === c.hash)) continue;
    classes.push({ sample: a, refs: im.refs, hash: masked(code[a], im.refs), compiler: src[a].compiler, target: src[a].target });
  }
  const result = { name, classes: classes.map((c) => ({ sample: c.sample, compiler: c.compiler, target: c.target, members: [] })), others: [] };
  for (const a of members) {
    const owners = classes.map((c, i) => (masked(code[a], c.refs) === c.hash ? i : -1)).filter((i) => i >= 0);
    if (owners.length === 1) result.classes[owners[0]].members.push(a);
    else result.others.push({ address: a, owners: owners.length, size: (code[a].length - 2) / 2, eip1167: /^0x363d3d37/.test(code[a]) });
  }
  console.log(name, result.classes.map((c) => `${c.sample} ${c.compiler} ${c.members.length}`), 'others', result.others.length, result.others.filter((o) => !o.eip1167).map((o) => o.address));
  return result;
}
const apRewarders = deps.found.filter((f) => f.from === 'autopool' && f.sig === 'rewarder()').map((f) => f.value);
const out = {
  autopoolRewarders: await group('autopool-rewarders', apRewarders),
  destinationRewarders: await group('destination-rewarders', dvd.rows.map((r) => r.rewarder)),
  autopools: await group('autopools', inv.autopools),
};
writeFileSync('grouping.json', JSON.stringify(out, null, 1));
