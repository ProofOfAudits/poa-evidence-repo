"""Verify joins between review evidence and sampled Ethereum deployments."""
from collections import Counter
from pathlib import Path
import csv
import re

root = Path(__file__).resolve().parent


def table(name):
    with (root / (name+".csv")).open() as f:
        return list(csv.DictReader(f))


reports = table("reports")
docs = {(r["queue"], r["documentSha256"]) for r in reports}
assert len(reports) == 12 and len({r["queue"] for r in reports}) == 4
assert {r["organization"] for r in reports} == {r["name"] for r in table("organizations")}
assert all(len(r["documentSha256"]) == 64 and r["source"].startswith("https://") for r in reports)
assert len(table("new-files")) == 14
for r in table("new-files") + table("new-scope"):
    assert (r["queue"], r["documentSha256"]) in docs

contracts = {r["address"]: r for r in table("contracts")}
assert len(contracts) == 9
assert sum(r["catalogStatus"] == "new rebuild" for r in contracts.values()) == 7
calls = table("functions")
assert len(calls) == 115
assert Counter(r["address"] for r in calls) == {a: int(r["callableEntries"]) for a,r in contracts.items()}
assert all(re.fullmatch("0x[a-f0-9]{64}",r["runtimeKeccak"]) for r in contracts.values())
for r in table("report-date-code"):
    assert (r["queue"], r["documentSha256"]) in docs
    assert contracts[r["address"]]["runtimeKeccak"] == r["runtimeKeccak"]

samples = table("aco-slot-samples")
assert len(samples) == 84 and len({r["implementation"] for r in samples}) == 5
assert all(contracts[r["implementation"]]["runtimeKeccak"] == r["runtimeKeccak"] for r in samples)
by_block = {r["block"]:r for r in samples}
transition = table("aco-transitions")
assert len(transition) == 4
for r in transition:
    assert int(r["laterBlock"]) == int(r["earlierBlock"])+1
    assert by_block[r["earlierBlock"]]["implementation"] == r["earlierTarget"]
    assert by_block[r["laterBlock"]]["implementation"] == r["laterTarget"]
    assert r["earlierTarget"] != r["laterTarget"]

matches = table("scope-file-matches")
assert len(matches) == 21 and len({r["queue"] for r in matches}) == 3
assert all(r["compilerRole"] == "compiler input file" and len(r["fileSha256"]) == 64 for r in matches)
before = table("../associations/status")
now = table("verification")
assert len(now) == 345
assert [r["queue"] for r in now] == [r["queue"] for r in before]
assert Counter(r["evidenceGroup"] for r in now) == {"previous":204,"review":14,"unresolved":127}
for old,row in zip(before,now):
    q = row["queue"]
    assert row["label"] == old["label"]
    assert row["evidenceGroup"] == ("review" if q in {r["queue"] for r in reports} else old["evidenceGroup"])
    assert row["auditCoverage"] == row["fullDeploymentHistory"] == "open"
print("Verified 345 records, nine Ethereum deployments, four Auctus transitions and 12 review links")
