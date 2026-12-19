"""Validate saved joins and recorded comparisons offline."""
import csv
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parent


def rows(name):
    with (root / (name + ".csv")).open(encoding="utf-8", newline="") as f:
        header, *data = csv.reader(f)
    assert all(len(row) == len(header) for row in data)
    return data


status = rows("status")
old = rows("../versions/progress")
assert [r[:3] for r in status] == [r[:3] for r in old]
assert len({r[0] for r in status}) == 345
builds = {r[0]: r for r in rows("builds")}
calls = rows("calls")
assert len(builds) == len(rows("builds")) == 257
assert len(calls) == 6139 and len(set(map(tuple, calls))) == len(calls)
assert Counter(t[0] for t in calls) == Counter({a: int(b[13]) for a, b in builds.items()})
for b in builds.values():
    assert b[9] == "0x" and b[4] == b[5] == b[10] == b[11] and len(b[4]) == 66
assert sum(b[6] == "exact" for b in builds.values()) == 77
links, roles, reports, leads = map(rows, ["links", "roles", "reports", "leads"])
assert len(roles) == 43 and len(reports) == 16
assert {t[1] for t in links} == set(builds) | {t[3] for t in roles}
assert all(t[0] in {s[0] for s in status} for t in links + roles + reports + leads)
for t in roles:
    assert t[5] in ("0x", t[6]) and t[7] == "zero at both"
    if t[3] in builds:
        assert builds[t[3]][11] == t[6]
for s, prev in zip(status, old):
    q = s[0]
    addresses = {t[1] for t in links if t[0] == q and t[1] in builds}
    firms = sorted({t[1] for t in reports + leads if t[0] == q})
    refs = sum(t[0] == q for t in roles)
    group = "prior" if prev[-1] == "open" else "additional" if firms or refs else "unresolved"
    assert s[3] == group and s[8:] == [" | ".join(firms), "open"]
    assert list(map(int, s[4:8])) == [
        len(addresses), sum(int(builds[a][13]) for a in addresses),
        refs, sum(t[0] == q for t in reports)]
assert Counter(s[3] for s in status) == dict(prior=195, additional=9, unresolved=141)
files, wise, bt, targets = map(rows, ["files", "wise", "bt", "report-files"])
assert len(rows("hats")) == 39
assert len(wise) == 44 and len(bt) == 67 and len(targets) == 227
assert {t[1] for t in targets} <= {t[7] for t in reports}
assert {t[1] for t in wise} == {t[3] for t in leads if t[0] == "216"}
for t in bt:
    addresses = {r[3] for r in roles if r[0] == "127"}
    matches = {a for a, _, h in files if a in addresses and h == t[3]}
    assert matches == set(filter(None, t[4].split(" | ")))
for name, hashes in [
    ("definitions", {t[2] for t in files}),
    ("hats-definitions", {t[3] for t in rows("hats")}),
    ("wise-definitions", {t[2] for t in wise}),
    ("report-definitions", {t[3] for t in bt} | {t[5] for t in targets}),
]:
    assert all(len(h) == 64 for h in hashes)
    for t in rows(name):
        assert t[0] in hashes and 0 < int(t[-2]) <= int(t[-1])
print("345 records reconciled, 257 recorded runtime matches, 6139 callable entries")
