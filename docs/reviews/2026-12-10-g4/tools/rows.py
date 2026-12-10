"""Print every address of an HTML/markdown page with the text before it (the row and section), marking catalog membership."""
import re, sys, html, json, glob, os
from g4lib import DATA, EV

page, pid = sys.argv[1], sys.argv[2]
t = open(page, encoding="utf-8", errors="replace").read()
t = re.sub(r"(?s)<(script|style)[^>]*>.*?</\1>", " ", t)
t = re.sub(r"<(tr|h[1-6]|li|p|div)[^>]*>", "\n", t)
t = html.unescape(re.sub(r"<[^>]+>", " ", t))
t = re.sub(r"[ \t]+", " ", t)
cat = set()
for f in glob.glob(os.path.join(DATA, "catalog", f"{pid}-*.json")):
    if "pinned-state" in f:
        continue
    try:
        d = json.load(open(f))
    except Exception:
        continue
    for c in d.get("contracts", []) if isinstance(d, dict) else []:
        for k in ("address", "implementation"):
            v = c.get(k)
            if isinstance(v, str):
                cat.add(v.lower())
cfg = json.load(open(os.path.join(EV, "scripts/catalog-sources", pid + ".json")))
for a in re.findall(r"0x[0-9a-fA-F]{40}", json.dumps(cfg)):
    cat.add(a.lower())
ni = json.dumps(cfg.get("notIncluded", [])).lower()
heading = ""
seen = set()
for line in t.split("\n"):
    s = line.strip()
    if not s:
        continue
    if not re.search(r"0x[0-9a-fA-F]{40}", s):
        if len(s) < 60:
            heading = s
        continue
    for a in re.findall(r"0x[0-9a-fA-F]{40}", s):
        if a.lower() in seen:
            continue
        seen.add(a.lower())
        mark = "IN " if a.lower() in cat else ("NI " if (a.lower()[:8] in ni or a.lower() in ni) else "-- ")
        print(mark, a, "|", heading[:40], "|", s[:110])
