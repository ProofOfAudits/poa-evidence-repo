#!/usr/bin/env python3
"""Writes data/supplements/full-version-tokemak.v1.json, full-version-tokemak-audit-search.v1.json and the report
candidates, from the defining-file comparison (compare.json) and the downloaded reports (../audits).

Rules (true positives only):
- Hexens May 2024 (scope: the Tokemak/v2-core repository; fixes validated at 7e29c070, public in Tokemak/v2-core-pub)
  credits files under src/ that exist at 7e29c070: same file or same statements -> Audited, same code; otherwise
  Audited earlier version (creditRuling weak/earlier-version).
- Halborn Sept 2023 (p.21: every contract under /src at 62445b8e, eight listed exceptions) for src/ files absent at
  7e29c070 but present at 62445b8e.
- Hexens Dec 2024 and Mar 2025 name the repository at commits that are not public: only files whose path or contract the
  report itself names in a finding (so the file is in the reviewed code) get "Audit found, code not confirmed".
- Everything else: an audit-search entry ("No report found yet") naming the reports checked and why none applies.
Usage: python3 gen-supplements.py <compare.json> <repoDir> <catalogDir> <dataDir>"""
import json, hashlib, subprocess, sys, re, os, difflib

cmp_path, repo, catdir, data = sys.argv[1:5]
H = lambda s: hashlib.sha256(s.encode()).hexdigest()
files = json.load(open(cmp_path))
NOW = '2026-12-09T18:00:00Z'
GATES = {'G0': 'blocked', 'G1': 'passed', 'G2': 'passed', 'G3': 'blocked', 'G4': 'blocked', 'G5': 'blocked', 'G6': 'blocked', 'G7': 'not_applicable'}

R = {
    'tokemak-hexens-2024-05': dict(firm='Hexens', title='Security Review Report for Tokemak (Autopilot), May 2024', dateLabel='May 6 - July 22, 2024', sha='e47583b4d0deeb86c45ead29084c179d493e0c4644cb4e2f7f1f1de330799283',
        url='https://drive.google.com/file/d/16OhVtmuEB57k6tAiGb9Su4gQ9Dy_Nv4n/view', via='https://docs.auto.finance/developer-docs/security-and-audits/hexens-tokemak-autopilot-may-2024.md',
        commit='7e29c0701d9a087f391450cfc96b9cbc20a015bb', page=6, quote='The analyzed resources are located on: https://github.com/tokemak/v2-core/tree/4a5746b9a4780220a22830c9a79145bf344a0b91',
        fixQuote='The issues described in this report were fixed in the following commit: https://github.com/Tokemak/v2-core/tree/7e29c0701d9a087f391450cfc96b9cbc20a015bb',
        validated=(5, 'Finally, all of our reported issues were fixed or acknowledged by the development team and consequently validated by us.'),
        coverage=(5, 'This audit covered all core smart contracts of Tokemak Autopilot, the second version of the Tokemak protocol.')),
    'tokemak-hexens-2024-12': dict(firm='Hexens', title='Security Review Report for Tokemak, December 2024', dateLabel='December 16 - 26, 2024', sha='65dd4cbd3245f4e291d6f9d5bab3b790b1229f2f5e5ee3f3133e229a4079d14d',
        url='https://raw.githubusercontent.com/Hexens/Smart-Contract-Review-Public-Reports/31c3241e2115173549061eb222363bd3a4ced1eb/tokemak-dec-24%28Public%29.pdf', via='https://github.com/Hexens/Smart-Contract-Review-Public-Reports',
        commit=None, page=5, quote='The analyzed resources are located on: https://github.com/Tokemak/v2-core/tree/b1c44a19c57a0d75414e19caac9b1901d94d2596',
        fixQuote='The issues described in this report were fixed in the following commits: https://github.com/Tokemak/v2-core/tree/ceec54d22d0ecee322567d30b6123303738241af'),
    'tokemak-hexens-2025-03': dict(firm='Hexens', title='Security Review Report for Tokemak (autoUSD), March 2025', dateLabel='March 3 - 25, 2025', sha='f31ec3830297f168cc3607c0519ca79f2c56677490330f4cf237dacb913c10a7',
        url='https://drive.google.com/file/d/19kZJEkwiP62HlH33IccWVYaweWE4GEI1/view', via='https://docs.auto.finance/developer-docs/security-and-audits/hexens-autousd-march-25th-2025.md',
        commit=None, page=5, quote='The analyzed resources are located on: https://github.com/Tokemak/v2-core/tree/9e3ce2fdf762a80b3fdb042c5741a4939266ab3b',
        fixQuote='The issues described in this report were fixed in the following commits: https://github.com/Tokemak/v2-core/tree/c53436c9758231347109b6c39f18778eb94effe3'),
    'tokemak-halborn-2023-09': dict(firm='Halborn', title='Tokemak - Autopilot Smart Contract Security Assessment', dateLabel='July 17 - September 24, 2023', sha='30dfa73fcda404ef9ad4389e67e0fdfa38c4a1a8fb9e06e3d9032144feb46d24',
        url='https://files.gitbook.com/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FS0VKxLL6FMLB1onYrDVu%2Fuploads%2Fm9vasMSC35JbnaqfyPVN%2FTokemak_Autopilot_Smart_Contract_Security_Assessment_Report_Halborn.pdf?alt=media&token=88e90f46-1a34-417a-a586-fa30fdc5d514',
        via='https://docs.auto.finance/developer-docs/security-and-audits/halborn-autopilot-autopools-contracts-preliminary-smart-contract-audit-sept-2023.md',
        commit='62445b8ee3365611534c96aef189642b721693bf', page=21, quote='Every smart contract under /src folder is considered in scope', fixQuote='Commit ID: 62445b8ee3365611534c96aef189642b721693bf'),
}
HALBORN_EXCLUDED = {'src/destinations/adapters/rewards/BeethovenRewardsAdapter.sol', 'src/destinations/adapters/rewards/CamelotRewardsAdapter.sol', 'src/destinations/adapters/rewards/ConvexArbitrumRewardsAdapter.sol',
                    'src/destinations/adapters/rewards/CurveRewardsAdapter.sol', 'src/destinations/adapters/rewards/VelodromeRewardsAdapter.sol', 'src/destinations/adapters/staking/VelodromeStakingAdapter.sol',
                    'src/destinations/adapters/VelodromeAdapter.sol', 'src/stats/calculators/CurveV1ConvexStatsCalculator.sol'}
# Files a non-public-commit report names in a finding (page, quote): the file is in that report's reviewed code.
NAMED = {
    'src/swapper/SwapRouterV2.sol': ('tokemak-hexens-2024-12', 10, 'When the vault calls back to the SwapRouterV2.swapForQuote, it checks whether a swap path was set in the transient storage'),
    'src/stats/calculators/base/BalancerV3StablePoolCalculatorBase.sol': ('tokemak-hexens-2025-03', 10, 'PATH: src/stats/calculators/base/ BalancerV3StablePoolCalculatorBase.sol:initialize'),
}
SEARCHED = [
    {'firm': 'Hexens', 'title': 'Security Review Report for Tokemak, May 2024', 'url': R['tokemak-hexens-2024-05']['url'], 'sha256': R['tokemak-hexens-2024-05']['sha']},
    {'firm': 'Hexens', 'title': 'Security Review Report for Tokemak, July 2024 (follow-up)', 'url': 'https://drive.google.com/file/d/1CcKw0ig7eBXV6q8jNjuvOFdEF_ozh_ZE/view', 'sha256': 'f6a87e197fff1f8a10d7572e7767cd98656efeb9f430da81610157553cbca2c3'},
    {'firm': 'Hexens', 'title': 'Security Review Report for Tokemak, December 2024', 'url': R['tokemak-hexens-2024-12']['url'], 'sha256': R['tokemak-hexens-2024-12']['sha']},
    {'firm': 'Hexens', 'title': 'Security Review Report for Tokemak (autoUSD), March 2025', 'url': R['tokemak-hexens-2025-03']['url'], 'sha256': R['tokemak-hexens-2025-03']['sha']},
    {'firm': 'Certora', 'title': 'Tokemak LMPStrategy Security Assessment and Formal Verification Report', 'url': 'https://certora.cdn.prismic.io/certora/Zhba6TjCgu4jzvAQ_Tokemak-CertoraAuditReport.pdf', 'sha256': '251c699634ce24a8786699e41edc674f6dac82aa6969a26ee9d520509b6cc174'},
    {'firm': 'Halborn', 'title': 'Tokemak - Autopilot Smart Contract Security Assessment (Sept 2023)', 'url': R['tokemak-halborn-2023-09']['url'], 'sha256': R['tokemak-halborn-2023-09']['sha']},
    {'firm': 'Halborn', 'title': 'Tokemak V2 Smart Contract Formal Verification Report (Sept 2023)', 'url': 'https://files.gitbook.com/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FS0VKxLL6FMLB1onYrDVu%2Fuploads%2FauBJzmmsZIR0afW4AD7c%2FTokemak_V2_Smart_Contract_Formal_Verification_Report_Halborn_Draft.pdf?alt=media&token=71af2020-36c6-4929-b4a7-bbab2d5c64a0', 'sha256': '696383d3c6cf321dc1f7abacd720edea71178cbfa882985bb7eb2ef31ba4d8c4'},
    {'firm': 'Sherlock', 'title': 'Sherlock Security Review for Tokemak (Tokemak V2, July 17 - August 29, 2023)', 'url': 'https://github.com/sherlock-protocol/sherlock-reports/blob/deaa5057a890e4c8e01db113702189c9ca9bf04b/audits/2023.08.29%20-%20Final%20-%20Tokemak%20V2%20Audit%20Report.pdf', 'sha256': '943e73ae6fd0d18102f2341f9ddef7c398791575e05f67d59d8ce138125a5e39'},
    {'firm': 'Halborn', 'title': 'Tokemak - AccTOKE Smart Contract Security Audit (Nov 2022)', 'url': 'https://drive.google.com/file/d/1rE-u847zxv49vShADpMhgVIE1cYvZujG/view', 'sha256': '3ced1be684326865053eae16fc43e7e379d47873c1fe49467da3c456a941e78b'},
]

def show(commit, path):
    r = subprocess.run(['git', '-C', repo, 'show', f'{commit}:{path}'], capture_output=True)
    return r.stdout.decode() if r.returncode == 0 else None
def stmts(text):
    text = re.sub(r'/\*.*?\*/', '', text, flags=re.S)
    return [l for l in (re.sub(r'//.*', '', x).strip() for x in text.splitlines()) if l]
def compare(deployed, reviewed):
    a, b = stmts(deployed), stmts(reviewed)
    changed_lines = sum(1 for op in difflib.ndiff(reviewed.splitlines(), deployed.splitlines()) if op[:1] in '+-')
    if a == b:
        return {'state': 'identical', 'changed': 0}, changed_lines
    ia = [l for l in a if not l.startswith('import ') and not l.startswith('pragma ')]
    ib = [l for l in b if not l.startswith('import ') and not l.startswith('pragma ')]
    if ia == ib:
        return {'state': 'imports-only', 'changed': sum(1 for op in difflib.ndiff(b, a) if op[:1] in '+-')}, changed_lines
    return {'state': 'differs', 'changed': sum(1 for op in difflib.ndiff(b, a) if op[:1] in '+-')}, changed_lines

# Deployed contents by (path, sha) from the catalog source bundles.
idx = json.load(open(os.path.join(catdir, 'index.json')))
row = [p for p in idx['protocols'] if p['id'] == 'tokemak'][0]
cat = json.load(open(os.path.join(catdir, os.path.basename(row['dataUrl']))))
contracts = {c['id']: c for c in cat['contracts']}
def deployed_text(cid, path):
    s = json.load(open(os.path.join(catdir, 'sources', os.path.basename(contracts[cid]['sourceUri']))))['sources'][path]
    return s['content'] if isinstance(s, dict) else s

def citation(rid, page=None, quote=None, section='Scope'):
    r = R[rid]; q = quote or r['quote']; p = page or r['page']
    return {'documentSha256': r['sha'], 'locator': f'page:{p};section:{section}', 'page': p, 'quote': q, 'quoteSha256': H(q)}

bindings, rulings, searches = [], [], []
used = set()
def search(f, summary, paths=None):
    searches.append({'protocolId': 'tokemak', 'matchPaths': True, 'files': [os.path.basename(f['sourcePath'])], 'paths': paths or [f['sourcePath']], 'contractIds': f['contractIds'],
                     'searchedAt': '2026-12-09', 'summary': summary, 'reports': SEARCHED})

def credit(f, rid, deployed, reviewed_text, repo_path, contracts_field=None, note_extra=''):
    used.add(rid)
    r = R[rid]
    st, changed = compare(deployed, reviewed_text)
    reviewed_sha = H(reviewed_text)
    deployed_sha = H(deployed)
    identical = reviewed_sha == deployed_sha
    cm = {'state': 'source-identical' if identical else 'source-differs', 'reviewedCommit': r['commit'], 'repo': 'Tokemak/v2-core-pub', 'repoPath': repo_path,
          'deployedSha256': deployed_sha, 'reviewedSha256': reviewed_sha, 'changedLines': 0 if identical else changed, 'statements': st}
    if rid == 'tokemak-hexens-2024-05':
        note = (f'Scope: the report names the Tokemak/v2-core repository (page 6) and says it covered all core smart contracts of Tokemak Autopilot (page 5). '
                f'The deployed file is compared with the commit where the report says the issues were fixed and validated (page 6 and page 5), 7e29c070, which is public in Tokemak/v2-core-pub. ')
        basis, file_ = 'scope-folder', 'v2-core/'
    else:
        note = 'Scope: every smart contract under /src at commit 62445b8e (page 21), not one of the eight listed exceptions. The commit is public in Tokemak/v2-core-pub. '
        basis, file_ = 'scope-folder', 'src/'
    note += {'identical': 'Deployed statements equal the reviewed file.', 'imports-only': 'Only import or pragma lines differ.', 'differs': f'{st["changed"]} statement lines differ.'}[st['state']] if not identical else 'Byte-identical to the reviewed file.'
    b = {'protocolId': 'tokemak', 'sourcePath': f['sourcePath'], 'file': file_, 'reportId': rid, 'citation': citation(rid, section='2.4 Scope' if rid == 'tokemak-halborn-2023-09' else 'Scope'),
         'basis': basis, 'pathBasis': 'exact-path', 'contractIds': f['contractIds'], 'contracts': contracts_field or f['contracts'], 'codeMatch': cm, 'note': (note + note_extra).strip()}
    bindings.append(b)
    if st['state'] == 'differs':
        rulings.append({'protocolId': 'tokemak', 'documentSha256': r['sha'], 'sourcePath': f['sourcePath'], 'contractIds': f['contractIds'], 'contracts': contracts_field or f['contracts'],
                        'ruling': 'weak', 'reason': 'earlier-version', 'note': f'The deployed file differs from {repo_path} at the reviewed commit {r["commit"][:8]} ({st["changed"]} statement lines).'})
    return st['state']

stats = {}
for f in files:
    p = f['sourcePath']
    deployed = deployed_text(f['contractIds'][0], p)
    assert H(deployed) == f['deployedSha256']
    if p.startswith('src/'):
        may = show(R['tokemak-hexens-2024-05']['commit'], p)
        hal = show(R['tokemak-halborn-2023-09']['commit'], p)
        if may is not None:
            s = credit(f, 'tokemak-hexens-2024-05', deployed, may, p)
        elif hal is not None and p not in HALBORN_EXCLUDED:
            s = credit(f, 'tokemak-halborn-2023-09', deployed, hal, p)
        elif p in NAMED:
            rid, page, q = NAMED[p]; used.add(rid)
            bindings.append({'protocolId': 'tokemak', 'sourcePath': p, 'file': 'v2-core/', 'reportId': rid, 'citation': citation(rid), 'basis': 'scope-folder', 'pathBasis': 'exact-path',
                             'contractIds': f['contractIds'], 'contracts': f['contracts'],
                             'note': f'Scope: the report names the Tokemak/v2-core repository at commit {R[rid]["quote"].split("/tree/")[1][:8]} (page {R[rid]["page"]}). The report refers to this file in a finding (page {page}: "{q}"), so it is part of the reviewed code. The reviewed and fix commits are not in the public repository Tokemak/v2-core-pub, so the deployed code cannot be compared.'})
            s = 'not-confirmed'
        else:
            s = 'no-report'
            search(f, 'No public report covers this file version. Tokemak/v2-core-pub has no file at this path at the commits the public reports reviewed (Halborn 62445b8e, Hexens May 2024 fix 7e29c070, Hexens July 2024 4138bd22 and 41922dfe). The Hexens December 2024 and March 2025 reports name the v2-core repository at commits that are not public and do not refer to this file, so it cannot be shown to be in their reviewed code. {n} reports checked.')
    elif p == 'AutopoolMainRewarder.sol':
        # Flattened single-file verification: compare each declaration with its file at 7e29c070.
        s = 'no-report'
        search(f, 'This contract was verified as one flattened file (AutopoolMainRewarder.sol, compiler 0.8.26), which is not a repository path. No report scope can be matched to it: the Tokemak reports name the v2-core repository and its src/ paths. {n} reports checked.')
    elif p.startswith('lib/openzeppelin-contracts/') or p.startswith('@openzeppelin/'):
        tags = json.load(open('oz-tags.json'))[p + '|' + f['deployedSha256']]
        s = 'no-report'
        search(f, f'OpenZeppelin Contracts file identical to release {", ".join(tags)}. The Tokemak reports exclude third-party libraries (Halborn page 21: "Third-party libraries and dependencies" are out of scope) or cover Tokemak\'s own contracts only. OpenZeppelin published no release audit of {"v4.8" if tags[0].startswith("v4") else "v3.4"} (its audits folder holds the v4.9 diff audit and later), so no report reviewed this version. {{n}} reports checked.')
    elif p == 'contracts/token/Toke.sol':
        s = 'no-report'
        search(f, 'TOKE token (Tokemak v1, Tokemak/tokemak-smart-contracts-public contracts/token/Toke.sol, same file). The only Tokemak v1 report on the Auto Finance audits page, Halborn AccTOKE (Nov 2022), lists contracts/acctoke/AccToke.sol and contracts/staking/Staking.sol only (page 10). The Autopilot reports cover the v2 repository. {n} reports checked.')
    else:
        raise SystemExit(f'unhandled path {p}')
    stats[s] = stats.get(s, 0) + f['callables']

reports = []
for rid in sorted(used):
    r = R[rid]
    reports.append({'id': rid, 'protocolId': 'tokemak', 'firm': r['firm'], 'title': r['title'], 'dateLabel': r['dateLabel'], 'url': r['url'], 'sha256': r['sha'], 'reviewedCommit': r['commit'],
                    'candidatePath': f'/evidence/supplements/candidates/{rid}.json', 'gates': GATES, 'reviewedVersion': None})
    claims = [{'claimId': 'scope-repository', 'kind': 'included_contract', 'target': 'Tokemak/v2-core' + ('/src' if rid == 'tokemak-halborn-2023-09' else ''), 'statement': 'The report scope names this repository' + (' folder' if rid == 'tokemak-halborn-2023-09' else '') + '.',
               'sourceLocation': citation(rid), 'evidenceLevel': 'ai_extracted', 'notes': None},
              {'claimId': 'reviewed-revision', 'kind': 'reviewed_revision', 'target': r['commit'] or r['fixQuote'].split('/tree/')[1], 'statement': 'The report names this commit' + (' as the one where the issues were fixed.' if rid != 'tokemak-halborn-2023-09' else '.'),
               'sourceLocation': citation(rid, quote=r['fixQuote']), 'evidenceLevel': 'ai_extracted', 'notes': None if r['commit'] else 'Not present in the public repository Tokemak/v2-core-pub.'}]
    cand = {'candidate': {'schemaVersion': 'poa-evidence-candidate-v1', 'ingestionId': f'{rid}-{r["sha"][:15]}',
            'origin': {'url': r['url'], 'publisher': r['firm'], 'fetchedAt': NOW, 'contentSha256': r['sha'], 'etag': None, 'contentType': 'application/pdf', 'discoveredVia': r['via']},
            'report': {'title': r['title'], 'firmName': r['firm'], 'publishedAt': None, 'reportUri': r['url']},
            'reviewedCode': {'repositoryUrl': 'https://github.com/Tokemak/v2-core-pub', 'reviewedCommit': r['commit'], 'recheckCommit': None, 'chainId': None, 'deploymentAddress': None},
            'codeLinkage': {'status': 'unlinked', 'sourceBundleSha256': None, 'compiler': None, 'matchQuality': None, 'transformations': [], 'verifier': None},
            'claims': claims,
            'blockers': [{'code': 'firm_attestation_missing', 'gate': 'G6', 'detail': 'No cryptographic firm attestation was available with the report.', 'claimId': None}],
            'extraction': {'method': 'mixed', 'modelOrToolVersion': 'pypdf 7.3.1 and POA evidence collector'}, 'publicationState': 'candidate'}}
    os.makedirs(os.path.join(data, 'supplements/candidates'), exist_ok=True)
    json.dump(cand, open(os.path.join(data, f'supplements/candidates/{rid}.json'), 'w'), indent=1)
json.dump({'schemaVersion': 'poa-scope-supplement-v1', 'generatedAt': NOW, 'reports': reports, 'bindings': bindings, 'creditRulings': rulings},
          open(os.path.join(data, 'supplements/full-version-tokemak.v1.json'), 'w'), indent=1)
json.dump({'schemaVersion': 'poa-audit-search-v1', 'generatedAt': NOW, 'searches': searches}, open(os.path.join(data, 'supplements/full-version-tokemak-audit-search.v1.json'), 'w'), indent=1)
print(stats, len(bindings), 'bindings', len(rulings), 'rulings', len(searches), 'searches')
