import subprocess, json, re
from groups import groups, W
from compare import dep, hashobj, git
rows = {}
for (cid, sp, cn), fs in groups().items():
    if '@openzeppelin' not in sp: continue
    p = sp.split('@openzeppelin/')[1]
    repo = 'ozu' if p.startswith('contracts-upgradeable/') else 'oz'
    rp = 'contracts/' + p.split('/', 1)[1]
    b = hashobj(dep(cid, sp))
    k = (repo, rp, b)
    if k not in rows:
        tags = [t for t in git(repo, 'tag').split() if re.match(r'^v\d+\.\d+\.\d+$', t)]
        m = [t for t in tags if (git(repo, 'rev-parse', f'{t}:{rp}') or '').strip() == b]
        rows[k] = dict(tags=m, cids=[])
    rows[k]['cids'].append((cid, len(fs)))
for (repo, rp, b), v in sorted(rows.items()):
    print(repo, rp, b[:8], v['tags'], [c for c, _ in v['cids']])
json.dump([dict(repo=r, path=p, blob=b, **v) for (r, p, b), v in rows.items()], open('ozver.json', 'w'), indent=1)
