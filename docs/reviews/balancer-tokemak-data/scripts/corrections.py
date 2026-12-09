"""Builds the per-function correction list for tokemak (and balancerv3) from the checker output and the review rulings."""
import json, csv, collections
W = '/projects/sandbox/work/review-bt'
SAME, EARLIER, NC, NR = 'Audited, same code', 'Audited earlier version, code changed', 'Audit found, code not confirmed', 'No report found yet'
# Tokemak rulings of this review, by binding index in full-version-tokemak.v1.json
UNDER = {0, 2, 3, 17, 20, 67, 84, 86, 88, 94, 107}           # whitespace/pragma only vs 7e29c070, file unchanged since 4138bd22
NEW_AFTER_REVIEW = {64, 90, 91}                               # PointsHook, SystemSecurityL1: absent at 4138bd22 and not named by any report
UNREVIEWED_DELTA = {8, 12, 49, 51, 92,                        # c5c1cf19 (Hexens Sep 2024: introduced 30 Jul 2024, outside reviewed scope)
                    4, 68, 95, 32, 77, 82, 63}               # SystemRegistryBase extensions, L2 security refactor, error moves
REASON = {
    'under': 'Deployed file equals the file at 7e29c070 except line wrapping and pragma (site rule: same code); the generator compares line by line, so wrapped signatures count as changed statements. File unchanged between the Hexens July review commit 4138bd22 and 7e29c070.',
    'new': 'File does not exist at either public Hexens review commit (May review 4a5746b9 is private; July follow-up 4138bd22 does not contain it); it was merged between 4138bd22 and the fix commit 7e29c070 with feature commits, and no report names it.',
    'delta': 'File changed between the Hexens July review commit 4138bd22 and the fix commit 7e29c070 by commits that are not audit fixes (c5c1cf19, which Hexens Sep 2024 p.11 says introduced a critical bug on 30 Jul 2024 outside the reviewed code; or L2/registry feature commits). Deployed code equals 7e29c070 and descends from 4138bd22.',
    'lineage': 'Deployed file differs from 7e29c070 and its version does not exist anywhere in the public Tokemak/v2-core-pub history (last public commit 2024-10-16), so descent from the reviewed commit cannot be shown.',
}
def rows(pid):
    sup = json.load(open(f'{W}/repo/data/supplements/full-version-{pid}.v1.json'))
    R = {r['i']: r for r in json.load(open(f'{W}/out/bindings-{pid}.json'))}
    comp = json.load(open(f'{W}/site/compact-{pid}.json'))['protocol']
    bidx = {}
    for i, b in enumerate(sup['bindings']):
        for cid in b['contractIds']: bidx[(b['sourcePath'], cid)] = i
    out = []
    for c in comp['contracts']:
        st = json.load(open(f"{W}/site/status/{c['id']}.json"))
        for fid, f in st['functions'].items():
            if f['status'] != 'in-scope': continue
            mp = st['sources'][f['sources'][0]].get('matchedPath')
            i = bidx[(mp, c['id'])]
            cur = SAME if f.get('sameCode') else EARLIER if f.get('weak') == 'earlier-version' else NC
            new, why = cur, None
            if pid == 'tokemak':
                r = R[i]
                if i in NEW_AFTER_REVIEW: new, why = NR, 'new'
                elif i in UNREVIEWED_DELTA: new, why = EARLIER, 'delta'
                elif i in UNDER: new, why = SAME, 'under'
                elif r.get('deployedNotInRepo'): new, why = NC, 'lineage'
            if new != cur:
                sig = next((x for x in st.get('functionsMeta', {}) if False), None)
                out.append({'protocol': pid, 'contractId': c['id'], 'contract': c['name'], 'address': c['address'], 'function': fid.split(':', 1)[1],
                            'definingFile': mp, 'binding': i, 'current': cur, 'correct': new, 'reason': why})
    return out
allrows = rows('tokemak') + rows('balancerv3')
# function signatures from the catalog
sigs = {}
for f in ['tokemak-9e8f346edf39677f', 'balancerv3-9525e82b12b7fc67']:
    for fn in json.load(open(f'{W}/repo/data/catalog/{f}.json'))['functions']: sigs[fn['id']] = fn['signature']
for r in allrows: r['signature'] = sigs.get(f"{r['contractId']}:{r['function']}", r['function'])
with open(f'{W}/out/status-corrections.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=['protocol', 'contractId', 'contract', 'address', 'function', 'signature', 'definingFile', 'binding', 'current', 'correct', 'reason'])
    w.writeheader(); w.writerows(allrows)
c = collections.Counter((r['protocol'], r['reason'], r['current'], r['correct']) for r in allrows)
for k, v in sorted(c.items()): print(v, k)
byfile = collections.defaultdict(lambda: collections.Counter())
for r in allrows: byfile[(r['reason'], r['binding'], r['definingFile'])][r['contractId']] += 1
json.dump({f'{k[0]}|{k[1]}|{k[2]}': dict(v) for k, v in byfile.items()}, open(f'{W}/out/status-corrections-by-file.json', 'w'), indent=1)
json.dump(REASON, open(f'{W}/out/status-corrections-reasons.json', 'w'), indent=1)
print(len(allrows), 'functions')
