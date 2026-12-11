"""Writes data/supplements/full-version-lengo.v1.json, its report candidate and (when a file has no credited report)
full-version-lengo-audit-search.v1.json.

Pattern: docs/protocol-status/silo/tools/gen-supplements.py and veersec docs/evidence/full-versions-2026-11-21/README.md
step 7. Every source file a Lengo callable reaches (catalog lengo-*.json nodes) gets exactly one outcome:

- src/LengoMarket.sol, src/ChainlinkOracle.sol, src/IPriceOracle.sol: Kann Audits, "Security Review for Lengo"
  (9 December 2026, PDF sha256 a1a229a8...), scope table on page 5. Each binding quotes the scope line that names the file
  and compares the deployed file (catalog source bundle) with wealthy-org/Lengo@b41ee4c:contracts/src/<file>, the audited
  commit the report states. The report's final commit 35b1b354 is the commit its fixes were merged at and is never
  credited: the deployed contracts are immutable and predate the fixes.
- lib/openzeppelin-contracts/...: the OpenZeppelin Contracts 5.x release audits, judged by the library credit path of
  veersec docs/evidence/part2-2026-11-28/build_library_audits.py (read_scopes, judge, release_match), the 5.x version
  line only (true-negatives README, "Library version line"). Same code at a phase that names the file: a same-code
  binding. Named, but the code differs and the phase commit is an ancestor of the deployed release: an earlier-version
  binding with a weak ruling. Otherwise (not named, named only in a diff that left the code unchanged, or named only at a
  later version): an audit-search entry ("No report found yet").

Every PDF is checked by sha256 and every quote is found on its cited page (pypdf text, whitespace collapsed).

Usage (PDFs as <sha256>.pdf in <pdf dir>; pypdf 7.1.1 on PYTHONPATH; FV_CLONE_DIR and PART2_SCRATCH as for the checkers):
  PYTHONPATH=<pypdf> FV_CLONE_DIR=<clones> PART2_SCRATCH=<scratch> \\
    python3 docs/protocols/81-lengo/tools/gen-supplements.py <pdf dir> --veersec <veersec clone>
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('pdf_dir')
ap.add_argument('--veersec', required=True, help='veersec clone (docs/evidence libraries)')
a = ap.parse_args()
EV = Path(a.veersec).resolve() / 'docs/evidence'
sys.path[:0] = [str(EV / 'part2-2026-11-28'), str(EV / 'full-versions-2026-11-21'), str(EV / 'true-negatives-2026-12-03')]
import pypdf  # noqa: E402
import logging  # noqa: E402
logging.getLogger('pypdf').setLevel(logging.ERROR)
import fvlib  # noqa: E402
import part2lib  # noqa: E402
import build_library_audits as L  # noqa: E402

E = Path(__file__).resolve().parents[4]
DATA = E / 'data'
PDF = Path(a.pdf_dir)
GEN = '2026-12-11T00:00:00Z'
PID = 'lengo'
sha = lambda b: hashlib.sha256(b if isinstance(b, bytes) else b.encode()).hexdigest()
collapse = lambda s: re.sub(r'\s+', ' ', s).strip()

_pages = {}
def pages(doc):
    if doc not in _pages:
        p = PDF / f'{doc}.pdf'
        assert sha(p.read_bytes()) == doc, f'{p}: sha256 differs'
        _pages[doc] = [collapse(x.extract_text() or '') for x in pypdf.PdfReader(str(p)).pages]
    return _pages[doc]

def cite(doc, page, quote, section):
    assert collapse(quote) in pages(doc)[page - 1], f'{doc[:8]} p.{page}: quote not found: {quote!r}'
    return {'documentSha256': doc, 'locator': f'page:{page};section:{section}', 'page': page, 'quote': quote, 'quoteSha256': sha(quote)}

def raw(repo, commit, path):
    with urllib.request.urlopen(f'https://raw.githubusercontent.com/{repo}/{commit}/{path}', timeout=60) as r:
        return r.read().decode()

# ---------------------------------------------------------------------------------------------- deployed files
index = json.loads((DATA / 'catalog/index.json').read_text())
cat = json.loads((DATA / 'catalog' / Path(next(p for p in index['protocols'] if p['id'] == PID)['dataUrl']).name).read_text())
bundles = {c['id']: json.loads((DATA / 'catalog/sources' / Path(c['sourceUri']).name).read_text())['sources'] for c in cat['contracts']}
reach, queue = set(), [f['nodeId'] for f in cat['functions'] if f.get('nodeId')]
while queue:
    n = queue.pop()
    if n in reach:
        continue
    reach.add(n)
    queue += [e['target'] for e in cat['nodes'][n].get('edges', []) if e.get('target') in cat['nodes']]
files = {}  # sourcePath -> {contractIds, contracts, functions}
for n in sorted(reach):
    node = cat['nodes'][n]
    g = files.setdefault(node['sourcePath'], {'contractIds': set(), 'contracts': set(), 'functions': 0})
    g['contractIds'].add(node['contractId']); g['contracts'].add(node['contract'])
for f in cat['functions']:
    files[cat['nodes'][f['nodeId']]['sourcePath']]['functions'] += 1
# IPriceOracle.sol: no callable is defined in it, but both the market and the oracle compile it (FEAT-002 item 9a).
files.setdefault('src/IPriceOracle.sol', {'contractIds': set(), 'contracts': set(), 'functions': 0})
files['src/IPriceOracle.sol']['contractIds'] |= {k for k, b in bundles.items() if 'src/IPriceOracle.sol' in b}
def deployed(path, ids):
    texts = {bundles[k][path]['content'] for k in ids}
    assert len(texts) == 1, f'{path}: the contracts compile different files'
    return texts.pop()

# ---------------------------------------------------------------------------------------------- Kann Audits
KANN = 'a1a229a83751fcb63a687ccbb37299443b1eef02e1c72d139a110fe000ddf424'
KANN_URL = 'https://kannaudits.com/reports/Lengo-security-review-2026-12-09.pdf'
REVIEWED = 'b41ee4ce0773c836acd70fc3899e1297aa174628'
REPO = 'wealthy-org/Lengo'
KANN_ID = 'fv-lengo-kann-2026-12'
NOTE = ('Kann Audits reviewed commit b41ee4c (Kann-Audits/Lengo-Audit, private; the same commit is public in wealthy-org/Lengo). '
        'The report states the deployed contracts are immutable and its fixes apply only to a future v2, so its 9 findings '
        '(2 medium, 5 low, 2 informational) are present in this deployed code.')
assert collapse('SECURITY REVIEW FOR LENGO') in pages(KANN)[0]
cite(KANN, 5, 'The deployed contracts are immutable, so the fixes take effect with Lengo\'s v2 deployment of the oracle and the markets.', 'Scope')
SCOPE_LINES = {'src/LengoMarket.sol': '01 LengoMarket.sol 225', 'src/ChainlinkOracle.sol': '02 ChainlinkOracle.sol 65', 'src/IPriceOracle.sol': '03 IPriceOracle.sol 5'}
gates = {'G0': 'blocked', 'G1': 'passed', 'G2': 'passed', 'G3': 'blocked', 'G4': 'blocked', 'G5': 'blocked', 'G6': 'blocked', 'G7': 'not_applicable'}
commit_cite = cite(KANN, 5, REVIEWED, 'Scope')
reports = [{
    'id': KANN_ID, 'protocolId': PID, 'firm': 'Kann Audits', 'title': 'Security Review for Lengo', 'dateLabel': '9 December 2026 · report date',
    'url': KANN_URL, 'sha256': KANN, 'reviewedCommit': REVIEWED, 'candidatePath': f'/evidence/supplements/candidates/{KANN_ID}.json', 'gates': gates,
    'reviewedVersion': 'Kann-Audits/Lengo-Audit (private) at the audited commit b41ee4ce0773c836acd70fc3899e1297aa174628 (Scope, p. 5); the same commit is public in wealthy-org/Lengo. The final commit 35b1b354 is where the fixes were merged and is not credited.',
    'citedCommits': [{'sha': REVIEWED, 'repo': REPO, 'citation': commit_cite}],
    'textKind': 'pdftotext', 'textExtractor': f'pypdf {pypdf.__version__} (PDF text layer; quotes checked whitespace-collapsed against the cited page)',
}]
candidate = {'candidate': {
    'schemaVersion': 'poa-evidence-candidate-v1', 'ingestionId': f'full-versions-2026-12-11-{KANN_ID}',
    'origin': {'url': KANN_URL, 'publisher': 'Kann Audits', 'fetchedAt': '2026-12-11T00:00:00Z', 'contentSha256': KANN, 'etag': None,
               'contentType': 'application/pdf', 'discoveredVia': 'https://kannaudits.com/audits/lengo-isolated-lending-december-2026'},
    'report': {'title': 'Security Review for Lengo', 'firmName': 'Kann Audits', 'publishedAt': '2026-12-09', 'reportUri': KANN_URL},
    'reviewedCode': {'repositoryUrl': f'https://github.com/{REPO}', 'reviewedCommit': REVIEWED, 'recheckCommit': None, 'chainId': None, 'deploymentAddress': None},
    'claims': [{'claimId': 'scope-1', 'kind': 'scope', 'target': f'{REPO}@{REVIEWED}',
                'statement': 'The report\'s Scope section lists LengoMarket.sol, ChainlinkOracle.sol and IPriceOracle.sol at the audited commit b41ee4c.',
                'sourceLocation': commit_cite, 'evidenceLevel': 'ai_extracted',
                'notes': 'Documented scope only. Does not establish function attestation, current deployment applicability or POA coverage.'}],
    'codeLinkage': {'status': 'unlinked', 'sourceBundleSha256': None, 'compiler': None, 'matchQuality': None, 'transformations': [], 'verifier': None},
    'blockers': [
        {'code': 'publisher_unverified', 'gate': 'G0', 'detail': 'Fetched from kannaudits.com; no publisher signature.', 'claimId': None},
        {'code': 'compilation_not_reproducible', 'gate': 'G3', 'detail': 'No deterministic build of the reviewed commit has been reproduced.', 'claimId': None},
        {'code': 'deployed_code_unmatched', 'gate': 'G4', 'detail': 'No deployed runtime bytecode has been matched to a build of the reviewed commit; file comparisons are in full-version-lengo.v1.json.', 'claimId': None},
        {'code': 'firm_attestation_missing', 'gate': 'G6', 'detail': 'No authenticated firm signature; publisher claims are not firm attestations.', 'claimId': None}],
    'extraction': {'method': 'mixed', 'modelOrToolVersion': f'pypdf {pypdf.__version__} and POA evidence collector'}, 'publicationState': 'candidate'},
    'draft': False, 'dateMeaning': '9 December 2026 · report date', 'dateCitation': cite(KANN, 1, '9 December 2026', 'Date reported'),
    'validation': {'valid': True, 'errors': [], 'gates': gates}}

bindings, rulings, searches, outcome = [], [], [], {}
def base(path):
    g = files[path]
    out = {'protocolId': PID, 'sourcePath': path, 'pathBasis': 'exact-path', 'contractIds': sorted(g['contractIds'])}
    if g['contracts']:
        out['contracts'] = sorted(g['contracts'])
    return out
for path, line in SCOPE_LINES.items():
    content = deployed(path, files[path]['contractIds'])
    reviewed = raw(REPO, REVIEWED, 'contracts/' + path)
    cm = fvlib.code_match(content, reviewed, REVIEWED, REPO, 'contracts/' + path)
    bindings.append({**base(path), 'file': path.split('/')[-1], 'reportId': KANN_ID, 'basis': 'scope-list', 'citation': cite(KANN, 5, line, 'Scope'), 'codeMatch': cm, 'note': NOTE})
    outcome[path] = cm['state']
    assert cm['state'] == 'source-identical' or cm['statements']['state'] in ('identical', 'imports-only'), f'{path}: deployed differs from b41ee4c'

# ---------------------------------------------------------------------------------------------- OpenZeppelin 5.x
LINE5 = [k for k in L.AUDITS if k.startswith('oz-v5-') or k == 'oz-rlp-2025-11']
repos = part2lib.Repos()
docs = part2lib.Docs(PDF)
scopes = L.read_scopes(docs)
oz_reports = {}
def oz_report(key):
    if key not in oz_reports:
        x = L.AUDITS[key]
        # The committed candidate of the same document (ext-* first, as the other protocols' supplements name it).
        held = sorted((p for p in (DATA / 'supplements/candidates').glob('*.json') if (lambda d: d.get('candidate', d))(json.loads(p.read_text())).get('origin', {}).get('contentSha256') == x['sha256']),
                      key=lambda p: (not p.name.startswith('ext-'), p.name))
        assert held, f'{key}: no committed candidate for {x["sha256"][:8]}'
        cand = f'/evidence/supplements/candidates/{held[0].name}'
        oz_reports[key] = {'id': f'fv-lengo-{key}', 'protocolId': PID, 'firm': x['firm'], 'title': x['title'], 'dateLabel': x['dateLabel'],
                           'url': f"https://raw.githubusercontent.com/{x['repo']}/{L.AUDIT_FOLDERS[x['repo']]}/{x['path']}", 'sha256': x['sha256'], 'reviewedCommit': None,
                           'candidatePath': cand, 'gates': dict(L.GATES),
                           'reviewedVersion': 'OpenZeppelin Contracts release audit; the phase commit of each file is recorded in its binding (build_library_audits.SCOPES).',
                           'textKind': 'pdftotext', 'textExtractor': f'pypdf {pypdf.__version__} (PDF text layer)'}
    return oz_reports[key]
def ancestor(repo, older, newer):
    d = repos.dir(repo)
    return subprocess.run(['git', '-C', str(d), 'merge-base', '--is-ancestor', older, newer], env=fvlib.ENV).returncode == 0
def holding(repo, path, text):
    """Commits (any branch) that put this exact file at path: the file's own history, not the release tags (OpenZeppelin
    tags sit on release branches that are not merged back)."""
    blob = part2lib.git_blob_id(text)
    out = (repos.git(repo, 'log', '--all', '--format=%H', f'--find-object={blob}', '--', path) or b'').decode().split()
    return [c for c in out if (repos.git(repo, 'rev-parse', f'{c}:{path}') or b'').decode().strip() == blob]
def order(repo, o, path, content, tags):
    """'earlier' when the phase reviewed an earlier state of the file than the deployed one, 'later' when it reviewed a later
    one, else 'unknown'. First by the file's history: a commit with the deployed file that is an ancestor of the phase
    commit makes it later (tnlib.TN.library_later_version); the phase commit, or a commit with the reviewed file, that is
    an ancestor of a commit with the deployed file makes it earlier. OpenZeppelin audits a release candidate on its own
    branch, so when the history decides nothing, the audit's release line decides: an audit of release 5.N is earlier
    than a deployed file first released in 5.N or later, and later than one last released before 5.N."""
    deployed_at = holding(repo, path, content)
    if any(ancestor(repo, d, o['full']) for d in deployed_at):
        return 'later'
    reviewed_at = [o['full']] + holding(repo, o['path'], o['reviewed'])
    if any(ancestor(repo, r, d) for r in reviewed_at for d in deployed_at):
        return 'earlier'
    m = re.fullmatch(r'oz-v(\d+)-(\d+)', o['audit'])
    if not m:
        return 'unknown'
    line = (int(m.group(1)), int(m.group(2)))
    first, last = (L.tag_key(t)[:2] for t in (tags[0], tags[-1]))
    return 'earlier' if line <= first else 'later' if line > last else 'unknown'
for path in sorted(p for p in files if p.startswith('lib/openzeppelin-contracts/')):
    repo, repo_path = L.lib_of(path)
    assert repo == L.OZ, path
    content = deployed(path, files[path]['contractIds'])
    rel = L.release_match(repos, repo, repo_path, content)
    tags = rel['exact'] or rel['normalized']
    assert tags and all(t.startswith('v5.') for t in tags), f'{path}: deployed file is no 5.x release file ({rel})'
    assert all(scopes[k] is not None for k in LINE5), 'an OpenZeppelin 5.x audit is not held'
    results = [L.judge(repos, k, ph, repo, repo_path, content) for k in LINE5 for ph in scopes[k]]
    same = [o for o in results if o['state'] in ('identical', 'imports-only')]
    # A phase whose code differs reviewed an earlier or a later version of the file (order); only an earlier version is
    # credited (weak earlier-version). One binding per audit: its last earlier-version phase.
    ordered = {id(o): order(repo, o, repo_path, content, tags) for o in results if o['state'] == 'differs'}
    later = [o for o in results if ordered.get(id(o)) == 'later']
    unknown = [o for o in results if ordered.get(id(o)) == 'unknown']
    earlier = list({o['audit']: o for o in results if ordered.get(id(o)) == 'earlier'}.values())
    chosen = same[:1] or earlier
    named = [o for o in results if o['state'] in ('identical', 'imports-only', 'differs', 'unchanged-in-diff')]
    def told(o):
        return L.outcome_text(o) + (f'; a commit with the deployed file is an ancestor of {o["commit"][:7]}, so the audit reviewed a later version' if o in later else '; the order of the reviewed and the deployed file is not established' if o in unknown else '')
    for o in chosen:
        assert o['page'] and o['quote'], (path, o)
        rp = o['path']  # the file's path in the library tree at the phase commit (ReentrancyGuard.sol was in security/ before 5.0.0)
        x = L.AUDITS[o['audit']]
        cm = fvlib.code_match(content, o['reviewed'], o['full'], repo, rp)
        rec = oz_report(o['audit'])
        if o in same:
            note = (f"OpenZeppelin {x['title']} names {repo_path.split('/')[-1]} ({o['phase']}, page {o['page']}); the deployed file (OpenZeppelin Contracts {L.span(tags)}) "
                    f"has the same code as {rp} at {o['full'][:12]}: only comments, whitespace, pragma or licence differ.")
            basis = 'library-same-version'
        else:
            note = (f"in scope · an earlier version was reviewed at {repo}@{o['full'][:12]} ({rp}, {o['phase']} of the {x['title']}, p. {o['page']}); "
                    f"the deployed code is the file of OpenZeppelin Contracts {L.span(tags)} ({o['changed']} normalized statements differ from the reviewed file). No held review of the file at the deployed code.")
            basis = 'scope-list'
            rulings.append(fvlib.ruling(PID, x['sha256'], path, 'weak', note, reason='earlier-version', contract_ids=files[path]['contractIds'], contracts=files[path]['contracts']))
        bindings.append({**base(path), 'file': repo_path.split('/')[-1], 'reportId': rec['id'], 'basis': basis,
                         'citation': cite(x['sha256'], o['page'], o['quote'], o['phase']), 'codeMatch': cm, 'note': note})
    outcome[path] = 'same-code' if same else 'earlier-version' if earlier else 'no-report'
    if not chosen:
        why = '; '.join(f"{L.AUDITS[o['audit']]['title']}: {told(o)}" for o in named) or 'none of them names it'
        searched = [{'firm': L.AUDITS[k]['firm'], 'title': L.AUDITS[k]['title'], 'url': f"https://raw.githubusercontent.com/{L.AUDITS[k]['repo']}/{L.AUDIT_FOLDERS[L.AUDITS[k]['repo']]}/{L.AUDITS[k]['path']}", 'sha256': L.AUDITS[k]['sha256']} for k in LINE5]
        searched.append({'firm': 'Kann Audits', 'title': 'Security Review for Lengo', 'url': KANN_URL, 'sha256': KANN})
        searches.append({'protocolId': PID, 'matchPaths': True, 'files': [path.split('/')[-1]], 'paths': [path], 'contractIds': sorted(files[path]['contractIds']), 'searchedAt': '2026-12-11',
                         'summary': f"No report found for {path} (OpenZeppelin Contracts {L.span(tags)}): Kann Audits' scope lists only LengoMarket.sol, ChainlinkOracle.sol and IPriceOracle.sol, and of the OpenZeppelin Contracts 5.x release audits {why}.",
                         'reports': searched})

missing = sorted(set(files) - set(outcome))
assert not missing, f'no outcome for {missing}'
reports += [oz_reports[k] for k in LINE5 if k in oz_reports]
SUPP = DATA / 'supplements'
(SUPP / f'full-version-{PID}.v1.json').write_text(json.dumps({'schemaVersion': 'poa-scope-supplement-v1', 'generatedAt': GEN, 'reports': reports, 'bindings': bindings, 'creditRulings': rulings}, indent=1, ensure_ascii=False))
(SUPP / 'candidates' / f'{KANN_ID}.json').write_text(json.dumps(candidate, indent=1, ensure_ascii=False))
search_file = SUPP / f'full-version-{PID}-audit-search.v1.json'
if searches:
    search_file.write_text(json.dumps({'schemaVersion': 'poa-audit-search-v1', 'generatedAt': GEN, 'searches': searches}, indent=1, ensure_ascii=False))
elif search_file.exists():
    search_file.unlink()
print('reports', len(reports), 'bindings', len(bindings), 'rulings', len(rulings), 'searches', len(searches))
for p in sorted(files):
    print(f"{outcome[p]:17} {files[p]['functions']:3} callables  {p}")
