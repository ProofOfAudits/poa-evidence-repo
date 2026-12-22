"""Worklist: every (group, sourcePath, contracts) of a Part 2 export of Euler, with each included source's basis,
shown commit and that commit's role in the commit-roles file. Flags the rule checks each row needs.

Usage: python3 worklist.py <part2 export.json> [group]
"""
import collections, json, sys
from eulib import role

exp = json.load(open(sys.argv[1]))
want = sys.argv[2] if len(sys.argv) > 2 else None
rows = collections.OrderedDict()
for f in exp["functions"]:
    if f["protocolId"] != "euler" or (want and f["group"] != want):
        continue
    k = (f["group"], f["sourcePath"])
    r = rows.setdefault(k, {"n": 0, "contracts": set(), "src": {}})
    r["n"] += 1
    r["contracts"].add(f["contractId"])
    for s in f["sources"]:
        if s.get("effect") not in (None, "included"):
            continue
        cmx = s.get("codeMatch") or {}
        c = cmx.get("reviewedCommit")
        ro = role(s["report"]["sha256"], c) if c else None
        key = (s["report"]["firm"], s["report"]["title"][:46], s["report"]["sha256"][:8], s["basis"], (s.get("weak") or {}).get("reason"),
               cmx.get("state"), (cmx.get("statements") or {}).get("state"), (c or "")[:8],
               (ro or {}).get("role"), (ro or {}).get("rule"), (s.get("citation") or {}).get("page"))
        r["src"][key] = 1
for (g, p), r in sorted(rows.items(), key=lambda x: (x[0][0], -x[1]["n"])):
    flags = []
    for k in r["src"]:
        if k[3] in ("finding", "finding-target"):
            flags.append("R3:finding")
        if k[7] and k[8] != "reviewed":
            flags.append(f"commit-{k[8]}")
        if k[9] in ("version-log-fixes", "fix-review") or "fix" in (k[9] or ""):
            flags.append("R5?")
    print(f"[{g}] {r['n']:4d} {p}  {sorted(r['contracts'])[:3]}{'...' if len(r['contracts'])>3 else ''}  {sorted(set(flags))}")
    for k in r["src"]:
        print("        ", k)
