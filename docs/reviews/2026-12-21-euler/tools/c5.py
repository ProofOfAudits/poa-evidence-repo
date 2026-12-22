"""Rule C5 probe: does a separate fix review (yAudit Code Competition Fixes) extend a full review to the deployed file?
Per file: base of the fix review (PR #1 base of the fixes repo), head (merge of the last listed PR); the file at base must
equal (normalized) the file at a full review's reviewed commit; every change base->head must come from a listed PR;
the deployed file must equal the head."""
import sys, json
from eulib import ghapi, fetch, fvlib, one_deployed, cm, stmt, same, path_commits, commit_prs, roles
FIXREPO, MAIN, LISTED = sys.argv[1], sys.argv[2], set(int(x) for x in sys.argv[3].split(","))
pulls = ghapi(f"repos/{FIXREPO}/pulls?state=all&per_page=100")
base = min(pulls, key=lambda p: p["number"])["base"]["sha"]
merged = [p for p in pulls if p.get("merged_at")]
head = max(merged, key=lambda p: p["merged_at"])["merge_commit_sha"]
print("base", base[:10], "head", head[:10], "PRs", sorted(p["number"] for p in pulls), "unlisted", sorted(p["number"] for p in pulls if p["number"] not in LISTED))
# full reviews of MAIN: reviewed commits of held documents that name this repository
full = []
for doc, e in roles().items():
    for c in e["commits"]:
        if c.get("role") == "reviewed" and MAIN in (c.get("repos") or []) and c.get("full"):
            full.append((doc[:8], c["full"]))
for line in sys.stdin:
    cid, sp, rp = line.split()
    dep = one_deployed(cid, sp)
    fb, fh = fetch(FIXREPO, base, rp), fetch(FIXREPO, head, rp)
    dh = fvlib.compare(fh, dep)["state"] if fh else "absent"
    hits = [(d, c[:8]) for d, c in full if (t := fetch(MAIN, c, rp)) is not None and fb is not None and fvlib.compare(t, fb)["state"] in ("identical", "imports-only")]
    # changes base->head on this path, by pull request
    inbase = set(path_commits(FIXREPO, rp, base, 10))
    chg = [c for c in path_commits(FIXREPO, rp, head, 10) if c not in inbase]
    prs = sorted({n for c in chg for n, _ in commit_prs(FIXREPO, c)})
    bad = [n for n in prs if n not in LISTED]
    nopr = [c[:8] for c in chg if not commit_prs(FIXREPO, c)]
    print(f"{sp[-45:]:45s} deployed~head={dh:12s} base=full:{hits[:3]} PRs={prs} unlisted={bad} noPR={nopr}")
