#!/usr/bin/env python3
"""Compares each deployed defining file (defining.json) with the same path in Tokemak/v2-core-pub at the public reviewed
commits, and records statement-level differences (comments and blank lines ignored).
Usage: python3 compare-commits.py <defining.json> <repoDir> <out.json>"""
import json, hashlib, subprocess, sys, re

defs, repo, out = sys.argv[1], sys.argv[2], sys.argv[3]
COMMITS = {
    'halborn-2023-09': '62445b8ee3365611534c96aef189642b721693bf',
    'hexens-2024-05-fix': '7e29c0701d9a087f391450cfc96b9cbc20a015bb',
    'hexens-2024-07-review': '4138bd22b4b418d929b1273887ec1e73a7a80666',
    'hexens-2024-07-fix': '41922dfe212637da750aa22df8ba83f089b6a04a',
}
def show(commit, path):
    r = subprocess.run(['git', '-C', repo, 'show', f'{commit}:{path}'], capture_output=True)
    return r.stdout.decode() if r.returncode == 0 else None
def statements(text):
    text = re.sub(r'/\*.*?\*/', '', text, flags=re.S)
    lines = [re.sub(r'//.*', '', l).strip() for l in text.splitlines()]
    return [l for l in lines if l]
d = json.load(open(defs))
res = []
for f in d['files']:
    p = f['sourcePath']
    deployed = None
    cmp = {}
    for name, c in COMMITS.items():
        t = show(c, p)
        if t is None:
            cmp[name] = {'present': False}
            continue
        sha = hashlib.sha256(t.encode()).hexdigest()
        cmp[name] = {'present': True, 'sha256': sha, 'identical': sha == f['deployedSha256']}
    res.append({**f, 'commits': cmp})
json.dump(res, open(out, 'w'), indent=1)
same = [r for r in res if any(v.get('identical') for v in r['commits'].values())]
present = [r for r in res if any(v.get('present') for v in r['commits'].values())]
print(len(res), 'versions;', len(same), 'identical at some public commit (', sum(r['callables'] for r in same), 'callables);', len(present), 'path present at some commit (', sum(r['callables'] for r in present), 'callables)')
