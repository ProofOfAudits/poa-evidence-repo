"""Rule C4 probe: for a report's later reviewed commit, list per file every change since the first reviewed commit that
changes normalized code, with its pull request, so each can be matched to a fix or change the report names."""
import sys
from eulib import fetch, fvlib, range_commits, commit_prs, ghapi
REPO, FIRST, LATER = sys.argv[1:4]
for rp in sys.argv[4:]:
    out = []
    for c in range_commits(REPO, FIRST, LATER, rp):
        p = (ghapi(f"repos/{REPO}/commits/{c}").get("parents") or [{}])[0].get("sha")
        a, b = fetch(REPO, p, rp) if p else None, fetch(REPO, c, rp)
        if a is not None and b is not None and fvlib.compare(a, b)["state"] in ("identical", "imports-only"):
            continue  # comments, whitespace, pragma or imports only
        if len((ghapi(f"repos/{REPO}/commits/{c}").get("parents") or [])) > 1:
            continue  # merge commit: its changes are the merged commits'
        msg = (ghapi(f"repos/{REPO}/commits/{c}").get("commit", {}).get("message", "")).split("\n")[0][:70]
        out.append(f"{c[:8]} {msg} {[f'#{n} {t[:40]}' for n, t in commit_prs(REPO, c)][:2]}")
    print(f"== {rp}: {len(out)} code changes"); [print("   ", x) for x in out]
