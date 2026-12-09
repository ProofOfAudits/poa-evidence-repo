"""Independent check of every binding in full-version-<id>.v1.json (balancerv3, tokemak).

For each binding: deployed file (catalog source bundle of every listed contract) vs file at the reviewed
commit in the public repo (git show). Classifies with the site rule (comments/whitespace/pragma/licence,
imports), checks ancestry for "earlier version", and compares with the published per-function status.
Output: out/bindings-<id>.json and a summary on stdout.
"""
import json, os, sys, subprocess, hashlib, collections, re
W = '/projects/sandbox/work/review-bt'
sys.path.insert(0, W + '/repo/docs/protocol-status/balancerv3/tools')
from norm import compare, statements, changed_lines
sha = lambda s: hashlib.sha256(s.encode()).hexdigest()
REPOS = {'balancer/balancer-v3-monorepo': 'balancer-v3-monorepo', 'balancer/reclamm': 'reclamm',
         'OpenZeppelin/openzeppelin-contracts': 'openzeppelin-contracts', 'balancer/balancer-v2-monorepo': 'balancer-v2-monorepo',
         'Tokemak/v2-core-pub': 'v2-core-pub'}

def git(repo, *a):
    r = subprocess.run(['git', '-C', f'{W}/repos/{repo}', *a], capture_output=True, text=True)
    return r.stdout, r.returncode

SRC = {}
def bundle(cat, cid):
    c = cat[cid]
    u = c.get('sourceUri')
    if not u: return None
    if u not in SRC: SRC[u] = json.load(open(W + '/repo/data/catalog/sources/' + u.split('/')[-1]))
    return SRC[u]['sources']

def site_status(cid):
    fn = f'{W}/site/status/{cid}.json'
    return json.load(open(fn)) if os.path.exists(fn) else None

def site_label(f):
    if f['status'] == 'no-audit': return 'No report found yet'
    if f['status'] != 'in-scope': return f['status']
    if f.get('sameCode'): return 'Audited, same code'
    if f.get('weak') == 'earlier-version': return 'Audited earlier version, code changed'
    return 'Audit found, code not confirmed'

def deployed_intro(repo, path, deployed, upto=None):
    """Commits (oldest first) in repo history of `path` whose blob normalizes equal to deployed."""
    key = (repo, path, sha(deployed))
    if key in INTRO: return INTRO[key]
    out, _ = git(repo, 'log', '--all', '--format=%H', '--', path)
    cs = out.split()
    if not cs: INTRO[key] = []; return []
    r = subprocess.run(['git', '-C', f'{W}/repos/{repo}', 'rev-parse'] + [f'{c}:{path}' for c in cs], capture_output=True, text=True)
    blobs = r.stdout.split()
    if len(blobs) != len(cs):  # some commits delete the file
        blobs = [git(repo, 'rev-parse', f'{c}:{path}')[0].strip() for c in cs]
    ok = {}
    hits = []
    for c, bl in zip(cs, blobs):
        if not re.fullmatch(r'[0-9a-f]{40}', bl): continue
        if bl not in ok: ok[bl] = compare(deployed, git(repo, 'cat-file', 'blob', bl)[0]) != 'differs'
        if ok[bl]: hits.append(c)
    INTRO[key] = hits
    return hits
INTRO = {}

def main(pid):
    sup = json.load(open(f'{W}/repo/data/supplements/full-version-{pid}.v1.json'))
    catf = [f for f in os.listdir(W + '/repo/data/catalog') if f.startswith(pid + '-') and not f.startswith('pinned')]
    cat = {}
    for f in catf:
        for c in json.load(open(W + '/repo/data/catalog/' + f))['contracts']: cat[c['id']] = c
    rul = collections.defaultdict(list)
    for r in sup['creditRulings']:
        for cid in r['contractIds']: rul[(r['sourcePath'], cid)].append(r)
    rep = {r['id']: r for r in sup['reports']}
    res = []
    for i, b in enumerate(sup['bindings']):
        sp = b['sourcePath']; cm = b.get('codeMatch')
        row = {'i': i, 'sourcePath': sp, 'report': b['reportId'], 'basis': b['basis'], 'recorded': cm and cm['state'],
               'recordedStatements': cm and cm.get('statements', {}).get('state'), 'contracts': len(b['contractIds']), 'problems': []}
        # deployed content for every contract
        hs = collections.Counter(); content = None
        for cid in b['contractIds']:
            if cid not in cat: row['problems'].append(f'contract {cid} not in catalog'); continue
            s = bundle(cat, cid)
            if s is None or sp not in s: row['problems'].append(f'{cid}: {sp} not in source bundle'); continue
            hs[sha(s[sp]['content'])] += 1; content = content or s[sp]['content']
        if len(hs) > 1: row['problems'].append(f'deployed content differs across contracts: {dict(hs)}')
        dh = next(iter(hs)) if hs else None
        row['deployedSha256'] = dh
        if cm:
            if dh != cm['deployedSha256']: row['problems'].append(f"deployedSha256 recorded {cm['deployedSha256'][:12]} != actual {str(dh)[:12]}")
            repo = REPOS[cm['repo']]
            if cm['reviewedCommit'] != rep[b['reportId']]['reviewedCommit'] and rep[b['reportId']]['reviewedCommit']:
                row['note_commit'] = f"binding commit {cm['reviewedCommit'][:8]} vs report {rep[b['reportId']]['reviewedCommit'][:8]}"
            rev, rc = git(repo, 'show', f"{cm['reviewedCommit']}:{cm['repoPath']}")
            if rc: row['problems'].append(f"cannot fetch {cm['repoPath']} at {cm['reviewedCommit'][:8]}"); row['mine'] = 'ERR'
            else:
                if sha(rev) != cm['reviewedSha256']: row['problems'].append('reviewedSha256 mismatch')
                st = compare(content, rev); row['compare'] = st
                row['changedStatements'] = 0 if st != 'differs' else statements(content, rev)
                if st != 'differs': row['mine'] = 'Audited, same code'
                else:
                    intro = deployed_intro(repo, cm['repoPath'], content)
                    anc = next(([c] for c in intro if git(repo, 'merge-base', '--is-ancestor', cm['reviewedCommit'], c)[1] == 0), [])
                    row['introCommits'] = len(intro); row['introDescendants'] = len(anc)
                    if anc: row['mine'] = 'Audited earlier version, code changed'
                    elif intro:
                        older = [c for c in intro if git(repo, 'merge-base', '--is-ancestor', c, cm['reviewedCommit'])[1] == 0]
                        row['mine'] = 'Audit found, code not confirmed'; row['deployedOlderThanReviewed'] = bool(older)
                    else: row['mine'] = 'Audit found, code not confirmed'; row['deployedNotInRepo'] = True
        else:
            row['mine'] = 'Audit found, code not confirmed'
        # recorded ruling -> expected supplement status
        rs = set()
        for cid in b['contractIds']:
            for r in rul.get((sp, cid), []): rs.add((r['ruling'], r['reason']))
        row['rulings'] = sorted(rs)
        # published per-function status for functions whose defining file is sp
        labels = collections.Counter()
        for cid in b['contractIds']:
            s = site_status(cid)
            if not s: continue
            for fid, f in s['functions'].items():
                src = [s['sources'][k] for k in f.get('sources', [])]
                if any(x.get('matchedPath') == sp or x.get('sourcePath') == sp for x in src):
                    labels[site_label(f)] += 1
        row['site'] = dict(labels)
        if row.get('mine') and labels and set(labels) != {row['mine']}: row['problems'].append(f"site {dict(labels)} vs expected {row['mine']}")
        res.append(row)
        print(i, sp, row.get('mine'), row['site'], row['problems'][:2], flush=True)
    json.dump(res, open(f'{W}/out/bindings-{pid}.json', 'w'), indent=1)
    print(collections.Counter(r.get('mine') for r in res))
    print('problems', sum(1 for r in res if r['problems']))

if __name__ == '__main__':
    os.makedirs(W + '/out', exist_ok=True)
    main(sys.argv[1])
