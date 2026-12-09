"""Groups every Silo callable by its defining file: (sourcePath, sha256 of the deployed file) -> template contracts, clones, callables."""
import json, hashlib, glob, collections
D = '/projects/sandbox/work/silo/ev/data/catalog/'
idx = json.load(open(D + 'index.json'))
row = [p for p in idx['protocols'] if p['id'] == 'silo'][0]
cat = json.load(open(D + row['dataUrl'].split('/')[-1]))
bundles = {}
for c in cat['contracts']:
    if c['routing'].get('kind') == 'eip1167-proxy':
        continue
    bundles[c['id']] = json.load(open(D + 'sources/' + c['sourceUri'].split('/')[-1]))['sources']
clones_of = collections.defaultdict(list)
for c in cat['contracts']:
    if c['routing'].get('kind') == 'eip1167-proxy':
        clones_of[c['routing']['implementation']['contractId']].append(c['id'])
groups = {}
nonode = []
for f in cat['functions']:
    if not f['nodeId']:
        nonode.append(f['id']); continue
    n = cat['nodes'][f['nodeId']]
    tpl = n['contractId']
    content = bundles[tpl][n['sourcePath']]['content']
    h = hashlib.sha256(content.encode()).hexdigest()
    g = groups.setdefault((n['sourcePath'], h), {'sourcePath': n['sourcePath'], 'sha256': h, 'templates': set(), 'contractIds': set(), 'contracts': set(), 'functions': 0})
    g['templates'].add(tpl); g['contractIds'].add(f['contractId']); g['contracts'].add(n['contract']); g['functions'] += 1
out = []
for g in groups.values():
    out.append({**g, 'templates': sorted(g['templates']), 'contractIds': sorted(g['contractIds']), 'contracts': sorted(g['contracts'])})
out.sort(key=lambda g: (g['sourcePath'], g['sha256']))
json.dump({'groups': out, 'nonode': nonode}, open('/projects/sandbox/work/silo/tmp/defining-files.json', 'w'), indent=1)
print('callables', len(cat['functions']), 'no node', len(nonode), 'groups', len(out), 'paths', len({g['sourcePath'] for g in out}))
for g in out:
    print(f"{g['functions']:6d} {len(g['templates']):3d} {g['sha256'][:10]} {g['sourcePath']}  {','.join(g['contracts'])}")
