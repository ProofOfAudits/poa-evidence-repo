import sys, json, hashlib, glob, os
sys.path.insert(0, '/projects/sandbox/work/arbitrum/pylib')
import pypdf
for f in sorted(glob.glob('*.pdf')):
    out = f[:-4] + '.pages.json'
    if os.path.exists(out): continue
    try:
        r = pypdf.PdfReader(f)
        pages = [p.extract_text() or '' for p in r.pages]
    except Exception as e:
        pages = ['ERROR ' + str(e)]
    json.dump({'sha256': hashlib.sha256(open(f, 'rb').read()).hexdigest(), 'pages': pages}, open(out, 'w'))
    print(f, len(pages))
