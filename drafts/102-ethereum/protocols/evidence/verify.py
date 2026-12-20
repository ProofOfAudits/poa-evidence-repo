"""Validate local records and source hashes. Run with Python 3 and assertions enabled."""
import csv
import hashlib
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

here = Path(__file__).resolve().parent
root = here.parents[3]


def rows(name):
    with (here / (name + ".csv")).open(encoding="utf-8", newline="") as f:
        header, *rest = csv.reader(f)
    assert all(len(row) == len(header) for row in rest), name
    return rest


def digest(value):
    return hashlib.sha256(value.encode()).hexdigest()


def check_queue():
    work = rows("queue")
    baseline = rows("../review-345")
    assert [t[:3] for t in work] == [t[:3] for t in baseline]
    assert len(set(t[0] for t in work)) == len(work) == 345
    assert Counter(t[3] for t in work) == {"266": 266, "79": 79}
    for result, original in zip(work, baseline):
        assert result[3] == ("79" if original[10] or original[12] else "266")
        assert result[4:7] == [original[j] for j in (7, 10, 12)]
    documents = {r[0]: r[1] for r in rows("documents")}
    expected = {(r[0], r[3], r[6]) for r in rows("../../report-leads") if r[0] in {t[0] for t in work}}
    assert set(documents) == {r[1] for r in expected}
    pages = {(r[0], r[1], r[2]) for r in rows("pages")}
    for q, label, firm, pp, scope, stage, h, u in rows("reviews"):
        assert (q, h, u) in expected and scope
        assert bool(firm) == (stage != "excluded lead")
        assert all((q, h, p) in pages for p in pp.split(","))
    for h, n, repo, sha, link in rows("references"):
        assert h in documents and len(sha) == 40 and repo in link and sha in link
    revisions = {(r[0], r[1], r[3], r[4]) for r in rows("revisions") if r[5] == "retrieved"}
    files = set()
    for r in rows("review-files"):
        assert (r[0], r[1], r[3], r[4]) in revisions
        if r[8]:
            assert len(r[8]) == 64 and r[4] in r[10]
            files.add(r[8])
    contests = {r[3] for r in rows("../../contests")}
    for r in rows("contest-paths"):
        assert r[0] in contests
        if r[5]:
            assert len(r[5]) == 64 and r[6].startswith("https://github.com/")
            files.add(r[5])
    for r in rows("definitions"):
        assert r[0] in files and 0 < int(r[-2]) <= int(r[-1])
    for h, build, address, path, evidence in rows("identical"):
        assert h in files
        bundle = json.loads((root / evidence).read_text())
        assert bundle["address"].lower() == address
        assert digest(bundle["sources"][path]["content"]) == h


def check_chain():
    groups = defaultdict(list)
    for key, *entry in rows("interfaces"):
        groups[key].append(entry)
    chain = rows("../../continuation/chain")
    assert len(chain) == len(rows("observations"))
    required = Counter()
    for r, original in zip(rows("observations"), sorted(chain, key=lambda t: int(t[0]))):
        assert r[:4] == [original[0], original[1], original[3], original[4].lower()]
        assert r[4:8] == original[7:11]
        if r[11]:
            assert r[8] in ("match", "exact_match") and r[8] == original[11]
            entries = sorted(groups[r[11]])
            assert len(entries) == int(r[12])
            assert digest(json.dumps(entries, separators=(",", ":")))[:24] == r[11]
        for block, code in [(r[4], r[5]), ("26392435", r[6])]:
            if code != "0x":
                for slot in ("implementation", "beacon"):
                    required[r[0], r[3], block, slot] += 1
    for q, a, block, slot, word, target, runtime in rows("slots"):
        required[q, a, block, slot] -= 1
        assert len(word) == 66 and int(word, 16) < 2**160
        assert target == ("0x" + word[-40:] if int(word, 16) else "")
        assert len(runtime) == (66 if target else 0)
    assert not any(required.values())
    blocks = {}
    for q, date, b, h, t, hh, tt in rows("boundaries"):
        midnight = datetime.fromisoformat(date).replace(tzinfo=timezone.utc).timestamp()
        assert int(t) < midnight <= int(tt) and len(h) == len(hh) == 66
        blocks[q] = b
    counts = Counter()
    for q, label, a, b, x, y, state, old, new, link in rows("comparisons"):
        counts[q] += 1
        assert blocks[q] == b and len(a) == 42
        assert all(len(v) == 66 or v == "0x" for v in [x, y])
        if x == "0x":
            expected = "absent at both" if y == "0x" else "catalog only"
        elif y == "0x":
            expected = "date only"
        else:
            expected = "same runtime" if x == y else "different runtime"
        assert state == expected
    for r in rows("adapters"):
        assert int(r[5]) == counts[r[0]]
    before, after, pinned, example = rows("parity-blocks")
    assert int(before[0]) + 1 == int(after[0]) and before[1] == after[2]
    assert before[4] == after[4] == pinned[4] != example[4]
    assert before[5] != example[5] and after[5] == pinned[5] == "0x"


def check_catalog():
    checks = rows("source-rechecks")
    direct = defaultdict(list)
    totals = {(r[0], r[1]): tuple(map(int, r[2:])) for r in rows("bundle-checks")}
    for row in rows("direct-functions"):
        direct[row[0], row[1]].append(row)
    valid = {(r[0], r[1]) for r in checks if r[-1] == "agrees"}
    assert set(direct) <= valid == set(totals)
    for version in rows("../versions"):
        pid = version[1]
        subset = [r for r in checks if r[0] == pid]
        if not subset:
            continue
        doc = json.loads((root / f"data/supplements/full-version-{pid}.v1.json").read_text())
        reports = {r["id"]: r for r in doc["reports"]}
        catalog_path = root / version[-1]
        build = json.loads(catalog_path.read_text())
        functions = {f["id"]: f for f in build["functions"]}
        sources = defaultdict(set)
        for c in build["contracts"]:
            src = catalog_path.parent / "sources" / Path(c["sourceUri"]).name
            for path, record in json.loads(src.read_text())["sources"].items():
                if isinstance(record.get("content"), str):
                    sources[path, digest(record["content"])].add(c["id"])
        for _, ix, rid, firm, path, deployed, reviewed, url, observed, result in subset:
            b = doc["bindings"][int(ix)]
            assert b["reportId"] == rid and b["sourcePath"] == path and firm == reports[rid]["firm"]
            cm = b["codeMatch"]
            assert cm["state"] == "source-identical"
            assert cm["deployedSha256"] == deployed == reviewed == cm["reviewedSha256"]
            if result != "agrees":
                assert not observed and not url
                continue
            assert observed == reviewed and cm["reviewedCommit"] in url
            ids = sources[path, deployed]
            if b.get("contractIds"):
                ids = ids.intersection(b["contractIds"])
            assert ids and totals[pid, ix] == (len(ids), len(direct[pid, ix]))
            for row in direct[pid, ix]:
                f = functions[row[3]]
                assert f["contractId"] == row[2] in ids and f["signature"] == row[4]
                assert f["nodeId"] == row[6]
                node = build["nodes"][row[6]]
                assert node["sourcePath"] == path
                if b.get("contracts"):
                    assert node["contract"] in b["contracts"]
        del build
    print(f"Checked 345 records, {len(valid)} rehashed references and {sum(map(len, direct.values()))} direct joins")


def check_follow_up():
    pending = {r[0]: r[1] for r in rows("queue") if not any(r[5:8])}
    ledger = rows("follow-up-queue")
    assert len(ledger) == len(pending) == 182
    assert {r[0]: r[1] for r in ledger} == pending
    reports = rows("follow-up")
    docs = {r[7]: r for r in reports}
    assert len(docs) == 15 and len(reports) == 16
    for q, label, count, firms, status in ledger:
        linked = [r for r in reports if r[0] == q]
        assert len(linked) == int(count)
        assert firms == " | ".join(sorted({r[2] for r in linked}))
    assert sum(r[2] == "0" for r in ledger) == 171
    for q, label, firm, target, pages, rev, scope, h, url in reports:
        assert pending[q] == label and all((firm, target, pages, rev, scope))
        assert len(bytes.fromhex(h)) == 32 and url.startswith("https://")
    appendix = rows("nmt-appendix")
    assert len(appendix) == 12
    for path, sha in appendix:
        assert len(bytes.fromhex(sha)) == 20
        assert all(path.split("contracts/")[1] in r[6] for r in reports if r[0] in {"81", "94"})
    files = rows("follow-up-files")
    hashes = {r[6] for r in files}
    assert len(hashes) == len(files) == 188
    for q, doc, repo, rev, path, blob, h, url, relation in files:
        assert docs[doc][0] == q and rev[:7] in docs[doc][5]
        assert url == f"https://raw.githubusercontent.com/{repo}/{rev}/{path}"
        assert len(bytes.fromhex(blob)) == len(bytes.fromhex(rev)) == 20
        assert len(bytes.fromhex(h)) == 32
        if q == "105":
            assert path.startswith("contracts/")
            assert not path.startswith(("contracts/distributor/", "contracts/staking/"))
        if q == "256":
            assert h == "2dddedbe2f1d32dfa691f53bceeeffb23b2947703a8b89d17117b19ddb81af0d"
    definitions = rows("follow-up-definitions")
    assert len(definitions) == 1480
    for r in definitions:
        assert r[0] in hashes and 0 < int(r[-2]) <= int(r[-1])
    supplement = json.loads((root / "data/supplements/full-version-compound.v1.json").read_text())
    sources = {r[1]: r for r in rows("source-rechecks") if r[0] == "compound" and r[-1] == "not fetched"}
    phases = rows("compound-phases")
    assert len(phases) == len(sources) == 11 and set(sources) == {r[0] for r in phases}
    for i, report, h, page, context, phase, scope, path, rev, url, observed, bundle, result in phases:
        binding = supplement["bindings"][int(i)]
        assert binding["reportId"] == report == sources[i][2]
        assert any(r["id"] == report and r["sha256"] == h for r in supplement["reports"])
        assert binding["codeMatch"]["repoPath"] == path
        assert int(page) == binding["citation"]["page"] and binding["citation"]["locator"].endswith(phase)
        assert url == f"https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/{rev}/{path}"
        assert bundle == sources[i][5] and observed != bundle and result == "different"


if __name__ == "__main__":
    check_follow_up()
    check_queue()
    check_chain()
    check_catalog()
