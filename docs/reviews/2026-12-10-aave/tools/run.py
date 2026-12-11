"""Per-protocol review run: reuses the g4 apply framework (apply.py) for one protocol at a time.
Usage: python3 run.py <pid> [--audit]   (--audit: list rule-3/rule-5 candidates without writing)."""
import sys, json, os, collections
import apply as A
from g4lib import *

pid = sys.argv[1]
A.GROUP = [pid]
PER = {}  # pid -> correction function, filled by protocol modules
try:
    import fixes
    PER = fixes.PER
except ImportError:
    pass


def audit():
    """Rule 3: bindings whose citation is not a scope section; rule 5: same-code at a later commit than the report's first."""
    out = collections.defaultdict(list)
    for f in A.supp_files(pid):
        d = load(f)
        reps = {r["id"]: r for r in d.get("reports", [])}
        for b in d["bindings"]:
            if b.get("protocolId") != pid:
                continue
            c = b["citation"]
            sec = (c.get("section") or c.get("locator") or "")
            if b.get("basis") in ("finding", "contract-named", None) or any(k in sec.lower() for k in ("finding", "issue", "typo", "note", "recommend")):
                out["rule3?"].append((f, b["sourcePath"], b.get("basis"), sec[:50], (c.get("quote") or "")[:70]))
            m = b.get("codeMatch") or {}
            r = reps.get(b["reportId"], {})
            if same(m) and r.get("citedCommits") and len(r["citedCommits"]) > 1:
                out["rule5?"].append((f, b["sourcePath"], r["id"], m.get("reviewedCommit", "")[:8], [x["sha"][:8] for x in r["citedCommits"]]))
    for k, v in out.items():
        print("##", k, len(v))
        for x in v:
            print("  ", x)


if __name__ == "__main__":
    if "--audit" in sys.argv:
        audit()
        sys.exit()
    if pid in PER:
        PER[pid]()
    A.rule2_pass([pid])
    for g in getattr(fixes, "POST", {}).get(pid, []):
        g(pid)
    A.flush()
    json.dump(A.MANUAL, open(f"rule2-manual-{pid}.json", "w"), indent=1)
    json.dump(A.LOG, open(f"apply-log-{pid}.json", "w"), indent=1)
    print(len(A.LOG), "changes;", sorted(A.TOUCHED), "| manual:", len(A.MANUAL))
