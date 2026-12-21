"""Rule 5 probe: for a file credited at a report's fix-review/final commit, compare the deployed file with the initial
reviewed commits and list the commits (with pull requests) that changed the file between them.

Usage: python3 r5.py <contractId> <sourcePath> <repo> <repoPath> <final> <initial>[,<initial>...]
"""
import sys
from eulib import one_deployed, cm, stmt, range_commits, commit_prs, ghapi

cid, sp, repo, rp, final, initials = sys.argv[1:7]
dep = one_deployed(cid, sp)
print("final  ", final[:10], stmt(cm(dep, repo, final, rp)))
for i in initials.split(","):
    print("initial", i[:10], stmt(cm(dep, repo, i, rp)))
    for c in range_commits(repo, i, final, rp):
        o = ghapi(f"repos/{repo}/commits/{c}")
        msg = (o.get("commit", {}).get("message", "") or "").split("\n")[0][:90]
        print("   ", c[:10], o.get("commit", {}).get("author", {}).get("date", "")[:10], msg, commit_prs(repo, c))
