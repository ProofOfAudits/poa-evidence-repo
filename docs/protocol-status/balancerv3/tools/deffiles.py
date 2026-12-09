import json,collections,hashlib,os
E='/projects/sandbox/work/balancerv3/ev/data/catalog'
c=json.load(open(f'{E}/balancerv3-9525e82b12b7fc67.json'))
nodes=c['nodes']; con={k['id']:k for k in c['contracts']}
src={}
def sources(cid):
    if cid not in src: src[cid]=json.load(open(E+'/sources/'+os.path.basename(con[cid]['sourceUri'])))['sources']
    return src[cid]
D=collections.OrderedDict()
for f in c['functions']:
    n=nodes[f['nodeId']]; sp=n['sourcePath']
    content=sources(f['contractId'])[sp]['content']
    h=hashlib.sha256(content.encode()).hexdigest()
    d=D.setdefault((sp,h),{'sourcePath':sp,'sha256':h,'contracts':collections.Counter(),'contractNames':set(),'fns':0})
    d['contracts'][f['contractId']]+=1; d['contractNames'].add(n['contract']); d['fns']+=1
if __name__=='__main__':
    print(len(D), 'defining (path,sha)')
    print(len({k[0] for k in D}),'paths')
    for (sp,h),d in D.items(): print(d['fns'], len(d['contracts']), sp, h[:10], sorted(d['contractNames']))
