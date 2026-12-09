import json,sys,glob
f=glob.glob(sys.argv[1]+'*.pages.json')[0]; d=json.load(open(f))
for p in sys.argv[2].split(','):
    a,b=(p.split('-')+[p])[:2]
    for i in range(int(a),int(b)+1):
        print(f'===== {f} page {i}'); print(d['pages'][i-1])
