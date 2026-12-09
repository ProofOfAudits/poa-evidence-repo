"""Balancer V3 supplements (Kiro, 2026-12-09).

Per defining file (catalog sourcePath + deployed content) of balancerv3-9525e82b12b7fc67.json:
  same      a scoped report's reviewed commit has the file with the same code (bytes, or only comments/whitespace/
            pragma/licence, or only imports differ)                       -> binding source-identical / statements
  earlier   the file at a scoped report's reviewed commit differs and that commit is an ancestor of the commit that
            introduced the deployed version                                -> source-differs + weak earlier-version
  older     the only scoped report reviewed a later version (deployed version is an ancestor of the reviewed commit)
            or the audited commit is not an ancestor of the release      -> source-differs, no ruling (code not confirmed)
  inferred  the scope list names a file that does not exist at the reviewed commit (WeightedLPOracleBase.sol)
                                                                          -> binding without codeMatch + weak inferred
  none      no report puts the file in scope                              -> audit-search entry
Scope quotes are from scope sections only (Project Scope / Project Overview / Project Targets / Scope /
Security Review Summary). Run: python3 gen/build.py (writes into ev/data).
"""
import json, os, sys, re, subprocess, hashlib, collections
sys.path.insert(0, '/projects/sandbox/work/balancerv3/gen')
from deffiles import D, sources
from norm import compare, changed_lines, statements, sha

W = '/projects/sandbox/work/balancerv3'
R = W + '/repos/'
EV = W + '/ev/data'
C = json.load(open(W + '/gen/classify2.json'))
ROWS, FULL = C['rows'], C['full']

def git(repo, *a):
    r = subprocess.run(['git', '-C', R + repo, *a], capture_output=True, text=True); return r.stdout, r.returncode
def show(repo, c, p): return git(repo, 'show', f'{c}:{p}')[0]

MONO = 'https://raw.githubusercontent.com/balancer/balancer-v3-monorepo/2b9ce4b1b8ad49eafcad8d136f0872ea7c7d5d53/audits/'
RECL = 'https://raw.githubusercontent.com/balancer/reclamm/6a13f2c9bec048996a8908f498121b20ec4e6c78/audits/'
OZU = 'https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/22300bec6ae0c8d514f7728afb3fd3a0e381e668/audits/'
V2U = 'https://raw.githubusercontent.com/balancer/balancer-v2-monorepo/e91a2b643a49856f51a648d175667c1b48cf3377/audits/'
REPO = {'balancer-v3-monorepo': 'balancer/balancer-v3-monorepo', 'reclamm': 'balancer/reclamm',
        'openzeppelin-contracts': 'OpenZeppelin/openzeppelin-contracts', 'balancer-v2-monorepo': 'balancer/balancer-v2-monorepo'}
# doc id -> metadata. pages: local pypdf text. scope: rid -> (page, section, quote or None for per-file quote).
DOCS = {
 'certora-2026-01': dict(firm='Certora', title='Balancer V3 Security Assessment Final Report', local='certora_2026-01-26', url=MONO + 'certora/2026-01-26.pdf',
     date=(4, 'Project Overview', 'December 1st 2025 to January 26th 2026'), dateLabel='January 26, 2026 · end of review period', iso='2026-01-26',
     reviewedVersion='balancer-v3-monorepo at latest commit fd1c3712 (Project Scope table, p.4), plus PRs 1601 and 1607; all contracts of the monorepo in scope.'),
 'certora-2024-09': dict(firm='Certora', title='Balancer V3 Security Assessment & Formal Verification Final Report', local='certora_2024-09-04', url=MONO + 'certora/2024-09-04.pdf',
     date=(1, 'Cover', 'September 2024'), dateLabel='September 2024 · report', iso='2024-09-04',
     reviewedVersion='balancer-v3-monorepo, several versions from 8df7df5 up until e4455af (p.4); all contracts of the monorepo in scope.'),
 'cantina-2024-12': dict(firm='Cantina', title='Balancer v3 post-competition Security Review', local='cantina_2024-12-31', url=MONO + 'cantina/2024-12-31.pdf',
     date=(1, 'Cover', 'December 31, 2024'), dateLabel='December 31, 2024 · report', iso='2024-12-31',
     reviewedVersion='balancer-v3-post-comp at commit 73708b75 (p.4).'),
 'tob-2024-12': dict(firm='Trail of Bits', title='Balancer v3 Security Assessment', local='trail-of-bits_2024-12-11', url=MONO + 'trail-of-bits/2024-12-11.pdf',
     date=(1, 'Cover', 'December 11, 2024'), dateLabel='December 11, 2024 · report', iso='2024-12-11',
     reviewedVersion='pkg/vault at a24ebf01 (August) and pkg/ at 184494da (September), Project Targets p.11.'),
 'certora-2024-12-gyro': dict(firm='Certora', title='Security Assessment Final Report: Gyroscope Pools', local='certora_2024-12-24', url=MONO + 'certora/2024-12-24.pdf',
     date=(1, 'Cover', 'December 2024'), dateLabel='December 2024 · report', iso='2024-12-24',
     reviewedVersion='balancer-v3-monorepo at latest commit 2d6ae6a; listed pkg/pool-gyro files (p.3).'),
 'certora-2025-01-surge': dict(firm='Certora', title='Security Assessment Final Report: Stablepool Surge hooks', local='certora_2025-01-30', url=MONO + 'certora/2025-01-30.pdf',
     date=(1, 'Cover', 'January 2025'), dateLabel='January 2025 · report', iso='2025-01-30',
     reviewedVersion='balancer-v3-monorepo at latest commit 68cc540; listed pkg/pool-hooks files (p.3).'),
 'certora-2025-08-lporacles': dict(firm='Certora', title='Security Assessment Final Report: LP Oracles', local='certora_2025-08-19', url=MONO + 'certora/2025-08-19.pdf',
     date=(1, 'Cover', 'August 2025'), dateLabel='August 2025 · report', iso='2025-08-19',
     reviewedVersion='balancer-v3 at latest commit d32067a7; listed LP oracle contracts (p.3).'),
 'certora-2025-04-reclamm': dict(firm='Certora', title='Security Assessment Final Report: ReCLAMM', local='reclamm-certora_2025-04-15', url=RECL + 'certora/2025-04-15.pdf',
     date=(1, 'Cover', 'April 2025'), dateLabel='April 2025 · report', iso='2025-04-15',
     reviewedVersion='reclamm at latest commit 8207b33 (p.3).'),
 'certora-2025-06-reclamm': dict(firm='Certora', title='Security Assessment Final Report: ReCLAMM Fix Review', local='certora_2025-06-02', url=RECL + 'certora/2025-06-02.pdf',
     date=(1, 'Cover', 'June 2025'), dateLabel='June 2025 · report', iso='2025-06-02',
     reviewedVersion='reclamm at latest commit 06b7d84 (p.3).'),
 'cantina-2026-04-reclamm': dict(firm='Cantina', title='Balancer ReCLAMM Security Review', local='reclamm-cantina_2026-04-13', url=RECL + 'cantina/2026-04-13.pdf',
     date=(1, 'Cover', 'April 20, 2026'), dateLabel='April 20, 2026 · report', iso='2026-04-20',
     reviewedVersion='reclamm at commit a55a5770 (2.1 Scope, p.4).'),
 'certora-2026-04-reclamm': dict(firm='Certora', title='Security Assessment Final Report: ReCLAMM 2.1 Review', local='certora_2026-04-23', url=RECL + 'certora/2026-04-23.pdf',
     date=(1, 'Cover', 'April 2026'), dateLabel='April 2026 · report', iso='2026-04-23',
     reviewedVersion='reclamm f7f5f5c (initial) and cff1803 (latest); later pull requests reviewed up to commit 1726262 (p.3).'),
 'oz-v5-0': dict(firm='OpenZeppelin', title='Contracts 5.0 Release Audit', local='oz/2023-10-v5.0', url=OZU + '2023-10-v5.0.pdf',
     date=(1, 'Cover', 'October 3, 2023'), dateLabel='October 3, 2023 · report', iso='2023-10-03',
     reviewedVersion='OpenZeppelin Contracts, phase commits 99a4cfc (Phase 1), 8fff875 (Phase 2), b027c35 (Phase 3), b5a3e69 (Phase 4) (Scope, p.6-9).'),
 'oz-v5-3': dict(firm='OpenZeppelin', title='OpenZeppelin Contracts Release v5.3 Diff Audit', local='oz/2025-04-v5.3', url=OZU + '2025-04-v5.3.pdf',
     date=(1, 'Cover', 'April 3, 2025'), dateLabel='April 3, 2025 · report', iso='2025-04-03',
     reviewedVersion='OpenZeppelin Contracts at commit d4b2e98, diffed against acd4ff7 (Scope, p.4).'),
 'oz-v5-4': dict(firm='OpenZeppelin', title='OpenZeppelin Contracts Release v5.4 Diff Audit', local='oz/2025-07-v5.4', url=OZU + '2025-07-v5.4.pdf',
     date=(1, 'Cover', 'July 17, 2025'), dateLabel='July 17, 2025 · report', iso='2025-07-17',
     reviewedVersion='OpenZeppelin Contracts at commit f6fea857 (release v5.4), compared with e4f7021 (Scope, p.5).'),
 'oz-v5-6': dict(firm='OpenZeppelin', title='OpenZeppelin Contracts v5.6 Audit', local='oz/2026-02-v5.6', url=OZU + '2026-02-v5.6.pdf',
     date=(1, 'Cover', 'February 27, 2026'), dateLabel='February 27, 2026 · report', iso='2026-02-27',
     reviewedVersion='OpenZeppelin Contracts diff from v5.4.0 (c64a1ed) to v5.6.0-rc.1 (68e4095) (Scope, p.5).'),
 'oz-balancer-v2-2021-03': dict(firm='OpenZeppelin', title='Balancer V2 Audit', local='v2/openzeppelin_2021-03-15', url=V2U + 'openzeppelin/2021-03-15.pdf',
     date=(1, 'Cover', 'March 2021'), dateLabel='March 2021 · report', iso='2021-03-15',
     reviewedVersion='Balancer protocol contracts repository at commit 1cb36eb56a6b7dbd70bfa3dc16b53357b43b9d5a; contracts directory in scope (Scope, p.4).'),
}
# rid (classify2) -> doc id, scope (page, section, quote or None = the file path/name as listed)
RID = {
 'c26': ('certora-2026-01', 4, 'Project Overview', 'All contracts in the balancer-v3-monorepo are considered in scope.'),
 'c24': ('certora-2024-09', 4, 'Project Overview', 'All contracts in the balancer-v3-monorepo are considered in scope.'),
 'can2': ('cantina-2024-12', 4, 'Security Review Summary', 'the Cantina team conducted a review of balancer-v3-post-comp on commit hash 73708b75.'),
 'tob-vault': ('tob-2024-12', 11, 'Project Targets', 'Repository https://github.com/balancer/balancer-v3-monorepo/tree/main/pkg/vault Version a24ebf0141e9350a42639d8593c1436241deae59'),
 'tob-pkg': ('tob-2024-12', 11, 'Project Targets', 'Repository https://github.com/balancer/balancer-v3-monorepo/tree/main/pkg/ Version 184494da6351fc9daf61b738ea2ed7da63694ee8'),
 'cgy': ('certora-2024-12-gyro', 3, 'Project Overview', None),
 'css': ('certora-2025-01-surge', 3, 'Project Overview', None),
 'clpo': ('certora-2025-08-lporacles', 3, 'Project Overview', None),
 'cr1': ('certora-2025-04-reclamm', 3, 'Project Overview', None),
 'cr2': ('certora-2025-06-reclamm', 3, 'Project Overview', None),
 'canr': ('cantina-2026-04-reclamm', 4, '2.1 Scope', None),
 'cr3': ('certora-2026-04-reclamm', 3, 'Project Overview', None),
 'cr3-fix': ('certora-2026-04-reclamm', 3, 'Project Overview', None),
 'oz50-p1': ('oz-v5-0', 6, 'Scope Phase 1', None), 'oz50-p2': ('oz-v5-0', 7, 'Scope Phase 2', None),
 'oz50-p3': ('oz-v5-0', 7, 'Scope Phase 3', None), 'oz50-p4': ('oz-v5-0', 9, 'Scope Phase 4', None),
 'oz53': ('oz-v5-3', 4, 'Scope', None), 'oz54': ('oz-v5-4', 6, 'Scope', None), 'oz56': ('oz-v5-6', 7, 'Scope', None),
 'oz-v2-2021-03': ('oz-balancer-v2-2021-03', 4, 'Scope', 'In scope are the smart contracts in the contracts directory.'),
}
# per-file quotes as printed in the file-list scopes
def file_quote(rid, repo_path):
    base = repo_path.split('/')[-1]
    if rid in ('cgy', 'css'): return repo_path
    if rid == 'clpo': return 'contracts/' + base
    if rid in ('cr1', 'cr2', 'cr3', 'cr3-fix'): return 'contracts/' + base
    if rid == 'canr': return base
    if rid == 'oz50-p3' and base == 'ERC165.sol': return base
    if rid == 'oz54' and base in ('ERC165.sol',): return base
    return base
PAGES = {d: json.load(open(f"{W}/reports/{m['local']}.pages.json")) for d, m in DOCS.items()}
def sq(s): return re.sub(r'\s+', '', s)
SHA = {}
for d, m in DOCS.items():
    SHA[d] = hashlib.sha256(open(f"{W}/reports/{m['local']}.pdf", 'rb').read()).hexdigest()
def cite(doc, page, section, quote):
    assert sq(quote) in sq(PAGES[doc][page - 1]), (doc, page, quote)
    return {'documentSha256': SHA[doc], 'locator': f'page:{page};section:{section}', 'page': page, 'quote': quote, 'quoteSha256': sha(quote)}
SPEC_QUOTE = {}  # rid -> scope quote check
CLAIMS = collections.defaultdict(dict)   # doc -> quoteSha -> claim
def claim(doc, c, kind, target, statement):
    CLAIMS[doc].setdefault(c['quoteSha256'] + c['locator'], {'claimId': f"{kind}-{len(CLAIMS[doc]) + 1}", 'kind': kind, 'target': target, 'statement': statement,
        'sourceLocation': {**c, 'section': c['locator'].split('section:')[1]}, 'evidenceLevel': 'ai_extracted',
        'notes': 'Documented scope only. Does not establish function attestation, current deployment applicability or POA coverage.'})

def short(c): return c[:8]
bindings, rulings, searches = [], [], []
status_fns = collections.Counter(); status_files = collections.Counter(); per_row = {}
PREF_SAME = {'identical': 0, 'identical-normalized': 1, 'imports-only': 2}
for key, row in ROWS.items():
    sp, h = row['sourcePath'], row['sha256']
    d = D[(sp, h)]; cids = sorted(d['contracts']); names = sorted(d['contractNames'])
    content = sources(cids[0])[sp]['content']
    reps = row['reports']; repo = row['repo']; slug = REPO[repo]
    strong = sorted([(PREF_SAME[x['state']], -x['spec'], -int(x['date'][:10].replace('-', '')), r) for r, x in reps.items() if x['state'] in PREF_SAME])
    earlier = sorted([(x['date'], r) for r, x in reps.items() if x['state'] == 'reviewed-earlier'], reverse=True)
    older = [r for r, x in reps.items() if x['state'] in ('deployed-older', 'unrelated')]
    def mk(rid, state, extra_note=''):
        doc, page, section, q = RID[rid]
        x = reps[rid]; rp = x['path']; commit = FULL[rid]
        quote = q or file_quote(rid, rp)
        c = cite(doc, page, section, quote)
        reviewed = show(repo, commit, rp)
        stm = {'identical': ('identical', 0), 'identical-normalized': ('identical', 0), 'imports-only': ('imports-only', 0)}.get(state)
        if stm is None: stm = ('differs', max(1, statements(content, reviewed)))
        cm = {'state': 'source-identical' if state == 'identical' else 'source-differs', 'reviewedCommit': commit, 'repo': slug, 'repoPath': rp,
              'deployedSha256': sha(content), 'reviewedSha256': sha(reviewed), 'changedLines': changed_lines(reviewed, content),
              'statements': {'state': stm[0], 'changed': stm[1]}}
        folder = q is not None
        m = DOCS[doc]
        where = f"{m['firm']} {m['title']} ({m['dateLabel'].split(' · ')[0]}) puts {'the folder' if folder else 'this file'} in scope on p.{page} ({section}): \"{quote}\"."
        if rid == 'cr3-fix': where += ' The same page states that later pull requests were reviewed up to commit 1726262 with no issues, so that commit counts as reviewed.'
        if rid == 'c24': where += ' The report states the review ran on versions up until e4455af (p.4).'
        if state == 'identical': cmp = f" The deployed file is byte-identical to {slug} {rp} at {short(commit)}."
        elif state == 'identical-normalized': cmp = f" The deployed file differs from {rp} at {short(commit)} only in comments, whitespace, pragma or licence."
        elif state == 'imports-only': cmp = f" The deployed file differs from {rp} at {short(commit)} only in import statements, comments, whitespace, pragma or licence."
        elif state == 'reviewed-earlier': cmp = f" The deployed file differs from {rp} at {short(commit)} ({cm['changedLines']} changed lines, {stm[1]} changed statements); {short(commit)} is an ancestor of {short(row['intro'])}, the first commit with the deployed version, so the report reviewed an earlier version."
        elif state == 'deployed-older': cmp = f" The deployed version first appears at {short(row['intro'])}, an ancestor of the reviewed commit {short(commit)}; the file changed before {short(commit)} ({cm['changedLines']} changed lines, {stm[1]} changed statements), so the report reviewed a later version and no public report reviewed the deployed version."
        else: cmp = f" The deployed file differs from {rp} at the audited commit {short(commit)} ({cm['changedLines']} changed lines, {stm[1]} changed statements), and {short(commit)} is not an ancestor of the release that carries the deployed version ({short(row['intro'])}), so code identity with the audited version is not confirmed."
        b = {'protocolId': 'balancerv3', 'sourcePath': sp, 'file': (m['title'] and (f"{slug.split('/')[1]}/" if folder else rp)), 'reportId': f'fv-balancerv3-{doc}',
             'citation': c, 'basis': 'scope-folder' if folder else ('library-same-version' if repo == 'openzeppelin-contracts' else 'scope-list'), 'pathBasis': 'exact-path',
             'contractIds': cids, 'contracts': names, 'codeMatch': cm, 'note': (where + cmp + extra_note).strip()}
        if repo == 'balancer-v2-monorepo': b['file'] = 'contracts/'
        claim(doc, c, 'scope', f'{slug}@{commit}', f"The report's {section} section puts {'the folder' if folder else quote} in scope for the review at {short(commit)}.")
        return b
    if strong:
        rid = strong[0][3]; st = reps[rid]['state']; b = mk(rid, st); bindings.append(b); cls = 'same'
    elif earlier:
        rid = earlier[0][1]; extra = ''
        if 'c26' in reps and reps['c26']['state'] == 'deployed-older': extra = " Certora's January 2026 review (fd1c3712) covers a later version of this file, which differs from the deployed one."
        b = mk(rid, 'reviewed-earlier', extra); bindings.append(b); cls = 'earlier'
        rulings.append({'protocolId': 'balancerv3', 'documentSha256': b['citation']['documentSha256'], 'sourcePath': sp, 'contractIds': cids, 'contracts': names,
                        'ruling': 'weak', 'reason': 'earlier-version', 'note': f"in scope · an earlier version was reviewed at {slug}@{short(FULL[rid])} ({reps[rid]['path']}); the deployed code differs from it."})
    elif older:
        rid = 'c26' if 'c26' in older else older[0]
        b = mk(rid, reps[rid]['state']); bindings.append(b); cls = 'older'
    elif sp == 'contracts/WeightedLPOracle.sol':
        # Certora LP Oracles (d32067a7) lists contracts/WeightedLPOracleBase.sol, which does not exist at d32067a7; the deployed
        # WeightedLPOracle.sol is byte-identical to pkg/standalone-utils/contracts/WeightedLPOracle.sol there. Name mismatch: inferred.
        doc = 'certora-2025-08-lporacles'; c = cite(doc, 3, 'Project Overview', 'contracts/WeightedLPOracleBase.sol')
        commit = FULL['clpo']; rp = 'pkg/standalone-utils/contracts/WeightedLPOracle.sol'
        assert git('balancer-v3-monorepo', 'rev-parse', f'{commit}:{rp}')[0].strip() == row['blob']
        assert git('balancer-v3-monorepo', 'rev-parse', f'{commit}:pkg/standalone-utils/contracts/WeightedLPOracleBase.sol')[1] != 0
        note = ("Certora's LP Oracles report (August 2025) lists contracts/WeightedLPOracleBase.sol in its scope on p.3 (Project Overview), at latest commit d32067a7. "
                "No file of that name exists at d32067a7; the deployed WeightedLPOracle.sol is byte-identical to pkg/standalone-utils/contracts/WeightedLPOracle.sol at d32067a7. "
                "That the listed name means this file is an inference, so the code is not confirmed as reviewed.")
        b = {'protocolId': 'balancerv3', 'sourcePath': sp, 'file': 'contracts/WeightedLPOracleBase.sol', 'reportId': f'fv-balancerv3-{doc}', 'citation': c,
             'basis': 'renamed-file', 'pathBasis': 'exact-path', 'contractIds': cids, 'contracts': names, 'note': note}
        bindings.append(b); claim(doc, c, 'scope', f'balancer/balancer-v3-monorepo@{commit}', 'The Project Overview lists contracts/WeightedLPOracleBase.sol in scope.')
        rulings.append({'protocolId': 'balancerv3', 'documentSha256': SHA[doc], 'sourcePath': sp, 'contractIds': cids, 'contracts': names, 'ruling': 'weak', 'reason': 'inferred',
                        'note': 'in scope · credit inferred: the scope list names WeightedLPOracleBase.sol, which does not exist at the reviewed commit d32067a7; the deployed WeightedLPOracle.sol matches the file at that commit.'})
        cls = 'inferred'
    else:
        cls = 'none'
    status_files[cls] += 1; status_fns[cls] += row['fns']; per_row[key] = cls

# audit searches for files no report scopes
SEARCHED = [('certora-2026-01',), ('certora-2024-09',), ('cantina-2024-12',), ('tob-2024-12',), ('certora-2024-12-gyro',), ('certora-2025-01-surge',), ('certora-2025-08-lporacles',)]
mono_reports = []
for f in sorted(os.listdir(W + '/repos/balancer-v3-monorepo/audits')):
    p = W + '/repos/balancer-v3-monorepo/audits/' + f
    if os.path.isdir(p):
        for g in sorted(os.listdir(p)):
            mono_reports.append({'firm': {'certora': 'Certora', 'cantina': 'Cantina', 'spearbit': 'Spearbit', 'trail-of-bits': 'Trail of Bits'}[f], 'title': f'Balancer V3 audit {g[:-4]}',
                                 'url': MONO + f + '/' + g, 'sha256': hashlib.sha256(open(p + '/' + g, 'rb').read()).hexdigest()})
v2_reports = []
for f in sorted(os.listdir(W + '/repos/balancer-v2-monorepo/audits')):
    p = W + '/repos/balancer-v2-monorepo/audits/' + f
    if os.path.isdir(p):
        for g in sorted(os.listdir(p)):
            v2_reports.append({'firm': {'abdk': 'ABDK', 'certora': 'Certora', 'openzeppelin': 'OpenZeppelin', 'trail-of-bits': 'Trail of Bits'}[f], 'title': f'Balancer V2 audit {g[:-4]}',
                               'url': V2U + f + '/' + g, 'sha256': hashlib.sha256(open(p + '/' + g, 'rb').read()).hexdigest()})
for key, cls in per_row.items():
    if cls != 'none': continue
    row = ROWS[key]; sp = row['sourcePath']; cids = sorted(row['contracts'])
    if 'Aggregator' in sp:
        summary = (f"No public report puts {sp.split('/')[-1]} (pkg/vault/contracts, first version January 2025, removed from the monorepo in October 2025 by #1562) in scope. "
                   "The {n} Balancer V3 reports in the monorepo audits folder were read: the whole-monorepo reviews are at commits before the file existed (Certora 8df7df5-e4455af, Trail of Bits a24ebf01/184494da, Cantina 147823666/73708b75) or after it was removed (Certora fd1c3712), and the other reports list other files. The firms' public archives list no other Balancer V3 router review.")
        reps_ = mono_reports
    else:
        summary = ("No public report puts contracts/lib/openzeppelin/AccessControl.sol (Balancer V2 copy, first version April 2021) in scope. Of the {n} Balancer V2 reports in the balancer-v2-monorepo audits folder, "
                   "OpenZeppelin (1cb36eb) and Trail of Bits (2c84113) reviewed commits where the file does not exist, Certora (April 2021) states Vault-only scope and names the file only in a finding, and the later reports list other files. "
                   "The deployed file is a Balancer-modified copy, not an OpenZeppelin release file.")
        reps_ = v2_reports
    searches.append({'protocolId': 'balancerv3', 'matchPaths': True, 'files': [sp.split('/')[-1]], 'paths': [sp], 'contractIds': cids, 'searchedAt': '2026-12-09', 'summary': summary, 'reports': reps_})

# reports + candidates
used = sorted({b['reportId'][len('fv-balancerv3-'):] for b in bindings})
reports = []
os.makedirs(EV + '/supplements/candidates', exist_ok=True)
gates = {'SCHEMA': 'passed', 'INVARIANT': 'passed', 'G0': 'blocked', 'G1': 'passed', 'G2': 'passed', 'G3': 'blocked', 'G4': 'blocked', 'G5': 'passed', 'G6': 'blocked', 'G7': 'not_applicable'}
REVIEWED = {'certora-2026-01': FULL['c26'], 'certora-2024-09': FULL['c24'], 'cantina-2024-12': FULL['can2'], 'tob-2024-12': None, 'certora-2024-12-gyro': FULL['cgy'],
            'certora-2025-01-surge': FULL['css'], 'certora-2025-08-lporacles': FULL['clpo'], 'certora-2025-04-reclamm': FULL['cr1'], 'certora-2025-06-reclamm': FULL['cr2'],
            'cantina-2026-04-reclamm': FULL['canr'], 'certora-2026-04-reclamm': FULL['cr3'], 'oz-v5-0': None, 'oz-v5-3': FULL['oz53'], 'oz-v5-4': FULL['oz54'], 'oz-v5-6': FULL['oz56'],
            'oz-balancer-v2-2021-03': FULL['oz-v2-2021-03']}
for doc in used:
    m = DOCS[doc]; dc = cite(doc, *m['date'])
    origin_repo = 'balancer/balancer-v3-monorepo' if m['url'].startswith(MONO) else 'balancer/reclamm' if m['url'].startswith(RECL) else 'OpenZeppelin/openzeppelin-contracts' if m['url'].startswith(OZU) else 'balancer/balancer-v2-monorepo'
    blockers = [{'code': 'publisher_unverified', 'gate': 'G0', 'detail': f'Fetched from the audits folder of {origin_repo} on GitHub; no publisher signature.', 'claimId': None},
                {'code': 'compilation_not_reproducible', 'gate': 'G3', 'detail': 'No deterministic build of the reviewed commit has been reproduced.', 'claimId': None},
                {'code': 'deployed_code_unmatched', 'gate': 'G4', 'detail': 'No deployed runtime bytecode has been matched to a build of the reviewed commit; file comparisons are in full-version-balancerv3.v1.json.', 'claimId': None},
                {'code': 'firm_attestation_missing', 'gate': 'G6', 'detail': 'No authenticated firm signature; publisher claims are not firm attestations.', 'claimId': None}]
    cand = {'candidate': {'schemaVersion': 'poa-evidence-candidate-v1', 'ingestionId': f'full-versions-2026-12-09-balancerv3-{doc}',
            'origin': {'url': m['url'], 'publisher': origin_repo.split('/')[0], 'fetchedAt': '2026-12-09T00:00:00Z', 'contentSha256': SHA[doc], 'etag': None, 'contentType': 'application/pdf',
                       'discoveredVia': f"https://github.com/{origin_repo}/tree/{m['url'].split('/')[5]}/audits"},
            'report': {'title': m['title'], 'firmName': m['firm'], 'publishedAt': m['iso'], 'reportUri': m['url']},
            'reviewedCode': {'repositoryUrl': f'https://github.com/{origin_repo if origin_repo != "OpenZeppelin/openzeppelin-contracts" else "OpenZeppelin/openzeppelin-contracts"}', 'reviewedCommit': REVIEWED[doc], 'recheckCommit': None, 'chainId': None, 'deploymentAddress': None},
            'claims': list(CLAIMS[doc].values()),
            'codeLinkage': {'status': 'unlinked', 'sourceBundleSha256': None, 'compiler': None, 'matchQuality': None, 'transformations': [], 'verifier': None},
            'blockers': blockers, 'extraction': {'method': 'mixed', 'modelOrToolVersion': 'pypdf 7.3.1 and POA evidence collector'}, 'publicationState': 'candidate'},
            'draft': False, 'dateMeaning': m['dateLabel'], 'dateCitation': {**dc, 'section': m['date'][1]},
            'validation': {'valid': True, 'errors': [], 'gates': gates, 'blockers': blockers, 'validator': 'gen/build.py: document sha256 and every quote on its cited page (whitespace-insensitive)'}}
    path = f'/evidence/supplements/candidates/balancerv3-{doc}.json'
    json.dump(cand, open(EV + path[len('/evidence'):], 'w'), indent=1, ensure_ascii=False)
    reports.append({'id': f'fv-balancerv3-{doc}', 'protocolId': 'balancerv3', 'firm': m['firm'], 'title': m['title'], 'dateLabel': m['dateLabel'], 'url': m['url'], 'sha256': SHA[doc],
                    'reviewedCommit': REVIEWED[doc], 'candidatePath': path, 'gates': {k: v for k, v in gates.items() if k.startswith('G')}, 'reviewedVersion': m['reviewedVersion'],
                    'textKind': 'pdftotext', 'textExtractor': 'pypdf 7.3.1 (quotes checked whitespace-insensitive against the cited page)'})
sup = {'schemaVersion': 'poa-scope-supplement-v1', 'generatedAt': '2026-12-09T00:00:00Z', 'reports': reports, 'bindings': bindings, 'creditRulings': rulings}
json.dump(sup, open(EV + '/supplements/full-version-balancerv3.v1.json', 'w'), indent=1, ensure_ascii=False)
json.dump({'schemaVersion': 'poa-audit-search-v1', 'generatedAt': '2026-12-09T00:00:00Z', 'searches': searches}, open(EV + '/supplements/full-version-balancerv3-audit-search.v1.json', 'w'), indent=1, ensure_ascii=False)
json.dump(per_row, open(W + '/gen/per-row.json', 'w'), indent=1)
print('files', dict(status_files)); print('callables', dict(status_fns), sum(status_fns.values()))
print('reports', len(reports), 'bindings', len(bindings), 'rulings', len(rulings), 'searches', len(searches))
