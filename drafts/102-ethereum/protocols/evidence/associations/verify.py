"""Check audit associations and refined Ethereum implementation intervals."""
from collections import Counter
import csv
from pathlib import Path

here = Path(__file__).resolve().parent


def rows(name):
    with (here / (name + ".csv")).open() as f:
        return list(csv.DictReader(f))


reports = rows("reports")
registry = {r["firmId"]: r for r in rows("firms")}
inventory = {r["queue"] for r in rows("../../inventory")}
report_ids = {r["queue"] for r in reports}
assert len(registry) == len(reports) == 5
assert report_ids <= inventory
for report in reports:
    firm = registry[report["firmId"]]
    assert report["firm"] == firm["displayName"]
    assert report["documentSha256"] == firm["documentSha256"]
    assert len(report["documentSha256"]) == 64 and report["url"].startswith("https://")
assert sum(r["identitySource"] == "new draft firm" for r in registry.values()) == 2

scope = rows("scope")
assert Counter(r["queue"] for r in scope) == {"116": 7, "213": 12, "265": 16, "329": 8}
printed = {(r["queue"], r["path"]): r["printedSha256"] for r in scope}
matches = rows("revision-matches")
assert len(matches) == 7
for row in matches:
    assert printed[row["queue"], row["reportPath"]] == row["printedSha256"]
    assert row["matchingCommit"] in row["source"]

before = rows("../history/status")
after = rows("status")
assert len(after) == 345
assert [r["queue"] for r in before] == [r["queue"] for r in after]
for old, new in zip(before, after):
    assert new["label"] == old["label"]
    assert new["deploymentScopeMatch"] == new["fullHistory"] == "open"
    assert new["evidenceGroup"] == ("review" if old["queue"] in report_ids else old["group"])
assert Counter(r["evidenceGroup"] for r in after) == {"previous": 204, "review": 10, "unresolved": 131}

prior = {(r["proxy"], r["earlierBlock"], r["laterBlock"]) for r in rows("../history/changes")
         if r["resolution"] == "interval" and r["earlierTarget"] and r["laterTarget"]}
initial = {(r["proxy"], r["block"]): r["target"] for r in rows("../history/slots")}
initial.update({(r["proxy"], r["block"]): r["target"] for r in rows("slot-reads")})
confirmed = {(r["proxy"], r["block"]): r["target"] for r in rows("confirmed-endpoints")}
now = rows("upgrade-bounds")
assert len(now) == len(prior) == 72
for r in now:
    assert (r["proxy"], r["originalEarlierBlock"], r["originalLaterBlock"]) in prior
    lo, hi = int(r["earlierBlock"]), int(r["laterBlock"])
    assert int(r["originalEarlierBlock"]) <= lo < hi <= int(r["originalLaterBlock"])
    assert (r["resolution"] == "adjacent") == (hi - lo == 1)
    assert r["earlierTarget"] != r["laterTarget"]
    both = True
    for side in ("earlier", "later"):
        key = (r["proxy"], r[side + "Block"])
        assert initial[key] == r[side + "Target"]
        both &= confirmed.get(key) == r[side + "Target"]
    assert both == (r["twoProviderConfirmation"] == "yes")
print(f"Verified 345 queue links, five reviews and {len(now)} implementation intervals")

contracts = {r["address"]: r for r in rows("contracts")}
assert len(contracts) == 4
assert {r["queue"] for r in contracts.values()} <= report_ids
assert Counter(r["address"] for r in rows("functions")) == {
    a: int(t["callableEntries"]) for a, t in contracts.items()}
assert all(r["twoProviderConfirmation"] == "yes" and r["resolution"] == "adjacent" for r in now)

organizations = {r["organizationId"]: r for r in rows("organization-index")}
engagements = rows("protocol-audits")
assert len(organizations) == 77
assert len(engagements) == len({tuple(r.values()) for r in engagements}) == 746
assert len({r["queue"] for r in engagements}) == 167
assert {r["organizationId"] for r in engagements} == set(organizations)
assert all(r["queue"] in inventory and r["relation"] for r in engagements)
assert all(any(a["queue"] == r["queue"] and a["organizationId"] == r["firmId"]
               and a["documentSha256"] == r["documentSha256"] for a in engagements)
           for r in reports)
