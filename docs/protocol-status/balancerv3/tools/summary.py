import json, hashlib, os
W='/projects/sandbox/work/balancerv3'
sha=lambda s: hashlib.sha256(s.encode()).hexdigest()
pages=json.load(open(f'{W}/reports/certora_2026-01-26.pages.json'))
doc='7162787cea1047a98264217eac8c4463a1899ae3a64c49365146c4d027beca03'
url='https://raw.githubusercontent.com/balancer/balancer-v3-monorepo/2b9ce4b1b8ad49eafcad8d136f0872ea7c7d5d53/audits/certora/2026-01-26.pdf'
commit='fd1c3712d8681e35caaf8a2691ca36d351c436ea'
def cite(page, quote, section):
    assert quote in ' '.join(pages[page-1].split()), (page, quote)
    return {'documentSha256': doc, 'locator': f'page:{page};section:{section}', 'page': page, 'quote': quote, 'quoteSha256': sha(quote), 'section': section}
date=cite(4,'December 1st 2025 to January 26th 2026','Project Overview')
gates={'SCHEMA':'passed','INVARIANT':'passed','G0':'blocked','G1':'passed','G2':'passed','G3':'blocked','G4':'blocked','G5':'passed','G6':'blocked','G7':'not_applicable'}
blockers=[
 {'code':'publisher_unverified','gate':'G0','detail':'Fetched from the audits/certora folder of balancer/balancer-v3-monorepo at commit 2b9ce4b1; no publisher signature.','claimId':None},
 {'code':'compilation_not_reproducible','gate':'G3','detail':'No deterministic build of the reviewed commit has been reproduced.','claimId':None},
 {'code':'deployed_code_unmatched','gate':'G4','detail':'No deployed runtime bytecode has been matched to a build of the reviewed commit; file comparisons are in full-version-balancerv3.v1.json.','claimId':None},
 {'code':'firm_attestation_missing','gate':'G6','detail':'No authenticated firm signature; publisher claims are not firm attestations.','claimId':None}]
cand={'schemaVersion':'poa-evidence-candidate-v1','ingestionId':'full-versions-2026-12-09-balancerv3-certora-2026-01',
 'origin':{'url':url,'publisher':'Balancer','fetchedAt':'2026-12-09T00:00:00Z','contentSha256':doc,'etag':None,'contentType':'application/pdf','discoveredVia':'https://github.com/balancer/balancer-v3-monorepo/tree/2b9ce4b1b8ad49eafcad8d136f0872ea7c7d5d53/audits/certora'},
 'report':{'title':'Balancer V3 Security Assessment Final Report','firmName':'Certora','publishedAt':'2026-01-26','reportUri':url},
 'reviewedCode':{'repositoryUrl':'https://github.com/balancer/balancer-v3-monorepo','reviewedCommit':commit,'recheckCommit':None,'chainId':None,'deploymentAddress':None},
 'claims':[{'claimId':'scope-monorepo','kind':'reviewed_revision','target':f'balancer/balancer-v3-monorepo@{commit}',
   'statement':'The Project Scope table lists balancer-v3-monorepo at latest commit fd1c3712d8681e35caaf8a2691ca36d351c436ea (printed across three lines) plus PRs 1601 and 1607, and the Project Overview states that all contracts in the monorepo are in scope.',
   'sourceLocation':cite(4,'All contracts in the balancer-v3-monorepo are considered in scope.','Project Overview'),'evidenceLevel':'ai_extracted','notes':'Documented scope only. Does not establish function attestation, current deployment applicability or POA coverage.'}],
 'codeLinkage':{'status':'unlinked','sourceBundleSha256':None,'compiler':None,'matchQuality':None,'transformations':[],'verifier':None},
 'blockers':blockers,'extraction':{'method':'mixed','modelOrToolVersion':'pypdf 7.3.1 and POA evidence collector'},'publicationState':'candidate'}
h=sha(json.dumps(cand,sort_keys=True))[:16]
name=f'balancerv3-certora-2026-01-{h}.json'
env={'candidate':cand,'draft':False,'dateMeaning':'January 26, 2026 · end of the review period','dateCitation':date,
 'validation':{'valid':True,'errors':[],'gates':gates,'blockers':blockers,'validator':'gen/summary.py: document sha256 and every quote on its cited page'}}
summary={'id':'balancerv3','title':'Balancer V3 Security Assessment Final Report','firm':'Certora','date':'2026-01-26','dateLabel':'January 26, 2026 · end of the review period','dateCitation':date,'url':url,'sha256':doc,'reviewedCommit':commit,'scopeFiles':[],'scopeCitations':{},'gates':gates,'candidateUrl':f'/evidence/catalog/reports/{name}'}
for base in [f'{W}/web/products/proofofaudits/frontend/public/evidence/catalog/reports', f'{W}/ev/data/catalog/reports']:
    for f in os.listdir(base):
        if f.startswith('balancerv3-certora-2026-01-'): os.remove(os.path.join(base,f))
    json.dump(env,open(f'{base}/{name}','w'),indent=1,ensure_ascii=False)
    json.dump(summary,open(f'{base}/balancerv3-certora-2026-01.summary.json','w'),indent=2,ensure_ascii=False)
print(name)
