"""List every binding and credit ruling of a protocol (main checkout state), compactly."""
import json, os, sys, collections
SUP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "main/ev/data/supplements")

pid = sys.argv[1]
W = int(sys.argv[2]) if len(sys.argv) > 2 else 110
for f in sorted(os.listdir(SUP)):
    if not f.endswith(".json"):
        continue
    try:
        d = json.load(open(os.path.join(SUP, f)))
    except Exception:
        continue
    if not isinstance(d, dict):
        continue
    bs = [b for b in d.get("bindings", []) if b.get("protocolId") == pid]
    rs = [r for r in d.get("creditRulings", []) if r.get("protocolId") == pid]
    if not bs and not rs:
        continue
    reps = {r["id"]: r for r in d.get("reports", [])}
    print("#####", f, len(bs), "bindings", len(rs), "rulings")
    for r in reps.values():
        if r.get("protocolId") in (pid, None):
            print("  REPORT", r["id"], r["sha256"][:10], r.get("firm"), "|", r.get("title", "")[:70], "| commit", (r.get("reviewedCommit") or "-")[:8])
    G = collections.OrderedDict()
    for b in bs:
        c = b["citation"]; m = b.get("codeMatch") or {}
        k = (b["reportId"], c["documentSha256"][:8], b["sourcePath"], b.get("basis"), c.get("locator"), c["quote"][:W], m.get("state"), (m.get("reviewedCommit") or "-")[:8], (m.get("statements") or {}).get("state"))
        G.setdefault(k, []).append(len(b.get("contractIds") or []))
    for k, v in G.items():
        print("  B", k[0], k[1], "|", k[2][-70:], "|", k[3], k[4], "| q:", k[5].replace("\n", " "), "| cm:", k[6], k[7], k[8], "| x%d" % len(v))
    for r in rs:
        print("  R", r["ruling"], r.get("reason"), r["documentSha256"][:8], r["sourcePath"][-60:], "|", r.get("note", "")[:W])
