// Sourcify v2 status (read-only) for every class address of the inventory and its linked libraries.
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
const inv = JSON.parse(readFileSync('inventory.json'));
const cache = existsSync('sourcify.json') ? JSON.parse(readFileSync('sourcify.json')) : {};
const want = new Set(process.argv.slice(2).map((a) => a.toLowerCase()));
if (!want.size) for (const x of inv.list) { if (x.kind === 'direct') want.add(x.address); if (x.target) want.add(x.target); }
async function get(a) {
  for (let i = 1; ; i++) {
    const r = await fetch(`https://sourcify.dev/server/v2/contract/1/${a}?fields=compilation,runtimeBytecode.linkReferences`, { signal: AbortSignal.timeout(60000) }).catch((e) => ({ ok: false, status: String(e) }));
    if (r.status === 404) return { match: null };
    if (r.ok) {
      const j = await r.json();
      const libs = new Set();
      for (const v of Object.values(j.runtimeBytecode?.linkReferences ?? j.linkReferences ?? {})) for (const n of Object.keys(v)) libs.add(n);
      return { match: j.match, runtimeMatch: j.runtimeMatch, creationMatch: j.creationMatch, target: `${j.compilation?.fullyQualifiedName}`, compiler: j.compilation?.compilerVersion, libraries: j.compilation?.compilerSettings?.libraries ?? null, };
    }
    if (i > 6) return { match: 'error', error: String(r.status) };
    await new Promise((s) => setTimeout(s, 3000 * i));
  }
}
for (const a of want) {
  if (cache[a] && cache[a].match !== 'error') continue;
  cache[a] = await get(a);
  writeFileSync('sourcify.json', JSON.stringify(cache, null, 1));
}
const c = {}; for (const a of want) c[cache[a].match] = (c[cache[a].match] ?? 0) + 1;
console.log(want.size, c);
