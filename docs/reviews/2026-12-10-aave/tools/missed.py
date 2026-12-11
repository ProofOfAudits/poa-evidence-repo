"""Missed-report check: files of a protocol whose status is not same code, and which a held report of the protocol names on a
scope page without a binding of that report to the file. Usage: python3 missed.py <export.json> <pid>"""
import json, os, re, sys, collections
import apply as A
from g4lib import load, pages

B = json.load(open(sys.argv[1]))
pid = sys.argv[2]
FOUR = {"byte-match": "same", "same-code": "same", "not-compared": "nc", "inferred": "nc", "commit-not-public": "nc",
        "earlier-version": "ev", "no-report": "nr", "external": "x", "not-checked": "x"}
files = collections.defaultdict(lambda: [0, set()])
for f in B["focus"][pid]:
    g = FOUR[f["group"]]
    if g in ("ev", "nc", "nr"):
        files[f["sourcePath"]][0] += 1
        files[f["sourcePath"]][1].add(g)
bound = collections.defaultdict(set)
reps = {}
for fn in A.supp_files(pid):
    d = load(fn)
    for r in d.get("reports", []):
        if r.get("protocolId") in (pid, None):
            reps[r["sha256"]] = r
    for b in d["bindings"]:
        if b.get("protocolId") == pid and b.get("sourcePath"):
            bound[b["sourcePath"]].add(b["citation"]["documentSha256"])
SC = re.compile(r"(?i)\b(scope|in scope|files? in scope|contracts? assessed|audited files|coverage|programs)\b")
out = []
for sp, (n, gs) in sorted(files.items(), key=lambda x: -x[1][0]):
    name = os.path.basename(sp)
    for sha, r in reps.items():
        if sha in bound[sp]:
            continue
        pg = pages(sha)
        if not pg:
            continue
        for i, t in enumerate(pg[:15]):
            t = t if isinstance(t, str) else str(t)
            mm = re.search(r"(?<![A-Za-z0-9_])" + re.escape(name), t)
            j = mm.start() if mm else -1
            if j >= 0 and SC.search(t[max(0, j - 3000): j]):
                out.append({"sourcePath": sp, "functions": n, "status": sorted(gs), "report": r["id"], "firm": r.get("firm"), "page": i + 1,
                            "context": t[max(0, j - 160): j + 60].replace("\n", " ")})
                break
json.dump(out, open(f"missed-{pid}.json", "w"), indent=1)
print(len(files), "files not at same code;", len(out), "candidate report/file pairs")
for x in out:
    print(f"{x['functions']:5d} {x['status']} {x['sourcePath'][-55:]} | {x['firm']} {x['report']} p{x['page']} | {x['context'][-150:]}")
