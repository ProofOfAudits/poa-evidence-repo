"""Writes scripts/catalog-sources/silo.json from the read-only inventory (inventory.json, registry-status.json, official.txt)."""
import json, sys
sys.path.insert(0, '/projects/sandbox/work/silo/tmp/py')
T = '/projects/sandbox/work/silo/tmp/'
inv = json.load(open(T + 'inventory.json'))
reg = json.load(open(T + 'registry-status.json'))
REPO = 'silo-finance/silo-contracts-v2'
COMMIT = 'ed18f3a33be1a08e786279c50b914b1d6eaf04c7'
official = {}
for line in open(T + 'official.txt').read().strip().split('\n'):
    f, a = line.split(' ')
    pkg, name = f.split('/')
    official[a.lower()] = f'{pkg}/deployments/mainnet/{name}'

SAMPLE_CONFIG = '0x03c34bdaeef79c201deab697d46437809b12f147'
configs = [m['config'] for m in inv['markets']]
# Where each market-direct or clone-implementation address is used.
uses = {}
for m in inv['markets']:
    uses.setdefault(m['config'], []).append(f"SiloConfig of market {m['id']}")
    for s in m['sides']:
        for k in ['solvencyOracle', 'maxLtvOracle', 'interestRateModel', 'hookReceiver']:
            a = s[k]
            if a == '0x' + '0' * 40:
                continue
            c = inv['code'][a]
            tgt = c['eip1167'] or a
            label = f"{k} of silo {s['silo']} (market {m['id']})" if not c['eip1167'] else f"implementation of the EIP-1167 {k} {a} (market {m['id']})"
            if label not in uses.setdefault(tgt, []):
                uses[tgt].append(label)
        for k in ['silo', 'protected', 'debt']:
            tgt = inv['code'][s[k]]['eip1167']
            uses.setdefault(tgt, [])
            if f'implementation of the {k} EIP-1167 clones' not in uses[tgt]:
                uses[tgt].append(f'implementation of the {k} EIP-1167 clones')

contracts = []
missing = []
linked_by = {}
for a, v in reg.items():
    for l in v['linked']:
        linked_by.setdefault(l['address'], set()).add(a)
for a, v in reg.items():
    if a in configs and a != SAMPLE_CONFIG:
        continue  # enumeration members of the SiloConfig instance class
    s, b = v['sourcify'], v['blockscout']
    sourcify = isinstance(s, dict)
    bs_full = isinstance(b, dict) and b['full']
    bs_partial = isinstance(b, dict) and b['partial'] and not b['full']
    if not (sourcify or bs_full or bs_partial):
        missing.append(a)
        continue
    lib = any(x.startswith('linked-library') for x in v['labels']) and a not in official and a not in uses
    e = {'key': a, 'address': a, 'role': 'linked library' if lib else ('instance class' if a == SAMPLE_CONFIG else 'direct contract'), 'storage': 'self'}
    if not sourcify:
        e['sourceRegistry'] = 'blockscout'
        if bs_partial:
            e['blockscoutShape'] = 'bytecode-db'
    if a in official:
        e['deployments'] = {'file': official[a], 'pointer': '/address'}
    elif a == SAMPLE_CONFIG:
        e['instances'] = {'enumeration': 'silo-configs'}
        e['deploymentNote'] = 'SiloConfig of market 3029 (SiloFactory.idToSiloConfig at the pinned block, pinned-state-silo-2026-12-09.json); Sourcify exact_match.'
        e['sampleNote'] = 'Every SiloConfig that SiloFactory.idToSiloConfig(3001..3053) names at the pinned block has this runtime outside the immutable ranges (SiloDeployer creates each with new SiloConfig; the immutables hold the market addresses and parameters).'
    elif lib:
        e['deploymentNote'] = 'Linked library named in the verified compiler settings of ' + ', '.join(sorted(linked_by.get(a, []))) + '.'
    else:
        e['deploymentNote'] = '; '.join(uses.get(a, ['?'])[:6]) + (f' (and {len(uses[a]) - 6} more)' if len(uses.get(a, [])) > 6 else '') + '. Read from the SiloConfig getConfig(silo) of the 53 markets at the pinned block on two providers (pinned-state-silo-2026-12-09-markets.json).'
    contracts.append(e)

def sortkey(e):
    order = {'direct contract': 0, 'instance class': 1, 'linked library': 2}
    return (0 if e['address'] == '0x1dab4a310447185144467076b116dac7aec3b48f' else 1, order[e['role']], 0 if 'deployments' in e else 1, e['address'])
contracts.sort(key=sortkey)

from_sourcify = sum(1 for e in contracts if 'sourceRegistry' not in e)
clones = []
for a, c in sorted(inv['code'].items()):
    if c['eip1167']:
        clones.append({'address': a, 'implementation': c['eip1167']})

not_included = []
for a in missing:
    v = reg[a]
    if a in official:
        not_included.append({'item': f'SiloHookV1 {a} ({official[a]})', 'address': a, 'reason': 'Neither Sourcify (HTTP 404) nor Blockscout holds a verified source for this address at the time of the build (checked 2026-12-09). The draft rebuilt its runtime from the official artifact and the source at the deployment commit, but the catalog pipeline only accepts registry-verified sources. No market of the pinned block uses it as a hook receiver.'})
    else:
        mk = [f"market {m['id']} silo {s['silo']}" for m in inv['markets'] for s in m['sides'] if a in (s['solvencyOracle'], s['maxLtvOracle'])]
        not_included.append({'item': f'Oracle {a} (solvencyOracle and maxLtvOracle of {", ".join(mk)})', 'address': a, 'reason': 'Neither Sourcify (HTTP 404) nor Blockscout holds a verified source or ABI for this address (checked 2026-12-09); it is not on the official deployment list. Its callables cannot be listed from verified source, so it stays open.'})

checks = lambda a: a  # noqa
from_ = '0x' + '0' * 40
extra = [{'kind': 'call', 'contract': '0x1dab4a310447185144467076b116dac7aec3b48f', 'method': 'getNextSiloId', 'expect': str(inv['nextSiloId']), 'note': 'SiloFactory: the next market id at the pinned block; ids 3001..3053 are the 53 markets.'}]
import subprocess
cs = json.loads(subprocess.check_output(['node', '-e', "const {getAddress}=require('/projects/sandbox/work/silo/ev/node_modules/ethers');console.log(JSON.stringify(" + json.dumps(configs) + ".map(getAddress)))"]))
for m, c in zip(inv['markets'], cs):
    extra.append({'kind': 'call', 'contract': '0x1dab4a310447185144467076b116dac7aec3b48f', 'method': 'idToSiloConfig', 'args': [str(m['id'])], 'expect': c, 'note': f"SiloConfig of market {m['id']}."})

config = {
    'id': 'silo', 'name': 'Silo V3', 'version': 'V3 · Ethereum',
    'deploymentSource': f'https://github.com/{REPO}/tree/{COMMIT}/silo-core/deployments/mainnet and https://github.com/{REPO}/tree/{COMMIT}/silo-oracles/deployments/mainnet (the official Ethereum deployment files), plus every market SiloFactory {"0x1dab4a310447185144467076b116dac7aec3b48f"} lists at the pinned block',
    'evidenceMode': 'full', 'pinnedExtension': 'pinned-state-silo-2026-12-09.json',
    'librariesLinkedByAny': True,
    'reportSummary': 'reports/silo-certora-2026-02.summary.json',
    'reportBindingPath': '(?!)',
    'catalogReportContracts': [],
    'deploymentRegistry': {'kind': 'json-pointer', 'repo': REPO, 'commit': COMMIT, 'files': {f: None for f in sorted(set(official.values()))}},
    'limitations': [
        'EIP-1167 clone entries (silos, share tokens, hook receivers, interest rate models and oracles of the 53 markets) use the pinned clone runtime and storage address. Callable definitions and source come from the verified implementation the clone code names.',
        'The 53 SiloConfig contracts are one instance class: each runtime equals the sample outside the immutable ranges.',
        {'computed': 'library-source-check'}, {'computed': 'not-included'},
    ],
    'notIncluded': not_included,
    'extraReads': extra,
    'instanceEnumerations': [{
        'id': 'silo-configs',
        'note': 'SiloFactory 0x1dab4a310447185144467076b116dac7aec3b48f idToSiloConfig(3001..3053) at the pinned block (getNextSiloId() = 3054); each read is a two-provider extraRead of this build.',
        'list': {'static': cs, 'source': 'SiloFactory.idToSiloConfig(id) for id 3001..3053 at block 26,392,435 (extraReads of pinned-state-silo-2026-12-09.json)'},
        'compare': 'outside-immutables',
    }],
    'eip1167Clones': clones,
    'contracts': contracts,
}
json.dump(config, open(sys.argv[1], 'w'), indent=1)
print('contracts', len(contracts), 'sourcify', from_sourcify, 'clones', len(clones), 'missing', missing)
