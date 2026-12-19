"""Check the frozen Ethereum evidence joins locally with Python 3."""
from pathlib import Path
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict

base = Path(__file__).resolve().parent


def rows(name):
    with (base / (name + ".csv")).open(encoding="utf-8", newline="") as file:
        header, *data = csv.reader(file)
    assert all(len(r) == len(header) for r in data), name
    return data


def usual(root):
    catalog = json.loads((root / "data/catalog/usual-usd0-b3fd827260a1d926.json").read_text())
    scope = json.loads((root / "data/supplements/full-version-usual-usd0.v1.json").read_text())
    contracts = {c["id"]: c for c in catalog["contracts"]}
    assert len(contracts) == 62 and len(catalog["functions"]) == 919
    result = []
    for f in catalog["functions"]:
        c = contracts[f["contractId"]]
        n = catalog["nodes"][f["nodeId"]]
        result.append(["284", str(catalog["snapshotBlock"]), c["id"], c["name"], c["address"],
                       c["storageAddress"], c["runtimeHash"], f["signature"], f["selector"] or "",
                       n["sourcePath"], str(n["startLine"]), str(n["endLine"])])
    reports = {r["id"]: r for r in scope["reports"]}
    references = []
    for b in scope["bindings"]:
        r = reports[b["reportId"]]
        references.append(["284", r["firm"], r["title"], r["reviewedCommit"] or "",
                           str(b["citation"]["page"]), b["file"], b["sourcePath"],
                           b["codeMatch"]["state"], " | ".join(b["contractIds"]), r["url"]])
    return result, references


def verify():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    assert usual(base.parents[4]) == (rows("usual-functions"), rows("usual-reports"))
    old = rows("../queue")
    pending = {r[0] for r in rows("../follow-up-queue") if r[2] == "0"}
    summary = rows("progress")
    assert len(old) == len(summary) == 345
    assert [r[:3] for r in old] == [r[:3] for r in summary]
    reports = rows("reports")
    docs = {r[7] for r in reports}
    assert len(docs) == 46 and len(reports) == 51
    assert len({r[0] for r in reports}) == 21
    for q, label, firm, target, pages, rev, scope, h, url in reports:
        assert q in pending and all((label, firm, target, pages, scope))
        assert re.fullmatch("[0-9a-f]{64}", h)
        assert re.match(r"https://raw.githubusercontent.com/[^/]+/[^/]+/[0-9a-f]{40}/", url)

    lists = rows("scope-lists")
    assert len(lists) == 99
    for h, page, path, algo, fingerprint in lists:
        assert h in docs and path.endswith(".sol")
        assert len(bytes.fromhex(fingerprint)) == {"SHA-256": 32, "SHA-1": 20, "": 0}[algo]
    for h, repo, rev, path, basis, locator, sha, url in rows("paths"):
        assert h in docs and len(rev) == 40
        assert rev in url and path.endswith(".sol")
        assert not sha or len(bytes.fromhex(sha)) == 32
    for h, page, path, algo, value, stage in rows("checksums"):
        assert h in docs and len(bytes.fromhex(value)) == {"MD5": 16, "SHA-256": 32}[algo]
    interfaces = defaultdict(list)
    for key, *entry in rows("functions"):
        interfaces[key].append(entry)
    for key, entries in interfaces.items():
        raw = json.dumps(sorted(entries), separators=(",", ":")).encode()
        assert hashlib.sha256(raw).hexdigest()[:24] == key
    registry = {r[0]: r for r in rows("registry")}
    assert len(registry) == len(rows("registry")) == 943
    for address, r in registry.items():
        assert r[2] in {"match", "exact_match"} and len(address) == 42
        assert int(r[8]) == len(interfaces[r[7]])

    def link(address, runtime, key):
        assert runtime == "0x" or re.fullmatch("0x[0-9a-f]{64}", runtime)
        if key:
            r = registry[address]
            assert (runtime, key) == (r[1], r[7])

    adapters = rows("adapter-code")
    prior = {(r[0], r[2], r[3], r[4], r[5]) for r in rows("../comparisons")}
    for q, a, b, x, k, y, j in adapters:
        assert (q, a, b, x, y) in prior
        link(a, x, k)
        link(a, y, j)
    states = rows("implementations")
    proxies = {r[1] for r in states}
    for q, a, b, target, runtime, key in states:
        link(target, runtime, key)
    changes = rows("changes")
    assert len(changes) == 30
    assert {r[0] for r in changes} == {r[1] for r in rows("../../implementation-history") if r[-1] == "different addresses"}
    for a, b, x, h, k, c, y, g, j in changes:
        assert int(b) + 1 == int(c) and x != y and a in proxies
        link(x, h, k)
        link(y, g, j)
    for a, block, index, tx, target, h, k in rows("events"):
        assert a in proxies and len(tx) == 66
        link(target, h, k)

    rebuilt = set()
    for a, compiler, local, onchain, replacements, status in rows("rebuilds"):
        assert a not in rebuilt and registry[a][6] == compiler
        assert local == onchain and len(bytes.fromhex(local)) == 32
        assert status == ("matches with replacements" if replacements else "exact")
        rebuilt.add(a)
    source = {r[2] for r in rows("sources")} | {r[6] for r in rows("paths") if r[6]}
    for r in rows("definitions"):
        assert r[0] in source and 0 < int(r[8]) <= int(r[9])
    for a, path, h, table, q, doc, original in rows("content-links"):
        assert a in registry and table in {"versions/paths", "review-files", "follow-up-files", "contest-paths"}
        assert any(h in r and doc in r and original in r for r in rows("../" + table))
    dep = rows("deployments")
    for q, doc, page, name, a, b, x, k, y, j, stage in dep:
        assert any(r[0] == q and r[7] == doc for r in reports)
        link(a, x, k)
        link(a, y, j)
    assert len({r[4] for r in dep}) == 37
    for r in summary:
        q = r[0]
        assert r[3] == ("171" if q in pending else "174")
        assert r[6] == " | ".join(sorted({t[2] for t in reports if t[0] == q}))
        direct = {t[4] for t in dep if t[0] == q}
        assert len(direct) == int(r[7])
        assert len(direct & rebuilt) == int(r[8])
        assert sum(int(registry[a][-1]) for a in direct & rebuilt) == int(r[9])
        assert len({t[1] for t in adapters if t[0] == q and t[6]}) == int(r[10])
        assert len({t[3] for t in states if t[0] == q and t[5]}) == int(r[11])
    assert Counter(r[-1] for r in summary) == {"open": 195, "no review or build linked": 150}
    print(f"Verified {len(summary)} rows, {len(registry)} registry matches and {len(rebuilt)} build comparisons")


if __name__ == "__main__":
    verify()
