"""Step 3: the 5 largest 'No report found yet' files per protocol; search the protocol's held report texts for each file name."""
import json, os, glob, collections, re, sys
from g4lib import pages, SUP

B = json.load(open(sys.argv[1]))
only = sys.argv[2:] or list(B["focus"])
held = collections.defaultdict(set)
for f in glob.glob(os.path.join(SUP, "*.json")):
    try:
        d = json.load(open(f))
    except Exception:
        continue
    if not isinstance(d, dict):
        continue
    for r in d.get("reports", []):
        if r.get("protocolId"):
            held[r["protocolId"]].add((r["sha256"], r.get("firm"), r.get("title", "")[:60]))
out = {}
for p in only:
    c = collections.Counter(f["sourcePath"] for f in B["focus"][p] if f["four"] == "no-report") if "four" in B["focus"][p][0] else \
        collections.Counter(f["sourcePath"] for f in B["focus"][p] if f["group"] == "no-report")
    top = c.most_common(5)
    print("#####", p, "no-report files:", len(c), "functions:", sum(c.values()))
    out[p] = []
    for sp, n in top:
        name = os.path.basename(sp)
        stem = name[:-4]
        hits = []
        for sha, firm, title in held[p]:
            pg = pages(sha)
            if not pg:
                continue
            for i, t in enumerate(pg):
                for m in re.finditer(re.escape(stem), t):
                    hits.append((firm, title, i + 1, t[max(0, m.start() - 90):m.start() + 60].replace("\n", " ")))
                    break
        print(f"  {n:5d} {sp}")
        for h in hits[:6]:
            print("        HIT", h[0], "|", h[1][:40], "| p", h[2], "|", h[3])
        out[p].append({"sourcePath": sp, "functions": n, "hits": hits})
json.dump(out, open("samples.json", "w"), indent=1)
