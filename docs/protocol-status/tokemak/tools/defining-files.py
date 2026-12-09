#!/usr/bin/env python3
"""Defining file of every Tokemak callable: (sourcePath, deployed sha256) -> contractIds, contract names, callable count.
Usage: python3 defining-files.py <catalogDir> <out.json>"""
import json, hashlib, sys, os, collections

d, out = sys.argv[1], sys.argv[2]
idx = json.load(open(os.path.join(d, 'index.json')))
row = [p for p in idx['protocols'] if p['id'] == 'tokemak'][0]
cat = json.load(open(os.path.join(d, os.path.basename(row['dataUrl']))))
contracts = {c['id']: c for c in cat['contracts']}
srccache = {}
def sources(cid):
    if cid not in srccache:
        s = json.load(open(os.path.join(d, 'sources', os.path.basename(contracts[cid]['sourceUri']))))
        srccache[cid] = s['sources']
    return srccache[cid]
groups = collections.OrderedDict()
nonode = []
for f in cat['functions']:
    if not f['nodeId']:
        nonode.append(f['id']); continue
    n = cat['nodes'][f['nodeId']]
    src = sources(f['contractId'])
    entry = src[n['sourcePath']]
    content = entry['content'] if isinstance(entry, dict) else entry
    sha = hashlib.sha256(content.encode()).hexdigest()
    g = groups.setdefault((n['sourcePath'], sha), {'sourcePath': n['sourcePath'], 'deployedSha256': sha, 'contractIds': set(), 'contracts': set(), 'callables': 0, 'compilers': set()})
    g['contractIds'].add(f['contractId']); g['contracts'].add(n['contract']); g['callables'] += 1; g['compilers'].add(contracts[f['contractId']]['compiler'])
res = [{**g, 'contractIds': sorted(g['contractIds']), 'contracts': sorted(g['contracts']), 'compilers': sorted(g['compilers'])} for g in groups.values()]
json.dump({'files': res, 'noNode': nonode}, open(out, 'w'), indent=1)
print(len(res), 'file versions;', len({r['sourcePath'] for r in res}), 'paths;', sum(r['callables'] for r in res), 'callables; no node', len(nonode))
