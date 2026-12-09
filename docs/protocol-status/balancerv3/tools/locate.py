import json,subprocess,sys
sys.path.insert(0,'/projects/sandbox/work/balancerv3/gen')
from deffiles import D, sources
R='/projects/sandbox/work/balancerv3/repos/'
def git(repo,*a): return subprocess.run(['git','-C',R+repo,*a],capture_output=True,text=True).stdout
out={}
for (sp,h),d in D.items():
    cid=next(iter(d['contracts']))
    content=sources(cid)[sp]['content']
    blob=subprocess.run(['git','hash-object','--stdin'],input=content,capture_output=True,text=True).stdout.strip()
    hits=[]
    for repo in ['balancer-v3-monorepo','reclamm']:
        if sp.startswith('@openzeppelin'): break
        o=git(repo,'log','--all','--format=C %H %cs','--find-object='+blob,'--name-status')
        cur=None
        for line in o.splitlines():
            if line.startswith('C '): cur=line.split()[1:]
            elif line.strip() and cur: 
                parts=line.split('\t'); hits.append({'repo':repo,'commit':cur[0],'date':cur[1],'status':parts[0],'path':parts[-1]})
    out[f'{sp}|{h}']={'sourcePath':sp,'sha256':h,'blob':blob,'hits':hits,'contracts':dict(d['contracts']),'names':sorted(d['contractNames']),'fns':d['fns']}
    print(sp,h[:10],blob[:10],len(hits),sorted({(x['repo'][:4],x['path']) for x in hits})[:3])
json.dump(out,open('/projects/sandbox/work/balancerv3/gen/locate.json','w'),indent=1)
