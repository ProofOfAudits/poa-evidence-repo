// Read-only market inventory of the Silo V3 SiloFactory at block 26,392,435 on two providers.
import { Interface, keccak256 } from '/projects/sandbox/work/silo/ev/node_modules/ethers/lib.esm/index.js';
import { writeFileSync, readFileSync } from 'node:fs';

const BLOCK = '0x' + (26392435).toString(16);
const P = ['https://ethereum.drpc.org', 'https://rpc.mevblocker.io'];
const FACTORY = '0x1dab4a310447185144467076b116dac7aec3b48f';
const cfgAbi = JSON.parse(readFileSync(new URL('./cfg-sample.json', import.meta.url))).abi;
const cfg = new Interface(cfgAbi);
const fac = new Interface(['function getNextSiloId() view returns (uint256)', 'function idToSiloConfig(uint256) view returns (address)', 'function isSilo(address) view returns (bool)']);
let id = 0;
async function rpc(url, method, params) {
  for (let a = 0; a < 8; a++) {
    try {
      const r = await fetch(url, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ jsonrpc: '2.0', id: ++id, method, params }), signal: AbortSignal.timeout(30000) });
      const j = await r.json();
      if (j.error) throw Error(JSON.stringify(j.error));
      return j.result;
    } catch (e) { if (a === 7) throw e; await new Promise((r) => setTimeout(r, 1500 * (a + 1))); }
  }
}
async function both(method, params) {
  const [a, b] = await Promise.all(P.map((u) => rpc(u, method, params)));
  if (a !== b) throw Error(`providers differ for ${method} ${JSON.stringify(params)}`);
  return a;
}
const call = (to, iface, fn, args = []) => both('eth_call', [{ to, data: iface.encodeFunctionData(fn, args) }, BLOCK]).then((r) => iface.decodeFunctionResult(fn, r));
const next = Number((await call(FACTORY, fac, 'getNextSiloId'))[0]);
console.log('nextSiloId', next);
const markets = [];
for (let i = 3001; i < next; i++) {
  const c = String((await call(FACTORY, fac, 'idToSiloConfig', [i]))[0]).toLowerCase();
  if (/^0x0{40}$/.test(c)) { console.log('id', i, 'empty'); continue; }
  const [s0, s1] = (await call(c, cfg, 'getSilos')).map((x) => String(x).toLowerCase());
  const sides = [];
  for (const s of [s0, s1]) {
    const k = (await call(c, cfg, 'getConfig', [s]))[0];
    const isSilo = (await call(FACTORY, fac, 'isSilo', [s]))[0];
    sides.push({ silo: s, isSilo, token: k.token.toLowerCase(), protected: k.protectedShareToken.toLowerCase(), collateral: k.collateralShareToken.toLowerCase(), debt: k.debtShareToken.toLowerCase(), solvencyOracle: k.solvencyOracle.toLowerCase(), maxLtvOracle: k.maxLtvOracle.toLowerCase(), interestRateModel: k.interestRateModel.toLowerCase(), hookReceiver: k.hookReceiver.toLowerCase() });
  }
  markets.push({ id: i, config: c, sides });
  process.stdout.write(`${i} `);
}
// Runtime of every distinct component address.
const addrs = new Set();
for (const m of markets) { addrs.add(m.config); for (const s of m.sides) for (const k of ['silo', 'protected', 'collateral', 'debt', 'solvencyOracle', 'maxLtvOracle', 'interestRateModel', 'hookReceiver']) if (!/^0x0{40}$/.test(s[k])) addrs.add(s[k]); }
const code = {};
for (const a of addrs) {
  const c = await both('eth_getCode', [a, BLOCK]);
  const m = /^0x363d3d373d3d3d363d73([0-9a-f]{40})5af43d82803e903d91602b57fd5bf3$/i.exec(c);
  code[a] = { runtimeHash: keccak256(c), size: (c.length - 2) / 2, eip1167: m ? '0x' + m[1].toLowerCase() : null };
}
writeFileSync(new URL('./inventory.json', import.meta.url), JSON.stringify({ block: 26392435, factory: FACTORY, nextSiloId: next, markets, code }, null, 1));
console.log('\nmarkets', markets.length, 'addresses', addrs.size);
