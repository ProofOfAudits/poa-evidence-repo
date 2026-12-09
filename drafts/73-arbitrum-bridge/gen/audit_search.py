"""Writes full-version-arbitrum-bridge-audit-search.v1.json for every callable defining file no held report credits."""
import json, os, sys, collections
sys.path.insert(0, os.path.dirname(__file__))
from groups import groups, W  # noqa: E402
EV = W + '/ev/data'
WEB = W + '/web/products/proofofaudits/frontend/public/evidence'
PID = 'arbitrum-bridge'
sup = json.load(open(f'{EV}/supplements/full-version-{PID}.v1.json'))
bound = {(cid, b['sourcePath']) for b in sup['bindings'] for cid in b['contractIds']}
ozv = json.load(open(f'{W}/gen/ozver.json'))
ver = {}
for r in ozv:
    for cid, _ in r['cids']:
        ver[(cid, r['path'], r['repo'])] = r['tags']

ARB = [dict(firm=r['firm'], title=r['title'], url=r['url'], sha256=r['sha256']) for r in sup['reports']]
OZA = [dict(firm='Level K', title='Open Zeppelin v2.0 Security Audit', url='https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/22300bec6ae0c8d514f7728afb3fd3a0e381e668/audits/2018-10.pdf', sha256='77fd9b78c458eba19bde1f4bfa5a2a0437d65596b3365740860ab0071c2a4c03'),
       dict(firm='OpenZeppelin', title='Contracts 4.9 Release Audit', url='https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits/2023-05-v4.9.pdf', sha256='4f8b69776d177055e290ead605131cebd6178830191bc258c5c5102daa4e56f5'),
       dict(firm='OpenZeppelin', title='Contracts 5.0 Release Audit', url='https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits/2023-10-v5.0.pdf', sha256='681c82a5473517130c616b5868e42217c05c79f976327153c25d2f72cd4e639e')]
LISTS = ('Searched: the Arbitrum security audit reports page (docs.arbitrum.io/audit-reports, 51 reports, all downloaded and their scope sections read), '
         'the OpenZeppelin audits list (openzeppelin-contracts audits/README.md) and the Arbitrum repositories (nitro-contracts, token-bridge-contracts, '
         'l1-l3-teleport-contracts, upgrade-executor; none has an audits folder with other reports). The Arbitrum reports scope Offchain Labs code '
         '(arb-bridge-eth and arb-bridge-peripherals files, contracts/src of nitro, the nitro-contracts, token-bridge-contracts, l1-l3-teleport-contracts, '
         'fund-distribution-contracts and upgrade-executor repositories); none lists an OpenZeppelin dependency file. {n} reports checked.')


def line(tags):
    major = {t.split('.')[0] + '.' + t.split('.')[1] for t in tags}
    return ', '.join(sorted(major))


rows = collections.defaultdict(lambda: dict(cids=set(), notes=set()))
missing = []
for (cid, sp, cn), fs in groups().items():
    if (cid, sp) in bound: continue
    if '@openzeppelin' not in sp:
        missing.append((cid, sp)); continue
    p = sp.split('@openzeppelin/')[1]
    repo = 'ozu' if p.startswith('contracts-upgradeable/') else 'oz'
    rp = 'contracts/' + p.split('/', 1)[1]
    tags = ver[(cid, rp, repo)]
    pkg = 'OpenZeppelin Contracts Upgradeable' if repo == 'ozu' else 'OpenZeppelin Contracts'
    v = line(tags)
    if v.startswith('v4.9'):
        why = ('The 4.9 release audit lists only the files changed for 4.9 (pages 5 and 6: governance, access manager, StorageSlot, TransparentUpgradeableProxy, '
               'ERC721Wrapper, ShortStrings, Strings, EIP712 and the 4.8-to-4.9 changes of SafeERC20, ERC721URIStorage, Checkpoints, ECDSA and SignatureChecker); '
               f'{os.path.basename(rp)} is not among them, and the 5.x audits review the 5.x line.')
    elif 'TransparentUpgradeableProxy' in rp:
        why = ('The 4.9 release audit lists TransparentUpgradeableProxy.sol at 4.9 (commit 91df66c4), a later version line than the deployed file; a release audit '
               'covers a file only in its own version line and at the same code. No held report reviews this version.')
    else:
        why = ('The OpenZeppelin audits list has the 2017 and Level K v2.0 audits (1.x and 2.x), the October 2022 Checkpoints and ERC4626 audits, and release audits from 4.9 on; the 4.9 audit lists only the files changed '
               f'for 4.9, which do not include {os.path.basename(rp)}. No held report reviews this version.')
    summ = (f'{pkg} {os.path.basename(rp)} ({cn}): the deployed file equals the release file at {", ".join(tags)} ({v} line). ' + why)
    r = rows[sp]; r['cids'].add(cid); r['notes'].add(summ)
assert not missing, missing
searches = []
for sp, r in sorted(rows.items()):
    searches.append(dict(protocolId=PID, files=[os.path.basename(sp)], paths=[sp], matchPaths=True, contractIds=sorted(r['cids']), manual=True, searchedAt='2026-12-09',
                         summary=' '.join(sorted(r['notes'])) + ' ' + LISTS, reports=ARB + OZA))
doc = dict(schemaVersion='poa-audit-search-v1', generatedAt='2026-12-09T00:00:00Z', searches=searches)
for root in (EV, WEB):
    open(f'{root}/supplements/full-version-{PID}-audit-search.v1.json', 'w').write(json.dumps(doc, indent=1, ensure_ascii=False) + '\n')
print(len(searches), 'search entries')
for s in searches: print(s['paths'][0], s['contractIds'])
