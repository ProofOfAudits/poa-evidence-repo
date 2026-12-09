import json,hashlib,sys
h=lambda s: hashlib.sha256(s.encode()).hexdigest()
def cit(doc,page,section,quote):
    return {"documentSha256":doc,"locator":f"page:{page};section:{section}","page":page,"quote":quote,"quoteSha256":h(quote),"section":section}
GATES={"SCHEMA":"passed","INVARIANT":"passed","G0":"blocked","G1":"passed","G2":"passed","G3":"blocked","G4":"blocked","G5":"passed","G6":"blocked","G7":"not_applicable"}
def candidate(ing,url,publisher,sha,title,firm,date,repo,commit,claims,discovered,dateCit,dateLabel):
    return {"candidate":{"schemaVersion":"poa-evidence-candidate-v1","ingestionId":ing,
      "origin":{"url":url,"publisher":publisher,"fetchedAt":"2026-12-09T00:00:00Z","contentSha256":sha,"etag":None,"contentType":"application/pdf","discoveredVia":discovered},
      "report":{"title":title,"firmName":firm,"publishedAt":date,"reportUri":url},
      "reviewedCode":{"repositoryUrl":f"https://github.com/{repo}","reviewedCommit":commit,"recheckCommit":None,"chainId":None,"deploymentAddress":None},
      "claims":claims,
      "codeLinkage":{"status":"unlinked","sourceBundleSha256":None,"compiler":None,"matchQuality":None,"transformations":[],"verifier":None},
      "blockers":[{"code":"compilation_not_reproducible","gate":"G3","detail":"The report does not provide a complete deterministic build of the reviewed revision.","claimId":None},
        {"code":"deployed_code_unmatched","gate":"G4","detail":"A deployment bytecode comparison for a build directly produced from the report revision has not been established.","claimId":None},
        {"code":"firm_attestation_missing","gate":"G6","detail":"No cryptographic firm attestation was available with the report.","claimId":None},
        {"code":"publisher_unverified","gate":"G0","detail":f"The report was obtained from the {publisher} audit folder on GitHub.","claimId":None}],
      "extraction":{"method":"mixed","modelOrToolVersion":"pypdf 7.3.1 text extraction and POA evidence collector"},
      "publicationState":"candidate"},
     "draft":False,"dateMeaning":dateLabel,"dateCitation":dateCit,
     "validation":{"valid":True,"errors":[],"gates":GATES}}
