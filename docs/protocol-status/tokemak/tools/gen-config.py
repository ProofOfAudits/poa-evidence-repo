#!/usr/bin/env python3
"""Writes scripts/catalog-sources/tokemak.json (instance-class build) from the read-only inventory files.

Inputs (this folder): inventory.json, sourcify.json, deps.json, dvdeps.json, blockscout.txt, docs-eth.json,
groups.json (optional; written by group-classes.mjs after prepare: masked-runtime grouping of rewarders).
Usage: python3 gen-config.py <out.json>
"""
import json, re, sys

inv = json.load(open('inventory.json'))
src = json.load(open('sourcify.json'))
deps = json.load(open('deps.json'))
dvd = json.load(open('dvdeps.json'))
grp = json.load(open('grouping.json'))
groups = {
    'autopoolProxyClasses': [{'sample': c['sample']} for c in grp['autopools']['classes']],
    'autopoolRewarderClasses': [{'sample': c['sample']} for c in grp['autopoolRewarders']['classes']],
    'destinationRewarderClasses': [{'sample': c['sample']} for c in grp['destinationRewarders']['classes']],
}
bs = {}
for line in open('blockscout.txt'):
    p = line.split()
    bs[p[0]] = {'full': p[2] == 'True', 'partial': p[3] == 'True', 'name': p[4] if len(p) > 4 else None}

DOCS = 'https://docs.auto.finance/developer-docs/contracts-overview/contract-addresses.md'
DOCS_NOTE = 'Auto Finance (formerly Tokemak) docs "Contract Addresses" page, Eth Mainnet tab (' + DOCS + ', read 2026-12-09, sha256 29963225\u202653dec6)'
by = {x['address']: x for x in inv['list']}
verified = lambda a: (src.get(a) or {}).get('match') in ('match', 'exact_match')
bsfull = lambda a: (src.get(a) or {}).get('match') is None and bs.get(a, {}).get('full')

contracts = []
keys = {}
used = set()


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def name_of(a):
    t = (src.get(a) or {}).get('target')
    if t and t != 'None':
        return t.split(':')[-1]
    return bs.get(a, {}).get('name') or 'contract'


def add(a, role, note, extra=None, key=None):
    a = a.lower()
    if a in keys:
        return keys[a]
    k = key or f"tokemak-{slug(name_of(a))}-{a[2:8]}"
    assert k not in used, k
    used.add(k)
    e = {'key': k, 'address': a, 'role': role, 'storage': 'self'}
    t = (src.get(a) or {}).get('target')
    if verified(a) and t and t != 'None':
        e['compilationTarget'] = t
    if bsfull(a):
        e['sourceRegistry'] = 'blockscout'
    e['deploymentNote'] = note
    if extra:
        e.update(extra)
    contracts.append(e)
    keys[a] = k
    return k


def docs_note(a):
    d = by[a]['docs']
    return f'Listed as "{d["label"]}" in the "{d["section"]}" section of the {DOCS_NOTE}.'


not_included = []
def leave(item, reason):
    not_included.append({'item': item, 'reason': reason})

PARTIAL = 'Sourcify has no verified source for it (404) and Blockscout holds only a partial verification; the build accepts Sourcify or a full Blockscout verification, and source submissions are not allowed in this build.'
NONE = 'Sourcify has no verified source for it (404) and Blockscout has none either; source submissions are not allowed in this build.'
def why(a):
    return PARTIAL if bs.get(a, {}).get('partial') else NONE

# 1. First entry: SystemRegistry (the protocol root).
core = [x for x in inv['list'] if x.get('docs') and x['kind'] == 'direct']
order = sorted(core, key=lambda x: (x['address'] != '0x2218f90a98b0c070676f249ef44834686daa4285',))
rewarder_addrs = {r['value'] for r in deps['found'] if r['sig'] == 'rewarder()' and r['from'] == 'autopool' and r['value']}
for x in order:
    a = x['address']
    if a in rewarder_addrs:
        continue  # autopool rewarders: enumeration classes below
    if not verified(a):
        leave(f'{x["docs"]["label"]} {a} (docs {x["docs"]["section"]})', why(a))
        continue
    add(a, 'direct contract', docs_note(a))

# 2. Current SystemRegistry modules that differ from the docs entries, and the TOKE token.
sr = {r['sig']: r['value'] for r in deps['found'] if r['from'] == 'SystemRegistry'}
for sig, label in [('systemSecurity()', 'SystemSecurityL1'), ('swapRouter()', 'SwapRouterV2'), ('toke()', 'TOKE')]:
    a = sr[sig]
    add(a, 'direct contract', f'SystemRegistry 0x2218F90A98b0C070676f249EF44834686dAa4285 {sig} returns this address at block 26,392,435 (two providers). Not on the docs list; the docs list an earlier {label if sig != "toke()" else "module"} address{"" if sig != "toke()" else " (TOKE is not listed)"}.')

# 3. Clone templates and proxy implementations (targets of EIP-1167 clones / EIP-1967 proxies).
clone_targets = {}
for x in inv['list']:
    if x['kind'] == 'eip1167':
        clone_targets.setdefault(x['target'], []).append(x['address'])
for a, k in dvd['kind'].items():
    if k['kind'] == 'eip1167':
        clone_targets.setdefault(k['target'], []).append(a)
for e in deps['extra']:
    if e['kind'] == 'eip1167':
        clone_targets.setdefault(e['target'], []).append(e['address'])
for t, members in sorted(clone_targets.items()):
    members = sorted(set(members))
    if t in keys:
        continue
    if not verified(t) and not bsfull(t):
        leave(f'{name_of(t)} implementation {t} and its {len(members)} EIP-1167 clones ({", ".join(members)})', why(t))
        continue
    add(t, 'direct contract', f'EIP-1167 clone template: the runtime of {len(members)} clone(s) found on the docs list, the destination and autopool registries or a destination\'s getStats() / an autopool\'s autoPoolStrategy() embeds this address (two providers). Not listed by address on the docs page.',
        {'routingNote': 'Clone template: every EIP-1167 clone of it DELEGATECALLs this code in the clone\'s own storage. The clones are recorded as instances of this class (pinned-state-tokemak-2026-12-09-clones.json), not as separate entries.'})

# 4. Autopool EIP-1967 proxies: implementations, then proxy classes over the AutopoolRegistry enumeration.
proxies = [x for x in inv['list'] if x['kind'] == 'eip1967']
impls = sorted({x['target'] for x in proxies})
for t in impls:
    users = [x['address'] for x in proxies if x['target'] == t]
    add(t, 'vault implementation template', f'AutopoolETH implementation: the EIP-1967 implementation slot of the autopool proxies {", ".join(users)} names it at block 26,392,435 (two providers). Not listed by address on the docs page.',
        {'storage': 'Per-autopool proxy storage; the sample proxy is not a selected autopool', 'routingNote': 'Autopool implementation: the TransparentUpgradeableProxy autopools DELEGATECALL to it.'})
pclasses = groups.get('autopoolProxyClasses') or [{'sample': '0xa7569a44f348d3d70d8ad5889e50f78e33d80d35'}, {'sample': '0x79eb84b5e30ef2481c8f00fd0aa7aad6ac0aa54d'}]
for c in pclasses:
    a = c['sample']
    add(a, 'proxy class', (docs_note(a) if by[a].get('docs') else 'Listed by AutopoolRegistry.listVaults() at block 26,392,435.') + ' Sample of an autopool proxy class (OpenZeppelin TransparentUpgradeableProxy).',
        {'storage': 'Per-autopool storage; the sample is one autopool', 'proxyOf': keys[by[a]['target']], 'proxyKind': 'eip1967', 'implementations': [keys[t] for t in impls], 'instances': {'enumeration': 'autopools'},
         'sampleNote': 'Every AutopoolRegistry.listVaults() member whose runtime equals this sample outside its immutable ranges (the proxy admin) is an instance; its EIP-1967 slot must name one of the AutopoolETH implementations.'})

# 5. Strategy templates and rewarders of the autopools (enumerations with maps on the AutopoolRegistry list).
for c in groups.get('autopoolRewarderClasses', []):
    add(c['sample'], 'instance class', (docs_note(c['sample']) if by.get(c['sample'], {}).get('docs') else 'rewarder() of an AutopoolRegistry autopool at block 26,392,435 (two providers).') + ' Sample of an autopool rewarder class.',
        {'storage': 'Per-autopool rewarder storage; the sample is one autopool\'s rewarder', 'instances': {'enumeration': 'autopool-rewarders'},
         'sampleNote': 'Every rewarder() of an AutopoolRegistry.listVaults() member whose runtime equals this sample outside its immutable ranges is an instance.'})
for c in groups.get('destinationRewarderClasses', []):
    add(c['sample'], 'instance class', 'rewarder() of a DestinationVaultRegistry.listVaults() destination at block 26,392,435 (two providers). Sample of a destination rewarder class.',
        {'storage': 'Per-destination rewarder storage; the sample is one destination\'s rewarder', 'instances': {'enumeration': 'destination-rewarders'},
         'sampleNote': 'Every rewarder() of a DestinationVaultRegistry.listVaults() member whose runtime equals this sample outside its immutable ranges is an instance.'})
# Other dependencies read at the pinned block: autopool factories and the destinations' own-code stats contracts.
for e in deps['extra']:
    a = e['address']
    if a in keys or e['kind'] != 'direct' or a in rewarder_addrs:
        continue
    via = '; '.join(e['via'][:3]) + (f' and {len(e["via"]) - 3} more' if len(e['via']) > 3 else '')
    if a in ('0x8b4334d4812c530574bd4f2763fcd22de94a969b', '0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2'):
        continue
    if not verified(a) and not bsfull(a):
        leave(f'{name_of(a)} {a} (read at the pinned block: {via})', why(a))
        continue
    add(a, 'direct contract', f'Read at block 26,392,435 on two providers: {via}. Not listed by address on the docs page.')
from collections import Counter as _C
stats = _C(r['getStats'] for r in dvd['rows'])
for a, n in sorted(stats.items()):
    if dvd['kind'][a]['kind'] != 'direct' or a in keys:
        continue
    users = [r['address'] for r in dvd['rows'] if r['getStats'] == a]
    if not verified(a) and not bsfull(a):
        leave(f'{name_of(a)} stats contract {a}, getStats() of {n} destination(s) ({", ".join(users[:5])}{" ..." if n > 5 else ""})', why(a))
        continue
    add(a, 'direct contract', f'getStats() of {n} DestinationVaultRegistry destination(s) ({", ".join(users[:5])}{" ..." if n > 5 else ""}) at block 26,392,435 (two providers). Not listed by address on the docs page.')

# 6. Linked libraries of every included contract (closure), Sourcify or full Blockscout only.
changed = True
while changed:
    changed = False
    for e in list(contracts):
        for p, m in ((src.get(e['address']) or {}).get('libraries') or {}).items():
            for n, la in m.items():
                la = la.lower()
                if la in keys or any(x['item'].endswith(la) or la in x['item'] for x in not_included):
                    continue
                if verified(la) or bsfull(la):
                    add(la, 'linked library', f'Linked library {p}:{n}: the compiler settings of {e["key"]} (verified source) link this address. Not listed by address on the docs page.')
                    changed = True
                else:
                    leave(f'Linked library {n} {la} ({p}, linked by {e["key"]})', why(la) + ' Its source can only be rebuilt from a caller\'s compiler input, which is not a verified source of this address. The callers\' own functions are included.')

json.dump({'contracts': contracts, 'notIncluded': not_included, 'keys': keys}, open(sys.argv[1], 'w'), indent=1)
print(len(contracts), 'contracts;', len(not_included), 'left out')
from collections import Counter
print(Counter(e['role'] for e in contracts))
