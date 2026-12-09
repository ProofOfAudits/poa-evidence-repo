"""Spot-check catalog runtime hashes at block 26,392,435 via public RPC, plus EIP-1167 instance members."""
import json, random, sys, urllib.request
sys.path.insert(0, '/projects/sandbox/work/review-bt/pylib')
from Crypto.Hash import keccak
W = '/projects/sandbox/work/review-bt'
BLOCK = hex(26392435)
RPCS = ['https://eth.drpc.org', 'https://mainnet.gateway.tenderly.co']
def rpc(url, method, params):
    req = urllib.request.Request(url, json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': method, 'params': params}).encode(),
                                 {'content-type': 'application/json', 'user-agent': 'poa-review'})
    return json.load(urllib.request.urlopen(req, timeout=60))['result']
def k(hexcode):
    h = keccak.new(digest_bits=256); h.update(bytes.fromhex(hexcode[2:])); return '0x' + h.hexdigest()
out = {}
for pid, f in [('balancerv3', 'balancerv3-9525e82b12b7fc67'), ('tokemak', 'tokemak-9e8f346edf39677f')]:
    cat = json.load(open(f'{W}/repo/data/catalog/{f}.json'))
    blk = rpc(RPCS[0], 'eth_getBlockByNumber', [BLOCK, False])['hash']
    rows = []
    rnd = random.Random(26392435)
    sample = rnd.sample(cat['contracts'], 10)
    for c in sample:
        codes = [rpc(u, 'eth_getCode', [c['address'], BLOCK]) for u in RPCS]
        hs = [k(x) for x in codes]
        rows.append({'id': c['id'], 'address': c['address'], 'catalogRuntimeHash': c['runtimeHash'], 'onchainRecorded': c['onchain']['runtimeHash'],
                     'rpcHashes': hs, 'ok': len(set(hs)) == 1 and hs[0] == c['runtimeHash'] == c['onchain']['runtimeHash']})
    # instance-class members
    classes = [c for c in cat['contracts'] if c.get('eip1167Instances')]
    mem = []
    for c in classes:
        for m in c['eip1167Instances']['members']: mem.append((c, m))
    inst = []
    for c, m in rnd.sample(mem, min(10, len(mem))):
        code = rpc(RPCS[0], 'eth_getCode', [m['address'], BLOCK])
        impl = None
        if code.startswith('0x363d3d373d3d3d363d73') and len(code) == 2 + 90:
            impl = '0x' + code[22:62]
        inst.append({'class': c['id'], 'classAddress': c['address'], 'member': m['address'], 'recordedHash': m['runtimeHash'], 'rpcHash': k(code),
                     'implementation': impl, 'ok': k(code) == m['runtimeHash'] and impl == c['address'].lower()})
    out[pid] = {'blockHash': blk, 'snapshotHash': cat['snapshotHash'], 'blockOk': blk == cat['snapshotHash'], 'contracts': rows, 'instances': inst,
                'instanceClasses': len(classes), 'instanceMembers': len(mem)}
    print(pid, 'block', blk == cat['snapshotHash'], 'contracts ok', sum(r['ok'] for r in rows), '/', len(rows), 'instances ok', sum(r['ok'] for r in inst), '/', len(inst))
    for r in rows + inst:
        if not r['ok']: print('  FAIL', r)
json.dump(out, open(f'{W}/out/catalog-onchain.json', 'w'), indent=1)
