"""Verify the saved Ethereum history tables without network access."""
from collections import Counter, defaultdict
from pathlib import Path
import csv

here = Path(__file__).resolve().parent


def rows(table):
    with (here / (table + ".csv")).open(encoding="utf-8", newline="") as f:
        hdr, *data = csv.reader(f)
    assert all(len(x) == len(hdr) for x in data), table
    return data


def keyed(table):
    items = rows(table)
    result = {x[0]: x for x in items}
    assert len(result) == len(items)
    return result


builds = keyed("builds")
calls = rows("calls")
good = {a for a, b in builds.items() if b[4] == b[5]}
assert len(builds) == 809 and len(good) == 799
assert all((r[7] == "matched") == (a in good) for a, r in builds.items())
assert sum(builds[a][6] == "none" for a in good) == 256
assert len(good | set(keyed("../replay/builds")) | set(keyed("../versions/rebuilds"))) == 1081
assert len(calls) == 21466 and len(set(map(tuple, calls))) == len(calls)
assert Counter(t[0] for t in calls) == Counter({a: int(builds[a][8]) for a in good})
assert all((len(t[2]) == 10 or t[1] in ("receive()", "fallback()")) for t in calls)
files = rows("files")
assert {t[0] for t in files} == good
hashes = {t[2] for t in files} | {t[4] for t in rows("revisions")}
assert all(len(h) == 64 for h in hashes)
for t in rows("definitions"):
    assert t[0] in hashes and 0 < int(t[-2]) <= int(t[-1])
for a, path, h, table, ref, other, url in rows("identical"):
    assert [a, path, h, "target"] in files
    assert table == "source-rechecks"
    assert any(t[1] == ref and t[4] == other and t[7] == url and t[8] == h
               for t in rows("../source-rechecks"))

runtime = keyed("runtime")
assert set(runtime) == set(builds)
observed = defaultdict(dict)


def record(a, block, value):
    if value:
        assert observed[a].setdefault(block, value) == value


for a, r in runtime.items():
    assert r[1] == builds[a][9]
    assert r[2] == "0x" and r[4] == r[6] == builds[a][4]
    record(a, r[1], r[4])
    record(a, "26392435", r[6])
    for n in (2, 4, 6):
        assert bool(r[n]) == bool(r[n+1])
for q, a, h, x, _, y, _ in rows("../versions/adapter-code"):
    record(a, h, x)
    record(a, "26392435", y)
for r in rows("../versions/deployments"):
    record(r[4], r[5], r[6])
    record(r[4], "26392435", r[8])
for r in rows("../versions/events"):
    record(r[4], r[1], r[5])
for r in rows("../versions/changes"):
    record(r[2], r[1], r[3])
    record(r[6], r[5], r[7])

series = defaultdict(dict)
for proxy, block, word, target, origin, digest, source, hit in rows("slots"):
    assert len(word) == 66 and origin
    assert target == ("0x" + word[-40:] if int(word, 16) else "")
    assert block not in series[proxy]
    series[proxy][block] = target
    assert bool(digest) == bool(source)
    record(target, block, digest)
    assert bool(hit) == (target in good and builds[target][4] == digest)
assert len(series) == 346 and all(len(h) >= 3 for h in series.values())
by_queue = defaultdict(set)
for q, a, h, t, rh, _ in rows("../versions/implementations"):
    assert series[a][h] == t
    by_queue[q].add(a)
    record(t, h, rh)
changes = []
for proxy, samples in sorted(series.items()):
    hs = sorted(samples, key=int)
    for l, r in zip(hs, hs[1:]):
        if samples[l] != samples[r]:
            changes.append([proxy, l, samples[l], r, samples[r],
                            "adjacent" if int(l) + 1 == int(r) else "interval"])
assert rows("changes") == changes and len(changes) == 196

papers = rows("reports")
reports = {(t[0], t[1]) for t in papers}
assert len(papers) == len(reports) == 33 and len({t[7] for t in papers}) == 31
assert all(len(t[7]) == 64 and t[8].startswith("https://") for t in papers)
assert all(tuple(t[:2]) in reports for t in rows("references"))
assert all(t[0] in {r[1] for r in papers} for t in rows("revisions"))
addresses = rows("report-addresses")
assert len({r[3] for r in addresses}) == 76
for q, doc, pg, a, h, v, src, pin, src2, hit in addresses:
    assert (q, doc) in reports and doc != "4416" and v == pin and v != "0x" and src and src2
    record(a, h, v)
    record(a, "26392435", pin)
    assert bool(hit) == (a in good and builds[a][4] == pin)
assert all(builds[a][4] in observed[a].values() for a in good)
status = keyed("status")
prior = keyed("../replay/status")
assert list(status) == list(prior) and len(status) == 345
links = rows("links")
assert {t[1] for t in links} == set(builds)
for q, a, h, basis, ref in links:
    assert q in status
    if basis.startswith("slot"):
        assert ref in by_queue[q] and series[ref][h] == a
    if h and basis != "slot target only":
        assert observed[a][h] == builds[a][4]
for q, r in status.items():
    assert r[:3] == prior[q][:3] and r[-1] == "open"
    aa = {t[1] for t in links if t[0] == q and t[1] in good}
    orgs = sorted({p[2] for p in papers if p[0] == q})
    assert r[10] == " | ".join(orgs)
    assert [int(v) for v in r[4:10]] == [
        len(aa), sum(int(builds[a][8]) for a in aa), len(aa), len(by_queue[q]),
        sum(len(series[a]) for a in by_queue[q]), sum(p[0] == q for p in papers)]
    assert (r[3] == "previous") == (prior[q][3] != "unresolved")
assert Counter(t[3] for t in status.values()) == dict(previous=204, review=5, unresolved=136)
print("Checked 345 records, 799 matching builds, 346 proxy histories and 31 review documents")
