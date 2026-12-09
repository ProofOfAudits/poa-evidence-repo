// Read-only: Sourcify v2 and Blockscout verification state for every non-clone Silo address, plus linked libraries.
import { readFileSync, writeFileSync } from 'node:fs';
const inv = JSON.parse(readFileSync(new URL('./inventory.json', import.meta.url)));
const official = readFileSync(new URL('./official.txt', import.meta.url), 'utf8').trim().split('\n').map((l) => { const [f, a] = l.split(' '); return { file: f, address: a.toLowerCase() }; });
const want = new Map();
for (const o of official) want.set(o.address, { labels: [`official:${o.file}`] });
for (const [a, c] of Object.entries(inv.code)) {
  if (c.eip1167) { const t = want.get(c.eip1167) ?? { labels: [] }; if (!t.labels.includes('clone-implementation')) t.labels.push('clone-implementation'); want.set(c.eip1167, t); }
  else { const t = want.get(a) ?? { labels: [] }; t.labels.push('market-direct'); want.set(a, t); }
}
const out = {};
async function get(url) {
  for (let i = 0; i < 6; i++) {
    const r = await fetch(url, { signal: AbortSignal.timeout(60000) }).catch(() => null);
    if (r && r.status === 429) { await new Promise((s) => setTimeout(s, 10000)); continue; }
    if (!r) { await new Promise((s) => setTimeout(s, 3000)); continue; }
    return { status: r.status, json: r.status === 200 ? await r.json() : null };
  }
  return { status: 'failed', json: null };
}
const queue = [...want.keys()];
const libs = new Set();
while (queue.length) {
  const a = queue.shift();
  if (out[a]) continue;
  await new Promise((s) => setTimeout(s, 700));
  const s = await get(`https://sourcify.dev/server/v2/contract/1/${a}?fields=compilation,runtimeMatch,creationMatch`);
  const b = await get(`https://eth.blockscout.com/api/v2/smart-contracts/${a}`);
  const bj = b.json ?? {};
  const libraries = s.json?.compilation?.compilerSettings?.libraries ?? {};
  const bsLibs = (bj.external_libraries ?? []).map((l) => ({ name: l.name, address: l.address_hash.toLowerCase() }));
  const linked = [...Object.entries(libraries).flatMap(([p, m]) => Object.entries(m).map(([n, x]) => ({ name: `${p}:${n}`, address: x.toLowerCase() }))), ...bsLibs];
  for (const l of linked) if (!want.has(l.address)) { want.set(l.address, { labels: [`linked-library:${l.name}`] }); queue.push(l.address); } else if (!want.get(l.address).labels.some((x) => x.startsWith('linked-library'))) want.get(l.address).labels.push(`linked-library:${l.name}`);
  out[a] = {
    labels: want.get(a).labels,
    sourcify: s.status === 200 ? { runtimeMatch: s.json.runtimeMatch, creationMatch: s.json.creationMatch, fqn: s.json.compilation?.fullyQualifiedName, compiler: s.json.compilation?.compilerVersion } : s.status,
    blockscout: b.status === 200 ? { verified: !!bj.is_verified, full: !!bj.is_fully_verified, partial: !!bj.is_partially_verified, name: bj.name, path: bj.file_path, compiler: bj.compiler_version, viaSourcify: !!bj.is_verified_via_sourcify } : b.status,
    linked,
  };
  console.log(a, JSON.stringify(out[a].labels), JSON.stringify(out[a].sourcify), JSON.stringify(out[a].blockscout).slice(0, 160));
}
writeFileSync(new URL('./registry-status.json', import.meta.url), JSON.stringify(out, null, 1));
