import json, collections
from groups import groups
comps = json.load(open('comparisons.json'))
rank = {'identical': 0, 'normalized': 1, 'imports-only': 2, 'differs': 3}
by = collections.defaultdict(dict)
for c in comps:
    k = (c['contractId'], c['sourcePath'], c['contract'])
    b = by[k].get(c['report'])
    if b is None or rank[c['state']] < rank[b['state']]: by[k][c['report']] = c
for (cid, sp, cn), fs in sorted(groups().items(), key=lambda x: str(x[0][1])):
    r = by.get((cid, sp, cn), {})
    s = ' '.join(f"{k}:{v['state'][:4]}" for k, v in r.items())
    print(f"{len(fs):3d} {cid[9:]:36s} {sp[-48:]:48s} {s}")
