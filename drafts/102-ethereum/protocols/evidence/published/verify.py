"""Check deployment observations, audit checksums and joins."""
from collections import Counter
from pathlib import Path
import csv
import re

root = Path(__file__).resolve().parent


def rows(name):
    with (root / (name + ".csv")).open() as f:
        return list(csv.DictReader(f))


before = rows("../coverage/verification")
now = rows("verification")
docs = rows("reports")
doc_ids = {(r["queue"], r["documentSha256"]) for r in docs}
assert len(doc_ids) == len(docs) == 12
assert len(rows("report-excerpts")) == 1 and len(rows("excerpt-scope")) == 7
linked = Counter(r["queue"] for r in docs + rows("report-excerpts"))
assert set(linked) == {"64", "141", "273", "299", "312", "331"}
assert len(now) == 345 and [r["queue"] for r in now] == [r["queue"] for r in before]
assert Counter(r["evidenceGroup"] for r in now) == {"previous": 204, "review": 20, "unresolved": 121}
for p, n in zip(before, now):
    assert n["label"] == p["label"]
    assert n["evidenceGroup"] == ("review" if n["queue"] in linked else p["evidenceGroup"])
    assert int(n["reviewReferences"]) == linked[n["queue"]]
    assert n["fullDeploymentHistory"] == n["auditCoverage"] == "open"
refs = rows("review-scope")
assert len(refs) == 142
assert all((r["queue"], r["documentSha256"]) in doc_ids for r in refs)
expected = {r["printedChecksum"] for r in refs if r["checksumAlgorithm"] == "SHA-256"}
review_files = rows("review-files")
assert len(review_files) == 57
assert all((r["queue"], r["documentSha256"]) in doc_ids for r in review_files)
assert {r["fileSha256"] for r in review_files if r["relationship"] == "printed SHA-256 matched"} == expected
assert len(expected) == 3

contracts = {r["address"]: r for r in rows("contracts")}
assert len(contracts) == 69 and sum(r["provenance"] == "new rebuild" for r in contracts.values()) == 67
funcs = rows("functions")
assert len(funcs) == 2231 and len({tuple(r.values()) for r in funcs}) == len(funcs)
assert Counter(r["address"] for r in funcs) == {a:int(r["callableEntries"]) for a,r in contracts.items()}
assert all(re.fullmatch(r"0x[a-f0-9]{8}",r["selector"]) or r["signature"] in ("fallback()", "receive()") for r in funcs)
observations = {(r["address"],r["block"]):r["observedKeccak"] for r in rows("runtime-observations")}
for a,r in contracts.items():
    digest = r["runtimeKeccak"]
    block = r["creationBlock"]
    assert re.fullmatch(r"0x[a-f0-9]{64}", digest)
    assert observations[a,"26392435"] == observations[a,block] == digest
    assert observations[a,str(int(block)-1)] == "0x"
deployments = rows("deployments")
assert len({r["address"] for r in deployments}) == 73
assert {r["address"] for r in deployments if r["observation"] == "reproduced"} == set(contracts)
registry = rows("settler-registry")
assert len(registry) == 24
assert Counter(r["observation"] for r in registry) == {"provider agreement":15,"both reverted":8,"unavailable":1}
for t in registry:
    if t["runtimeKeccak"]:
        assert observations[t["target"],t["block"]] == t["runtimeKeccak"]
assert not rows("scope-comparison")
input_hashes = {r["sha256"] for r in rows("compiler-files")} | {r["fileSha256"] for r in review_files}
assert all(r["sha256"] in input_hashes and int(r["startLine"]) <= int(r["endLine"]) for r in rows("source-definitions"))
print("Verified 345 records, 69 matching runtimes, 2,231 callable entries and 12 audit reports")
