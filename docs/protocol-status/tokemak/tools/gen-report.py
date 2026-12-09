#!/usr/bin/env python3
"""Writes the Tokemak catalog report summary and candidate (Halborn, Sept 2023) into <data>/catalog/reports/.
Usage: python3 gen-report.py <dataDir>"""
import hashlib, json, os, sys

data = sys.argv[1]
SHA = '30dfa73fcda404ef9ad4389e67e0fdfa38c4a1a8fb9e06e3d9032144feb46d24'
URL = 'https://files.gitbook.com/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FS0VKxLL6FMLB1onYrDVu%2Fuploads%2Fm9vasMSC35JbnaqfyPVN%2FTokemak_Autopilot_Smart_Contract_Security_Assessment_Report_Halborn.pdf?alt=media&token=88e90f46-1a34-417a-a586-fa30fdc5d514'
COMMIT = '62445b8ee3365611534c96aef189642b721693bf'
h = lambda s: hashlib.sha256(s.encode()).hexdigest()
date_q = 'Date of Engagement: July 17th, 2023 - September 24th, 2023'
date_citation = {'documentSha256': SHA, 'locator': 'page:1;section:Cover', 'page': 1, 'quote': date_q, 'quoteSha256': h(date_q), 'section': 'Cover'}
commit_q = 'Commit ID: 62445b8ee3365611534c96aef189642b721693bf'
blockers = [
    {'code': 'compilation_not_reproducible', 'gate': 'G3', 'detail': 'The report does not provide a complete deterministic build of the reviewed revision.', 'claimId': None},
    {'code': 'deployed_code_unmatched', 'gate': 'G4', 'detail': 'A deployment bytecode comparison for a build directly produced from the report revision has not been established.', 'claimId': None},
    {'code': 'firm_attestation_missing', 'gate': 'G6', 'detail': 'No cryptographic firm attestation was available with the report.', 'claimId': None},
    {'code': 'publisher_unverified', 'gate': 'G0', 'detail': 'The report was obtained from the Auto Finance (Tokemak) documentation "Security and Audits" page.', 'claimId': None},
]
gates = {'SCHEMA': 'passed', 'INVARIANT': 'passed', 'G0': 'blocked', 'G1': 'passed', 'G2': 'passed', 'G3': 'blocked', 'G4': 'blocked', 'G5': 'passed', 'G6': 'blocked', 'G7': 'not_applicable'}
candidate = {
    'candidate': {
        'schemaVersion': 'poa-evidence-candidate-v1', 'ingestionId': 'full-versions-2026-12-09-tokemak-halborn',
        'origin': {'url': URL, 'publisher': 'Auto Finance (Tokemak)', 'fetchedAt': '2026-12-09T00:00:00Z', 'contentSha256': SHA, 'etag': None, 'contentType': 'application/pdf',
                   'discoveredVia': 'https://docs.auto.finance/developer-docs/security-and-audits/halborn-autopilot-autopools-contracts-preliminary-smart-contract-audit-sept-2023.md'},
        'report': {'title': 'Tokemak - Autopilot Smart Contract Security Assessment', 'firmName': 'Halborn', 'publishedAt': '2023-09-24', 'reportUri': URL},
        'reviewedCode': {'repositoryUrl': 'https://github.com/Tokemak/v2-core-pub', 'reviewedCommit': COMMIT, 'recheckCommit': None, 'chainId': None, 'deploymentAddress': None},
        'claims': [{'claimId': 'reviewed-revision', 'kind': 'reviewed_revision', 'target': COMMIT,
                    'statement': 'The report lists this commit of the repository v2-core-audit-2023-07-14 and puts every smart contract under /src in scope, with eight listed exceptions.',
                    'sourceLocation': {'documentSha256': SHA, 'locator': 'page:21;section:2.4 Scope', 'page': 21, 'quote': commit_q, 'quoteSha256': h(commit_q), 'section': '2.4 Scope'},
                    'evidenceLevel': 'ai_extracted', 'notes': 'The commit exists in the public repository Tokemak/v2-core-pub (2023-07-14).'}],
        'codeLinkage': {'status': 'unlinked', 'sourceBundleSha256': None, 'compiler': None, 'matchQuality': None, 'transformations': [], 'verifier': None},
        'blockers': blockers, 'extraction': {'method': 'mixed', 'modelOrToolVersion': 'pypdf 7.3.1 and POA evidence collector'}, 'publicationState': 'candidate',
    },
    'draft': False, 'dateMeaning': 'July 17 - September 24, 2023 \u00b7 engagement dates', 'dateCitation': date_citation,
    'validation': {'valid': True, 'errors': [], 'gates': gates, 'blockers': blockers},
}
os.makedirs(os.path.join(data, 'catalog/reports'), exist_ok=True)
body = json.dumps(candidate, indent=2).encode()
name = f'tokemak-halborn-2023-09-{hashlib.sha256(body).hexdigest()[:16]}.json'
open(os.path.join(data, 'catalog/reports', name), 'wb').write(body)
summary = {'id': 'tokemak', 'title': 'Tokemak - Autopilot Smart Contract Security Assessment', 'firm': 'Halborn', 'date': '2023-09-24',
           'dateLabel': 'July 17 - September 24, 2023 \u00b7 engagement dates', 'dateCitation': date_citation, 'url': URL, 'sha256': SHA,
           'reviewedCommit': COMMIT, 'scopeFiles': [], 'scopeCitations': {}, 'gates': {k: v for k, v in gates.items()}, 'candidateUrl': '/evidence/catalog/reports/' + name}
open(os.path.join(data, 'catalog/reports/tokemak-halborn-2023-09.summary.json'), 'w').write(json.dumps(summary, indent=2) + '\n')
print(name)
