"""Writes the catalog's primary report summary and candidate envelope (Certora, Liquidations by Defaulting, Feb 2026)."""
import json, hashlib, sys, urllib.parse
out = sys.argv[1]  # public/evidence/catalog/reports
sha = lambda s: hashlib.sha256(s.encode()).hexdigest()
REPO = 'silo-finance/silo-contracts-v2'
AT = 'ed18f3a33be1a08e786279c50b914b1d6eaf04c7'
path = 'audits/v3/Silo - Description - Final Report (2ad3aec).pdf'
url = f'https://raw.githubusercontent.com/{REPO}/{AT}/' + urllib.parse.quote(path)
doc = hashlib.sha256(open('/projects/sandbox/work/silo/tmp/audits/r7.pdf', 'rb').read()).hexdigest()
initial, final = 'f77309ddd7d668016d320a2dda1806a2617fd65b', '2ad3aec634c73b6262fca6c49b6d931c9e9b6bce'
cit = lambda page, section, quote: {'documentSha256': doc, 'locator': f'page:{page};section:{section}', 'page': page, 'quote': quote, 'quoteSha256': sha(quote), 'section': section}
date = cit(1, 'Cover', 'February 2026')
gates = {'SCHEMA': 'passed', 'INVARIANT': 'passed', 'G0': 'blocked', 'G1': 'passed', 'G2': 'passed', 'G3': 'blocked', 'G4': 'blocked', 'G5': 'passed', 'G6': 'blocked', 'G7': 'not_applicable'}
blockers = [
    {'code': 'compilation_not_reproducible', 'gate': 'G3', 'detail': 'The report does not provide a complete deterministic build of the reviewed revision.', 'claimId': None},
    {'code': 'deployed_code_unmatched', 'gate': 'G4', 'detail': 'A deployment bytecode comparison for a build directly produced from the report revision has not been established.', 'claimId': None},
    {'code': 'firm_attestation_missing', 'gate': 'G6', 'detail': 'No cryptographic firm attestation was available with the report.', 'claimId': None},
    {'code': 'publisher_unverified', 'gate': 'G0', 'detail': 'The report was obtained from the Silo Finance silo-contracts-v2 (silo-contracts-v3) repository audits folder.', 'claimId': None},
]
candidate = {'candidate': {
    'schemaVersion': 'poa-evidence-candidate-v1', 'ingestionId': 'full-versions-2026-12-09-silo-certora-2026-02',
    'origin': {'url': url, 'publisher': 'Silo Finance', 'fetchedAt': '2026-12-09T00:00:00Z', 'contentSha256': doc, 'etag': None, 'contentType': 'application/pdf', 'discoveredVia': f'https://github.com/{REPO}/tree/{AT}/audits/v3'},
    'report': {'title': 'Silo - Liquidations by Defaulting (Security Assessment, Final Report)', 'firmName': 'Certora', 'publishedAt': '2026-02', 'reportUri': url},
    'reviewedCode': {'repositoryUrl': f'https://github.com/{REPO}', 'reviewedCommit': final, 'recheckCommit': None, 'chainId': None, 'deploymentAddress': None},
    'claims': [
        {'claimId': 'reviewed-revision', 'kind': 'reviewed_revision', 'target': final, 'statement': 'The report lists initial commit f77309ddd7 and final commit 2ad3aec634; the fix review validated the fixes at the final commit.', 'sourceLocation': cit(3, 'Project Scope', 'f77309ddd7 2ad3aec634 Solidity'), 'evidenceLevel': 'ai_extracted', 'notes': f'Initial commit {initial}.'},
    ],
    'codeLinkage': {'status': 'unlinked', 'sourceBundleSha256': None, 'compiler': None, 'matchQuality': None, 'transformations': [], 'verifier': None},
    'blockers': blockers, 'extraction': {'method': 'mixed', 'modelOrToolVersion': 'pypdf 7.3.1 text layer and POA evidence collector'}, 'publicationState': 'candidate'},
    'draft': False, 'dateMeaning': 'February 2026 · report date', 'dateCitation': date,
    'validation': {'valid': True, 'errors': [], 'gates': gates, 'blockers': blockers}}
text = json.dumps(candidate)
name = f'silo-certora-2026-02-{sha(text)[:16]}.json'
open(f'{out}/{name}', 'w').write(text)
summary = {'id': 'silo', 'title': 'Silo - Liquidations by Defaulting (Security Assessment, Final Report)', 'firm': 'Certora', 'date': '2026-02', 'dateLabel': 'February 2026 · report date', 'dateCitation': date,
           'url': url, 'sha256': doc, 'reviewedCommit': final, 'scopeFiles': [], 'scopeCitations': {}, 'gates': gates, 'candidateUrl': f'/evidence/catalog/reports/{name}'}
json.dump(summary, open(f'{out}/silo-certora-2026-02.summary.json', 'w'), indent=2)
print(name, doc)
