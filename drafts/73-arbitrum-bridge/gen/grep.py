import json,sys,glob,re
pat=re.compile(sys.argv[1], re.I if len(sys.argv)<3 else 0)
for f in sorted(glob.glob('*.pages.json')):
    d=json.load(open(f))
    hits=[(i+1,m) for i,p in enumerate(d['pages']) for m in [pat.search(p)] if m]
    if hits: print(f[:60], [h[0] for h in hits][:25])
