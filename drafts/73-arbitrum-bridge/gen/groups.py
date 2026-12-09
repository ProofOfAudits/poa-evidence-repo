import json, glob, collections
W='/projects/sandbox/work/arbitrum'
cat=json.load(open(sorted(glob.glob(W+'/web/products/proofofaudits/frontend/public/evidence/catalog/arbitrum-bridge-*.json'))[-1]))
contracts={c['id']:c for c in cat['contracts']}
def groups():
    g=collections.defaultdict(list)
    for f in cat['functions']:
        n=cat['nodes'].get(f['nodeId']) if f['nodeId'] else None
        g[(f['contractId'], n['sourcePath'] if n else None, n['contract'] if n else None)].append(f)
    return g
if __name__=='__main__':
    g=groups()
    print(len(cat['functions']), 'functions', len(g), 'groups')
    byfile=collections.defaultdict(lambda:[0,set()])
    for (cid,sp,cn),fs in sorted(g.items(), key=lambda x:(str(x[0][1]),x[0][0])):
        print(f"{len(fs):3d} {cid:45s} {contracts[cid]['compiler'][:7]} {sp} :: {cn}")
