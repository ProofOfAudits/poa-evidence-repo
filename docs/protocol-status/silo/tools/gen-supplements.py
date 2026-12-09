"""Writes data/supplements/full-version-silo.v1.json, full-version-silo-audit-search.v1.json and the report candidates.

Per defining file (sourcePath + sha256 of the deployed file): every report whose stated scope names the file (or its folder)
gets a binding with the page and quote; the deployed file is compared with the file at the report's reviewed commit(s).
Same sha256 -> source-identical; only comments/whitespace/pragma/imports differ -> source-differs with statements
identical/imports-only; otherwise source-differs plus a weak/earlier-version credit ruling. Files no report names get an
audit-search entry listing every report that was checked.
"""
import json, hashlib, subprocess, sys, os, re, urllib.parse, urllib.request
sys.path.insert(0, '/projects/sandbox/work/silo/tmp')
from stmts import compare
T = '/projects/sandbox/work/silo/tmp/'
EV = '/projects/sandbox/work/silo/ev/'
A = T + 'audits/'
REPO, REPO_DIR = 'silo-finance/silo-contracts-v2', T + 'silo-repo'
AT = 'ed18f3a33be1a08e786279c50b914b1d6eaf04c7'
GEN = '2026-12-09T12:00:00Z'
sha = lambda b: hashlib.sha256(b if isinstance(b, bytes) else b.encode()).hexdigest()
raw = lambda p: f'https://raw.githubusercontent.com/{REPO}/{AT}/' + urllib.parse.quote(p)

def pages(name):
    t = open(A + name + '.txt').read()
    out = {}
    for m in re.finditer(r'=== PAGE (\d+) ===\n(.*?)(?==== PAGE \d+ ===|\Z)', t, re.S):
        out[int(m.group(1))] = m.group(2)
    return out

LIG = lambda s: s.replace('ﬁ', 'fi').replace('ﬂ', 'fl')
def find(name, needle, only_pages=None):
    for p, text in sorted(pages(name).items()):
        if only_pages and p not in only_pages:
            continue
        for line in text.split('\n'):
            if needle in LIG(line):
                return p, line.strip()
    return None

# Reports: id, firm, title, date label, document, reviewed commit(s), scope rule, extractor.
R = {}
def report(key, **kw):
    kw.setdefault('draft', False)
    kw['sha256'] = sha(open(A + kw['pdf'], 'rb').read())
    R[key] = kw

full = lambda c: subprocess.check_output(['git', '-C', REPO_DIR, 'rev-parse', c + '^{commit}']).decode().strip()
report('r9', id='silo-certora-continuous-2026-03', firm='Certora', title='Silo Enterprise Continuous Audit (Security Assessment, Draft Report)', dateLabel='March 2026 · report date', pdf='r9.pdf', txt='r9', url=raw('audits/v3/Silo Enterprise Continuous Audit.pdf'),
       commits=[full('9ff762fad10eb1a20081efc1652a7f0b8a1d0367')], draft=True, extractor='pypdf 7.3.1',
       scope=lambda p: ('silo-core/contracts/**', 3, 'silo-core/contracts/**', 'scope-folder') if p.startswith('silo-core/contracts/') else (('silo-oracles/contracts/**', 3, 'silo-oracles/contracts/**', 'scope-folder') if p.startswith('silo-oracles/contracts/') else None),
       commitQuote=(3, '9ff762fad10eb1a200'), version='Project Scope: silo-contracts-v3, commit 9ff762fad10eb1a20081efc1652a7f0b8a1d0367')
LIST7 = [l.strip() for l in (pages('r7')[3] + pages('r7')[4]).split('\n') if l.strip().startswith(('silo-core/', 'silo-vaults/'))]
def list_scope(name, prefix='', pg=None, basis='scope-list'):
    def f(p):
        q = p[len(prefix):] if prefix and p.startswith(prefix) else (p if not prefix else None)
        if q is None:
            return None
        hit = find(name, q, pg)
        if not hit:
            return None
        page, line = hit
        line = line.lstrip('-•  ').strip()
        return (line, page, line, basis)
    return f
report('r7', id='silo-certora-defaulting-2026-02', firm='Certora', title='Silo - Liquidations by Defaulting (Security Assessment, Final Report, 2ad3aec)', dateLabel='February 2026 · report date', pdf='r7.pdf', txt='r7', url=raw('audits/v3/Silo - Description - Final Report (2ad3aec).pdf'),
       commits=[full('2ad3aec634'), full('f77309ddd7')], extractor='pypdf 7.3.1', scope=list_scope('r7', pg={3, 4}), commitQuote=(3, 'f77309ddd7 2ad3aec634 Solidity'),
       version='Initial commit f77309ddd7, final commit 2ad3aec634 (fix review)')
report('r1', id='silo-certora-defaulting-v2-2026-02', firm='Certora', title='Silo - Defaulting Liquidations (Security Assessment, Final Report)', dateLabel='February 2026 · report date', pdf='r1.pdf', txt='r1', url=raw('audits/v2/Silo - Defaulting Liquidations - Final Report .pdf'),
       commits=[full('39d5d6e474'), full('f77309ddd7')], extractor='pypdf 7.3.1', scope=list_scope('r1', pg={3, 4}), commitQuote=(3, 'f77309ddd7 39d5d6e474 Solidity'),
       version='Initial commit f77309ddd7, final commit 39d5d6e474 (fix review)')
def r5_scope(p):
    if p.startswith('silo-core/contracts/hooks/defaulting/'):
        return ('silo-core/contracts/hooks/defaulting/*', 3, 'silo-core/contracts/hooks/defaulting/*', 'scope-folder')
    if p == 'silo-core/contracts/incentives/SiloIncentivesControllerFactory.sol':
        return ('core/contracts/incentives/SiloIncentivesControllerFactory.sol', 3, 'core/contracts/incentives/SiloIncentivesControllerFactory.sol', 'scope-list')
    return list_scope('r5', pg={3})(p)
report('r5', id='silo-enigma-dark-v3-2026-02', firm='Enigma Dark', title='Silo Finance: Silo V3 Security Review', dateLabel='February 2026 · report date', pdf='r5.pdf', txt='r5', url=raw('audits/v3/2026-02_Security Review_Silo Finance_Silo_v3.pdf'),
       commits=['bc309a8400cfe3cea56bdaad426feb6811649ba4'], extractor='pdfminer.six', scope=r5_scope, commitQuote=(2, 'bc309a8400cfe3cea56bdaad426feb6811649ba4'),
       version='silo-finance/silo-contracts-v3 d1827be...80ab80d, post-audit linter fixes at bc309a8400cfe3cea56bdaad426feb6811649ba4')
report('r8', id='silo-certora-oracles-2026-02', firm='Certora', title='Silo - Aggregator and Manageable Oracle (Security Assessment, Final Report)', dateLabel='February 2026 · report date', pdf='r8.pdf', txt='r8', url=raw('audits/v3/Silo - Silo - Aggregator and Manageable Oracle - Final Report.pdf'),
       commits=[full('d9c8ea5398'), full('c2bc4b1a61'), full('d8e16a4cb8')], extractor='pypdf 7.3.1', scope=list_scope('r8', pg={3, 4}), commitQuote=(3, 'd9c8ea5398 Solidity'),
       version='Initial commits PR-1746 (c2bc4b1a61) and PR-1748 (d8e16a4cb8), final commit d9c8ea5398')
SILO_DOCS = 'https://docs.silo.finance/assets/files/'
report('d11', id='silo-certora-leverage-2025-07', firm='Certora', title='Silo Leverage (Security Assessment, Final Report)', dateLabel='July 2025 · report date', pdf='d11.pdf', txt='d11', url=SILO_DOCS + 'Certora_Silo_Leverage_Audit_Report-720a99e129df36314f92b293704548c7.pdf',
       commits=[full('66a08a3'), full('af2ba96')], extractor='pypdf 7.3.1', scope=list_scope('d11', pg={3}), commitQuote=(3, 'af2ba96 66a08a3 EVM'), version='Initial commit af2ba96, final commit 66a08a3')
report('d14', id='silo-certora-kink-2025-10', firm='Certora', title='Silo - Kink Model (Security Assessment, Final Report)', dateLabel='September-October 2025 · report date', pdf='d14.pdf', txt='d14', url=SILO_DOCS + 'Silo-IRM_Certora_Audit-0613b83e31a69c793da4ae1f564bec6a.pdf',
       commits=[full('8e87c7da21'), full('f12498e302')], extractor='pypdf 7.3.1', scope=list_scope('d14', prefix='silo-core/', pg={3}), commitQuote=(3, 'Model Repo 8e87c7da21 f12498e302'), version='Latest commit 8e87c7da21, initial commit f12498e302 (paths relative to silo-core)')
def d15_scope(p):
    hit = find('d15', 'diff --git a/' + p) if p.startswith('silo-core/') else None
    return (p, hit[0], hit[1], 'contract-named') if hit else None
report('d15', id='silo-cantina-dirm-2025-10', firm='Cantina', title='Silo Finance Dynamic Kink Model Security Review', dateLabel='October 2025 · report date', pdf='d15.pdf', txt='d15', url=SILO_DOCS + 'Silo_IRM_Spearbit_Audit-b723ba57a04e74382a49f88e53bfa321.pdf',
       commits=[full('f12498e3'), full('499f0ce6')], extractor='pypdf 7.3.1', scope=d15_scope, commitQuote=(4, 'From Sep 23rd to Sep 30th the Cantina team conducted a review of silo-contracts-v2 on commit hash'),
       version='Reviewed at 499f0ce6; the fix review at f12498e3 concluded that all findings were addressed')
SP_TOP = {'Silo.sol', 'SiloConfig.sol', 'SiloDeployer.sol', 'SiloFactory.sol', 'SiloLens.sol'}
def sp_scope(p):
    if not p.startswith('silo-core/contracts/'):
        return None
    rest = p[len('silo-core/contracts/'):]
    if rest in SP_TOP:
        hit = find('d17', rest, {4})
        return (rest, 4, hit[1], 'scope-list') if hit else None
    for d in ('interestRateModel', 'lib', 'utils'):
        if rest.startswith(d + '/'):
            hit = find('d17', d + '/*', {4})
            return (d + '/*', 4, hit[1], 'scope-folder') if hit else None
    return None
report('d17', id='silo-sigma-prime-core-2025-04', firm='Sigma Prime', title='Silo Finance Silo Core Security Assessment Report (Version 2.0)', dateLabel='April 2025 · report date', pdf='d17.pdf', txt='d17', url=SILO_DOCS + 'SP_Silo_Core_Security_Assessment_Report_v2.0-6c5f5bb40b34450300b9fe59133ea870.pdf',
       commits=[full('8def80e'), full('6631f79')], extractor='pypdf 7.3.1', scope=sp_scope, commitQuote=(4, 'The scope of this time-boxed review was strictly limited to the following ﬁles and directories at commit 6631f79.'),
       version='Scope at commit 6631f79; fixes assessed at commit 8def80e (paths relative to silo-core/contracts)')
report('d12', id='silo-enigma-dark-v2-core-2025-04', firm='Enigma Dark', title='Best-Efforts Security Review: Silo v2 Core', dateLabel='April 16, 2025 · report date', pdf='d12.pdf', txt='d12', url=SILO_DOCS + 'Enigma_Security_Review_Silo_v2_Core-0bff605e42a23f1d8cecfd82f40f814d.pdf',
       commits=['c6eb7cc7cb8f5ed78f3cbe36a4a54558b32e3b34'], extractor='pdfminer.six', scope=lambda p: ('silo-contracts-v2/silo-core', 2, 'silo-contracts-v2/silo-core', 'scope-folder') if p.startswith('silo-core/') else None,
       commitQuote=(2, 'c6eb7cc7cb8f5ed78f3cbe36a4a54558b32e3b34'), version='silo-contracts-v2/silo-core at c6eb7cc7cb8f5ed78f3cbe36a4a54558b32e3b34')
report('g22', id='silo-certora-core-2025-05', firm='Certora', title='SiloCore v2 (Security Assessment & Formal Verification, Final Report)', dateLabel='May 2025 · report date', pdf='g22.pdf', txt='g22', url='https://drive.google.com/file/d/11NPYteRIHsnSJ4eknF8KKrHwNVQoJrY0',
       commits=[full('3db357d'), full('8b56c53')], extractor='pypdf 7.3.1', scope=lambda p: ('silo-core/contracts/*', 3, 'silo-core/contracts/*', 'scope-folder') if p.startswith('silo-core/contracts/') else None,
       commitQuote=(3, '3db357d 8b56c53 EVM'), version='Latest commit 3db357d, initial commit 8b56c53; scope written as silo-core/contracts/*')
report('r2', id='silo-certora-core-2024-11', firm='Certora', title='Silo contracts v2 (Security Assessment & Formal Verification, November 2024)', dateLabel='November 2024 · report date', pdf='r2.pdf', txt='r2', url=raw('audits/v2/reports/25-11-2024_Certora.pdf'),
       commits=[full('e538933')], extractor='pypdf 7.3.1', scope=lambda p: ('silo-core/contracts/*', 3, 'silo-core/contracts/*', 'scope-folder') if p.startswith('silo-core/contracts/') else None,
       commitQuote=(3, 'e538933 EVM'), version='Latest commit e538933; scope written as silo-core/contracts/*')

# OpenZeppelin release audits (documents and phase commits as recorded by the existing library supplements).
OZ = {
    'oz50': dict(id='silo-oz-v5-0', firm='OpenZeppelin', title='Contracts 5.0 Release Audit', dateLabel='3 October 2023 · report date', url='https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits/2023-10-v5.0.pdf', candidatePath='/evidence/supplements/candidates/ext-oz-v5-0.json', pdf='oz50.pdf'),
    'oz51': dict(id='silo-oz-v5-1', firm='OpenZeppelin', title='OpenZeppelin Contracts Release v5.1 Audit', dateLabel='October 2024 · report date', url='https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits/2024-10-v5.1.pdf', candidatePath='/evidence/supplements/candidates/libfalcon-oz-v5-1.json', pdf='oz51.pdf'),
}
for v in OZ.values():
    v['sha256'] = sha(open(A + v['pdf'], 'rb').read())
OZC = {'99a4cfc': '99a4cfca17279b77ae945b30cf9f7e87b21bf6f8', '8fff875': '8fff875589443c607ac4ef2d201a6d8bec5a43c8', 'b027c35': 'b027c3541c03348767b62d45721eaa7d50f02b65', 'adbb8c9': 'adbb8c9d27e77452bc2253397908d3d044808e62', 'aba9ff6': 'aba9ff61ac6d610eab12b1528c6f22f98dbb4dd3'}
# file -> list of (report, page, quote, section, phase commit, repoPath, basis)
OZ_SCOPE = {
    'access/AccessControl.sol': [('oz50', 7, 'AccessControl.sol', 'Scope Phase 3', 'b027c35', 'contracts/access/AccessControl.sol', 'scope-list')],
    'access/extensions/AccessControlEnumerable.sol': [('oz50', 7, 'AccessControlEnumerable.sol', 'Scope Phase 3', 'b027c35', 'contracts/access/extensions/AccessControlEnumerable.sol', 'scope-list'), ('oz51', 5, 'AccessControlEnumerable.sol', 'Scope Phase 1 (changes since 5.0.0)', 'aba9ff6', 'contracts/access/extensions/AccessControlEnumerable.sol', 'scope-list')],
    'access/Ownable.sol': [('oz50', 7, 'Ownable.sol', 'Scope Phase 3', 'b027c35', 'contracts/access/Ownable.sol', 'scope-list')],
    'access/Ownable2Step.sol': [('oz50', 7, 'Ownable2Step.sol', 'Scope Phase 3', 'b027c35', 'contracts/access/Ownable2Step.sol', 'scope-list')],
    'utils/Pausable.sol': [('oz50', 8, 'Pausable.sol', 'Scope Phase 3', 'b027c35', 'contracts/security/Pausable.sol', 'scope-list')],
    'token/ERC721/ERC721.sol': [('oz50', 8, 'ERC721.sol', 'Scope Phase 3', 'b027c35', 'contracts/token/ERC721/ERC721.sol', 'scope-list'), ('oz51', 5, 'ERC721.sol', 'Scope Phase 1 (changes since 5.0.0)', 'aba9ff6', 'contracts/token/ERC721/ERC721.sol', 'scope-list')],
    'utils/Nonces.sol': [('oz50', 68, 'In Nonces.sol:', 'N-53 Typographical Errors - Phase 5', 'adbb8c9', 'contracts/utils/Nonces.sol', 'contract-named')],
    # Upgradeable variants: the report names the non-upgradeable source file the upgradeable package is generated from.
    'token/ERC20/ERC20Upgradeable.sol': [('oz50', 6, 'ERC20.sol', 'Scope Phase 1', None, 'contracts/token/ERC20/ERC20.sol', 'renamed-file')],
    'token/ERC20/extensions/ERC20PermitUpgradeable.sol': [('oz50', 6, 'ERC20Permit.sol', 'Scope Phase 1', None, 'contracts/token/ERC20/extensions/ERC20Permit.sol', 'renamed-file')],
    'utils/cryptography/EIP712Upgradeable.sol': [('oz50', 7, 'EIP712.sol', 'Scope Phase 2', None, 'contracts/utils/cryptography/EIP712.sol', 'renamed-file')],
}
def oz_rel(p):
    for pre in ('gitmodules/openzeppelin-contracts-upgradeable-5/contracts/', 'gitmodules/openzeppelin-contracts-5/contracts/', 'openzeppelin5/', '@openzeppelin/contracts/'):
        if p.startswith(pre):
            return p[len(pre):]
    return None
_oz = {}
def oz_file(commit, path):
    k = (commit, path)
    if k not in _oz:
        try:
            _oz[k] = urllib.request.urlopen(f'https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/{commit}/{path}', timeout=60).read().decode()
        except Exception:
            _oz[k] = None
    return _oz[k]

def at(commit, path):
    r = subprocess.run(['git', '-C', REPO_DIR, 'show', f'{commit}:{path}'], capture_output=True)
    return r.stdout.decode() if r.returncode == 0 else None

# Deployed content per group.
D = EV + 'data/catalog/'
idx = json.load(open(D + 'index.json'))
cat = json.load(open(D + [p for p in idx['protocols'] if p['id'] == 'silo'][0]['dataUrl'].split('/')[-1]))
srcs = {c['id']: c['sourceUri'].split('/')[-1] for c in cat['contracts'] if c['routing'].get('kind') != 'eip1167-proxy'}
_b = {}
def bundle(cid):
    if cid not in _b:
        _b[cid] = json.load(open(D + 'sources/' + srcs[cid]))['sources']
    return _b[cid]
groups = json.load(open(T + 'defining-files.json'))['groups']

def cit(doc, page, quote, section=None):
    return {'documentSha256': doc, 'locator': f'page:{page}' + (f';section:{section}' if section else ''), 'page': page, 'quote': quote, 'quoteSha256': sha(quote)}

bindings, rulings, searches = [], [], []
summary = {'same': 0, 'earlier': 0, 'notcompared': 0, 'none': 0}
group_status = []
for g in groups:
    p = g['sourcePath']
    content = bundle(g['templates'][0])[p]['content']
    assert sha(content) == g['sha256']
    ids = sorted(set(g['contractIds']) | set(g['templates']))
    base = {'protocolId': 'silo', 'sourcePath': p, 'pathBasis': 'exact-path', 'contractIds': ids, 'contracts': g['contracts']}
    made = []
    if p.split('/')[0] in ('silo-core', 'silo-oracles'):
        for key, r in R.items():
            s = r['scope'](p)
            if not s:
                continue
            file_written, page, quote, basis = s
            best = None
            for c in r['commits']:
                rev = at(c, p)
                if rev is None:
                    continue
                st, lines = compare(content, rev)
                rank = 0 if sha(rev) == g['sha256'] else (1 if st['state'] in ('identical', 'imports-only') else 2)
                cand = (rank, c, rev, st, lines)
                if best is None or rank < best[0]:
                    best = cand
            if best is None:
                continue  # the file does not exist at the reviewed commit(s)
            rank, c, rev, st, lines = best
            b = {**base, 'file': file_written, 'reportId': r['id'], 'basis': basis, 'citation': cit(r['sha256'], page, quote),
                 'codeMatch': {'state': 'source-identical' if rank == 0 else 'source-differs', 'reviewedCommit': c, 'repo': REPO, 'repoPath': p, 'deployedSha256': g['sha256'], 'reviewedSha256': sha(rev), 'changedLines': 0 if rank == 0 else lines, 'statements': {'state': 'identical', 'changed': 0} if rank == 0 else st}}
            if rank == 0:
                b['note'] = f"{r['firm']} {r['title']}: the report's scope names {file_written} (page {page}); the deployed file equals {REPO}@{c[:12]}:{p} byte for byte."
            elif rank == 1:
                b['note'] = f"{r['firm']} {r['title']}: the report's scope names {file_written} (page {page}); compared with {REPO}@{c[:12]}:{p}: same code; only {'import statements, ' if st['state'] == 'imports-only' else ''}comments, whitespace, pragma or licence differ."
            else:
                b['note'] = f"{r['firm']} {r['title']}: the report's scope names {file_written} (page {page}); the deployed file differs from {REPO}@{c[:12]}:{p} ({st['changed']} statements)."
                rulings.append({'protocolId': 'silo', 'documentSha256': r['sha256'], 'sourcePath': p, 'contractIds': ids, 'contracts': g['contracts'], 'ruling': 'weak', 'reason': 'earlier-version', 'note': f"The deployed declaration differs from the file at this report's reviewed revision {c[:12]} ({st['changed']} statements)."})
            bindings.append(b); made.append(rank)
    rel = oz_rel(p)
    if rel is not None and rel in OZ_SCOPE:
        for (rk, page, quote, section, phase, repoPath, basis) in OZ_SCOPE[rel]:
            r = OZ[rk]
            b = {**base, 'file': quote.replace('In ', '').rstrip(':'), 'reportId': r['id'], 'basis': basis, 'citation': cit(r['sha256'], page, quote, section)}
            if phase is None:
                b['note'] = f"OpenZeppelin {r['title']} names {quote} ({section}, page {page}), the source the openzeppelin-contracts-upgradeable package generates {rel.split('/')[-1]} from. The upgradeable file is a generated variant, so a statement comparison with the reviewed file is not established."
                bindings.append(b); made.append(3)
                continue
            rev = oz_file(OZC[phase], repoPath)
            assert rev is not None, (phase, repoPath)
            st, lines = compare(content, rev)
            rank = 0 if sha(rev) == g['sha256'] else (1 if st['state'] in ('identical', 'imports-only') else 2)
            b['codeMatch'] = {'state': 'source-identical' if rank == 0 else 'source-differs', 'reviewedCommit': OZC[phase], 'repo': 'OpenZeppelin/openzeppelin-contracts', 'repoPath': repoPath, 'deployedSha256': g['sha256'], 'reviewedSha256': sha(rev), 'changedLines': 0 if rank == 0 else lines, 'statements': {'state': 'identical', 'changed': 0} if rank == 0 else st}
            b['note'] = f"OpenZeppelin {r['title']} names {quote} ({section}, page {page}), commit {phase}; compared with OpenZeppelin/openzeppelin-contracts@{OZC[phase][:12]} ({repoPath}): " + ('identical.' if rank == 0 else ('same code; only ' + ('import statements, ' if st['state'] == 'imports-only' else '') + 'comments, whitespace, pragma or licence differ.' if rank == 1 else f"{st['changed']} statements differ."))
            if rank == 2:
                rulings.append({'protocolId': 'silo', 'documentSha256': r['sha256'], 'sourcePath': p, 'contractIds': ids, 'contracts': g['contracts'], 'ruling': 'weak', 'reason': 'earlier-version', 'note': f"The deployed declaration differs from the file at this report's reviewed revision {phase} ({st['changed']} statements)."})
            bindings.append(b); made.append(rank)
    status = 'same' if any(m in (0, 1) for m in made) else ('notcompared' if 3 in made else ('earlier' if made else 'none'))
    group_status.append((status, g['functions'], p, g['sha256'][:10], sorted(set(made))))
    summary[status] += g['functions']
    if not made:
        searched = [{'firm': r['firm'], 'title': r['title'], 'url': r['url'], 'sha256': r['sha256']} for r in R.values()]
        if rel is not None:
            searched += [{'firm': v['firm'], 'title': v['title'], 'url': v['url'], 'sha256': v['sha256']} for v in OZ.values()]
        if p.startswith('contracts/'):
            YB = [('statemind', 'Statemind'), ('chainsecurity', 'ChainSecurity'), ('quantstamp', 'Quantstamp'), ('electisec', 'Electisec'), ('pashov', 'Pashov Audit Group'), ('mixbytes', 'MixBytes'), ('mixbytes-hybrid-vault', 'MixBytes'), ('chainsecurity-hybrid-vault', 'ChainSecurity'), ('chainsecurity-yblendingoracle', 'ChainSecurity')]
            searched += [{'firm': firm, 'title': f'Yield Basis security audit ({f})', 'url': f'https://docs.yieldbasis.com/pdf/audit/{f}.pdf', 'sha256': sha(open(T + 'yb/' + f + '.pdf', 'rb').read())} for f, firm in YB]
        why = ('a Yield Basis integration contract (UNLICENSED, root folder contracts/) verified at the Silo market address; it is not in the silo-finance/silo-contracts-v2 repository and none of the {n} Silo reports names it'
               if p.startswith('contracts/') else
               ('a file of the silo-finance/silo-contracts-v2 repository that none of the {n} reports names in its scope at a commit where the file exists' ))
        searches.append({'protocolId': 'silo', 'matchPaths': True, 'files': [p.split('/')[-1]], 'paths': [p], 'contractIds': ids, 'searchedAt': '2026-12-09',
                         'summary': f'No report found for {p}: ' + why + '. Searched: the silo-contracts-v2 audits folder at ' + AT[:12] + ', the Silo audits page https://docs.silo.finance/docs/audits/ and the report links there' + (', and the Yield Basis audits page https://docs.yieldbasis.com/user/reference/audits (none of its reports names the file)' if p.startswith('contracts/') else '') + '.', 'reports': searched})

for r in R.values():
    r['_used'] = any(b['reportId'] == r['id'] for b in bindings)
for v in OZ.values():
    v['_used'] = any(b['reportId'] == v['id'] for b in bindings)
gates = {'G0': 'blocked', 'G1': 'passed', 'G2': 'passed', 'G3': 'blocked', 'G4': 'blocked', 'G5': 'blocked', 'G6': 'blocked', 'G7': 'not_applicable'}
reports = []
cand_dir = EV + 'data/supplements/candidates/'
for key, r in R.items():
    if not r['_used']:
        continue
    cq = r['commitQuote']
    cpath = f"/evidence/supplements/candidates/{r['id']}.json"
    envelope = {'candidate': {'schemaVersion': 'poa-evidence-candidate-v1', 'ingestionId': f"full-versions-2026-12-09-{r['id']}",
        'origin': {'url': r['url'], 'publisher': 'Silo Finance', 'fetchedAt': '2026-12-09T00:00:00Z', 'contentSha256': r['sha256'], 'etag': None, 'contentType': 'application/pdf', 'discoveredVia': f'https://github.com/{REPO}/tree/{AT}/audits' if r['url'].startswith('https://raw.githubusercontent.com/') else 'https://docs.silo.finance/docs/audits/'},
        'report': {'title': r['title'], 'firmName': r['firm'], 'publishedAt': None, 'reportUri': r['url']},
        'reviewedCode': {'repositoryUrl': f'https://github.com/{REPO}', 'reviewedCommit': r['commits'][0], 'recheckCommit': None, 'chainId': None, 'deploymentAddress': None},
        'claims': [{'claimId': 'reviewed-revision', 'kind': 'reviewed_revision', 'target': r['commits'][0], 'statement': r['version'], 'sourceLocation': cit(r['sha256'], cq[0], cq[1]), 'evidenceLevel': 'ai_extracted', 'notes': None}],
        'codeLinkage': {'status': 'unlinked', 'sourceBundleSha256': None, 'compiler': None, 'matchQuality': None, 'transformations': [], 'verifier': None},
        'blockers': [{'code': 'firm_attestation_missing', 'gate': 'G6', 'detail': 'No cryptographic firm attestation was available with the report.', 'claimId': None}, {'code': 'publisher_unverified', 'gate': 'G0', 'detail': 'The report was obtained from a Silo Finance publication (repository audits folder or docs.silo.finance), not from the firm.', 'claimId': None}],
        'extraction': {'method': 'mixed', 'modelOrToolVersion': r['extractor'] + ' text layer and POA evidence collector'}, 'publicationState': 'candidate'}, 'draft': r['draft'], 'validation': {'valid': True, 'errors': [], 'gates': gates}}
    json.dump(envelope, open(cand_dir + r['id'] + '.json', 'w'))
    rep = {'id': r['id'], 'protocolId': 'silo', 'firm': r['firm'], 'title': r['title'], 'dateLabel': r['dateLabel'], 'url': r['url'], 'sha256': r['sha256'], 'reviewedCommit': r['commits'][0], 'candidatePath': cpath, 'gates': gates,
           'reviewedVersion': r['version'], 'citedCommits': [{'sha': c, 'repo': REPO, 'citation': cit(r['sha256'], r['commitQuote'][0], r['commitQuote'][1])} for c in r['commits']], 'textKind': 'pdftotext', 'textExtractor': r['extractor'] + ' (PDF text layer)'}
    if r['draft']:
        rep['draft'] = True
    reports.append(rep)
for key, v in OZ.items():
    if v['_used']:
        reports.append({'id': v['id'], 'protocolId': 'silo', 'firm': v['firm'], 'title': v['title'], 'dateLabel': v['dateLabel'], 'url': v['url'], 'sha256': v['sha256'], 'reviewedCommit': None, 'candidatePath': v['candidatePath'], 'gates': {'G0': 'passed', 'G1': 'passed', 'G2': 'blocked', 'G3': 'blocked', 'G4': 'blocked', 'G5': 'blocked', 'G6': 'blocked', 'G7': 'not_applicable'},
                        'reviewedVersion': 'OpenZeppelin Contracts release audit; the phase commit of each file is recorded in its binding', 'textKind': 'pdftotext', 'textExtractor': 'pypdf 7.3.1 (PDF text layer)'})
json.dump({'schemaVersion': 'poa-scope-supplement-v1', 'generatedAt': GEN, 'reports': reports, 'bindings': bindings, 'creditRulings': rulings}, open(EV + 'data/supplements/full-version-silo.v1.json', 'w'), indent=1)
json.dump({'schemaVersion': 'poa-audit-search-v1', 'generatedAt': GEN, 'searches': searches}, open(EV + 'data/supplements/full-version-silo-audit-search.v1.json', 'w'), indent=1)
json.dump(group_status, open(T + 'group-status.json', 'w'), indent=0)
print('reports', len(reports), 'bindings', len(bindings), 'rulings', len(rulings), 'searches', len(searches))
print('callables by expected status', summary)
for s in sorted(group_status):
    print(s)
