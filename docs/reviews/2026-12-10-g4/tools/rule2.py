import json,collections,sys
from g4lib import *
from concurrent.futures import ThreadPoolExecutor
rows=json.load(open('ev_rows.json'))
U=collections.OrderedDict()
for r in rows:
  if not r['repo'] or not r['commit'] or not r['rp']: 
    U.setdefault(('NOCM',r['pid'],r['sp'],r['sha']),[]).append(r); continue
  try: dep=one_deployed(r['cid'],r['sp'])
  except AssertionError as e:
    ds=deployed(r['cid'],r['sp']); dep=ds[0] if ds else None
  ds=fvlib.sha(dep) if dep else None
  U.setdefault((r['repo'],r['commit'],r['rp'],ds),[]).append(r)
print(len(U),file=sys.stderr)
res={}
def work(item):
  k,rs=item
  if k[0]=='NOCM': return k,{'verdict':'no-codematch'}
  repo,commit,rp,ds=k
  dep=[x for x in deployed(rs[0]['cid'],rs[0]['sp']) if fvlib.sha(x)==ds]
  if not dep: return k,{'verdict':'no-deployed'}
  dep=dep[0]
  c=find_version(dep,repo,rp,None,pages=5)
  if not c: return k,{'verdict':'version-not-found'}
  st=compare_status(repo,commit,c)
  if st in('ahead','identical'): return k,{'verdict':'descends','versionCommit':c,'compare':st}
  rv=fetch(repo,commit,rp)
  for x in path_commits(repo,rp,c,pages=5):
    t=fetch(repo,x,rp)
    if t is not None and fvlib.compare(rv,t)['state']=='identical':
      return k,{'verdict':'descends-equivalent','versionCommit':c,'compare':st,'equivalentCommit':x}
  return k,{'verdict':'no-descent','versionCommit':c,'compare':st}
with ThreadPoolExecutor(6) as ex:
  for k,v in ex.map(work,list(U.items())):
    res[json.dumps(k)]={'key':k,**v,'rows':[(r['pid'],r['sp'],r['cid'],r['sha'][:10],r['n']) for r in U[k]]}
    print(v['verdict'],k[:3],len(U[k]),flush=True)
json.dump(res,open('rule2.json','w'),indent=0)
