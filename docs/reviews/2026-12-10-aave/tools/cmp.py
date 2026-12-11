"""Compare two site exports: per-protocol group counts, per-function diff CSV, other protocols' status-map hashes."""
import json, sys, csv, collections

A = json.load(open(sys.argv[1]))
B = json.load(open(sys.argv[2]))
out_csv = sys.argv[3] if len(sys.argv) > 3 else None
log = json.load(open("apply-log.json"))
rule_of = collections.defaultdict(set)
for x in log:
    for cid in (x["contractIds"] or [None]):
        rule_of[(x["protocolId"], x["sourcePath"], cid)].add(str(x["rule"]))
        rule_of[(x["protocolId"], x["sourcePath"], None)].add(str(x["rule"]))

focus = set(A["focus"])
others_diff = [p for p in A["hashes"] if p not in focus and A["hashes"][p] != B["hashes"].get(p)]
print("protocols outside the group with a changed status map:", others_diff or "none", "| compared:", len([p for p in A["hashes"] if p not in focus]))
sa = {s["id"]: s["groups"] for s in A["sums"]}
sb = {s["id"]: s["groups"] for s in B["sums"]}
rows = []
G = ["same", "earlier-version", "not-confirmed", "no-report", "not-checked"]
FOUR = {"byte-match": "same", "same-code": "same", "not-compared": "not-confirmed", "inferred": "not-confirmed", "commit-not-public": "not-confirmed",
        "earlier-version": "earlier-version", "no-report": "no-report", "external": "external", "not-checked": "not-checked"}
for X in (A, B):
    for p in X["focus"]:
        for f in X["focus"][p]:
            f["four"] = FOUR[f["group"]]
print("| Protocol | functions | same code | earlier version | code not confirmed | no report | not checked |")
print("|---|---|---|---|---|---|---|")
for p in A["focus"]:
    fa = {f["id"]: f for f in A["focus"][p]}
    fb = {f["id"]: f for f in B["focus"][p]}
    ch = [i for i in fa if fa[i]["group"] != fb[i]["group"]]
    for i in ch:
        f = fa[i]
        r = rule_of.get((p, f["sourcePath"], f["contractId"])) or rule_of.get((p, f["sourcePath"], None)) or {"?"}
        rows.append([p, f["contractId"], f["signature"] or f["id"], f["sourcePath"], fa[i]["group"], fb[i]["group"], "+".join(sorted(r))])
    ga, gb = sa.get(p, {}), sb.get(p, {})
    if ch or ga != gb:
        cnt = lambda g: [sum(1 for f in g.values() if f["four"] == k) for k in G]
        a, b = cnt(fa), cnt(fb)
        cell = lambda k: f"{a[k]} -> {b[k]}" if a[k] != b[k] else f"{a[k]}"
        print(f"| {p} | {len(fa)} | " + " | ".join(cell(k) for k in range(5)) + " |")
    else:
        print(f"| {p} | {len(fa)} | unchanged | | | | {sum(1 for f in fa.values() if f['group']=='not-checked')} not checked |")
if out_csv:
    with open(out_csv, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["protocolId", "contractId", "function", "sourcePath", "old", "new", "rule"])
        w.writerows(sorted(rows))
print(len(rows), "functions changed")
nc = {p: sum(1 for f in B["focus"][p] if f["group"] == "not-checked") for p in B["focus"]}
print("not-checked after:", {p: n for p, n in nc.items() if n} or "0 for all")
