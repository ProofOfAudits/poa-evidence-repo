"""Check draft joins locally. Pass a build ID to print its callable definitions."""
import csv
import hashlib
import json
from pathlib import Path
import sys
from collections import defaultdict

here = Path(__file__).resolve().parent
root = here.parents[2]


def rows(name):
    with (here / (name + ".csv")).open() as f:
        return list(csv.DictReader(f))


def check():
    inventory = rows("inventory")
    assert [int(r["record"]) for r in inventory] == list(range(1, 576))
    assert [r["label"] for r in inventory if r["queue"]] == [
        r["Incident label"] for r in rows("../incidents")]
    addresses = {r["address"]: r for r in rows("contracts")}
    assert len(addresses) == len(rows("contracts"))
    groups = defaultdict(list)
    for r in rows("interfaces"):
        groups[r["interface"]].append([r[k] for k in ("signature", "selector", "mutability")])

    def interface(key, size):
        if not key:
            assert not size
            return
        entries = groups[key]
        assert len(entries) == int(size)
        raw = json.dumps(sorted(entries), separators=(",", ":")).encode()
        assert hashlib.sha256(raw).hexdigest()[:24] == key, (key, entries[:2])

    families = defaultdict(set)
    for a, r in addresses.items():
        assert len(a) == 42 and r["block"] == "26392435"
        assert len(r["runtimeKeccak"]) == 66 or r["runtimeKeccak"] == "0x"
        interface(r["directInterface"], r["signatures"])
        if r["directInterface"]:
            assert r["sourcifyRuntimeKeccak"] == r["runtimeKeccak"]
            assert r["sourcifyRuntimeMatch"] in ("exact_match", "match")
    for r in rows("registries"):
        a = r["address"]
        families[r["family"]].add(a)
        interface(r["projectInterface"], r["signatures"])
        h = addresses[a]["runtimeKeccak"]
        if r["artifactRuntimeKeccak"]:
            assert (h == r["artifactRuntimeKeccak"]) == (r["vsPinnedRuntime"] == "equal")
    for r in rows("routing"):
        word = r["agreedReturn"]
        assert len(word) == 66 and int(word, 16) < 2**160
        a = r["target"]
        assert a == ("0x" + word[-40:] if int(word, 16) else "")
        if a:
            families[r["family"]].add(a)
            assert a in addresses and len(r["targetRuntimeKeccak"]) == 66
            if r["block"] == "26392435":
                assert addresses[a]["runtimeKeccak"] == r["targetRuntimeKeccak"]
    assert set(addresses) == set.union(*families.values())
    for r in inventory:
        assert int(r["familyRegistryAddressesIncludingRoutes"]) == len(families[r["family"]])

    from datetime import datetime, timezone
    blocks = {}
    for r in rows("boundaries"):
        midnight = datetime.fromisoformat(r["date"]).replace(tzinfo=timezone.utc).timestamp()
        assert int(r["priorTime"]) < midnight <= int(r["nextTime"])
        anchor = next(t for t in inventory if t["queue"] == r["family"])
        assert anchor["date"] == r["date"] and anchor["label"] == r["anchorLabel"]
        blocks[r["family"]] = r["priorBlock"]
    expected = {(r["family"], r["address"]) for r in rows("registries")}
    artifacts = defaultdict(set)
    for r in rows("registries"):
        if r["artifactRuntimeKeccak"]:
            artifacts[r["address"]].add(r["artifactRuntimeKeccak"])
    for r in rows("historical"):
        a = r["address"]
        expected.remove((r["family"], a))
        assert blocks[r["family"]] == r["priorBlock"]
        x = r["priorRuntimeKeccak"]
        y = r["pinnedRuntimeKeccak"]
        assert y == addresses[a]["runtimeKeccak"]
        assert len(x) == 66 or x == "0x"
        if x == "0x":
            status = "absent at both" if y == "0x" else "absent earlier"
        elif y == "0x":
            status = "absent later"
        else:
            status = "same runtime" if x == y else "changed runtime"
        assert status == r["comparison"]
        if artifacts[a] and x != "0x":
            assert r["anyArtifactAtPriorBlock"] == ("equal" if x in artifacts[a] else "different")
    assert not expected

    directory = rows("directory")
    assert [(r["record"], r["label"]) for r in inventory] == [(r["record"], r["label"]) for r in directory]
    for lead in rows("audit-leads"):
        d = directory[int(lead["record"]) - 1]
        assert d["feedId"] == lead["feedId"] and d["label"] == lead["label"]
    from collections import Counter
    published = rows("../contest-files")
    matched = rows("contest-sources")
    assert len(published) == len(matched)
    freq = Counter(r["fileSha256"] for r in rows("contest-functions"))
    for lead, r in zip(published, matched):
        assert lead["Contest"] == r["contest"] and lead["Pinned source line"] == r["scopeLine"]
        assert lead["Published Solidity path"] == r["listedPath"]
        assert len(r["fileSha256"]) == 64 and r["parse"] == "parsed"
        assert freq[r["fileSha256"]] == int(r["functions"])
    hashes = {r["fileSha256"] for r in matched}
    assert not set(freq) - hashes
    for r in rows("contest-identical"):
        bundle = json.loads((root / r["bundlePath"]).read_text())
        assert r["address"].lower() == bundle["address"].lower()
        src = bundle["sources"][r["sourcePath"]]["content"]
        assert hashlib.sha256(src.encode()).hexdigest() == r["fileSha256"] in hashes
    documents = {r["SHA-256"]: r["Source"] for r in rows("../documents")}
    revisions = set()
    for r in rows("beanstalk-reports"):
        assert documents[r["sha256"]] == r["pdf"]
        revisions.add((r["sha256"], r["pdfPage"], r["revision"]))
    reviewed = set()
    for r in rows("beanstalk-files"):
        assert (r["reportSha256"], r["pdfPage"], r["revision"]) in revisions
        if r["basis"] == "unresolved":
            assert not r["fileSha256"] and not r["sourceUrl"]
        else:
            assert len(r["fileSha256"]) == 64 and r["revision"] in r["sourceUrl"]
            reviewed.add(r["fileSha256"])
    for r in rows("beanstalk-functions"):
        assert r["fileSha256"] in reviewed
    keys = ("build", "reportId", "evidencePath")
    reports = {tuple(r[k] for k in keys): r for r in rows("firms")}
    assert len(reports) == len(rows("firms"))
    for r in rows("scope"):
        assert tuple(r[k] for k in keys) in reports
    for path in {k[2] for k in reports}:
        data = json.loads((root / path).read_text())
        for report in data["reports"]:
            record = reports[data.get("id", report.get("protocolId")), report["id"], path]
            assert record["firm"] == report["firm"] and record["sha256"] == report["sha256"]
        del data
    builds = rows("versions")
    assert {r["build"] for r in builds} == {b for r in inventory for b in r["relatedBuilds"].split()}
    contracts = rows("build-contracts")
    for r in builds:
        d = json.loads((root / r["catalogPath"]).read_text())
        cc = {c["contractId"]: c for c in contracts if c["build"] == d["id"]}
        assert len(cc) == len(d["contracts"]) == int(r["contracts"])
        assert len(d["functions"]) == int(r["functions"])
        functions = defaultdict(list)
        for f in d["functions"]:
            functions[f["contractId"]].append([f[k] or "" for k in ("signature", "selector", "mutability")])
        for c in d["contracts"]:
            entry = cc[c["id"]]
            assert c["address"] == entry["address"]
            assert (c.get("runtimeHash") or "") == entry["runtimeKeccak"]
            interface(entry["interface"], entry["signatures"])
            assert sorted(functions[c["id"]]) == groups[entry["interface"]]
        del d
    review = rows("review-345")
    assert len(review) == 345
    assert [(r["queue"], r["label"]) for r in review] == [
        (r["Queue"], r["Label"]) for r in rows("../continuation/remaining")]
    for r in review:
        associated = [b for b in builds if b["family"] == r["family"]]
        assert r["relatedBuilds"].split() == [b["build"] for b in associated]
        assert int(r["relatedCallableRows"]) == sum(int(b["functions"]) for b in associated)
    slot = {}
    known = defaultdict(list)
    for c in contracts:
        known[c["address"].lower(), c["runtimeKeccak"]].append(c["build"] + "/" + c["contractId"])
    for r in rows("implementation-slots"):
        word = r["storageWord"]
        assert len(word) == 66 and int(word, 16) < 2**160
        target = r["target"]
        assert target == ("0x" + word[-40:] if int(word, 16) else "")
        assert r["matchingBuildContracts"].split() == known[target, r["runtimeKeccak"]]
        if target:
            assert len(r["runtimeKeccak"]) == 66
        slot[r["family"], r["address"], r["block"]] = target or "zero"
    for r in rows("implementation-history"):
        family, a = r["family"], r["address"]
        assert blocks[family] == r["priorBlock"]
        assert r["earlierSlot"] == slot.get((family, a, blocks[family]), "no runtime")
        assert r["laterSlot"] == slot.get((family, a, "26392435"), "no runtime")
    print("Checked", len(inventory), "records,", len(addresses), "addresses,", len(builds), "builds and", len(reports), "report references")


def definitions(build):
    path = next(r["catalogPath"] for r in rows("versions") if r["build"] == build)
    d = json.loads((root / path).read_text())
    by_id = {c["id"]: c for c in d["contracts"]}
    out = csv.writer(sys.stdout)
    out.writerow("address contractId signature selector source contract start end directNodeReportReferences".split())
    for f in d["functions"]:
        node = f.get("nodeId")
        n = d["nodes"].get(node, {})
        refs = sorted({b["reportId"] for b in d["bindings"].get(node, [])})
        out.writerow([by_id[f["contractId"]]["address"], f["contractId"], f["signature"],
                      f["selector"], n.get("sourcePath"), n.get("contract"),
                      n.get("startLine"), n.get("endLine"), " ".join(refs)])


if __name__ == "__main__":
    if len(sys.argv) == 1:
        check()
    else:
        definitions(sys.argv[1])
