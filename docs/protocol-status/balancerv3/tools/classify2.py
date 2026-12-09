import json,subprocess,sys,collections
sys.path.insert(0,'/projects/sandbox/work/balancerv3/gen')
from deffiles import D, sources
from norm import compare
R='/projects/sandbox/work/balancerv3/repos/'
M='balancer-v3-monorepo'; RC='reclamm'; OZ='openzeppelin-contracts'; V2='balancer-v2-monorepo'
L=json.load(open(R+'../gen/locate.json'))
def git(repo,*a):
    r=subprocess.run(['git','-C',R+repo,*a],capture_output=True,text=True); return r.stdout, r.returncode
def show(repo,c,p):
    o,rc=git(repo,'show',f'{c}:{p}'); return None if rc else o
def full(repo,c): return git(repo,'rev-parse',c+'^{commit}')[0].strip()
def anc(repo,a,b): return git(repo,'merge-base','--is-ancestor',a,b)[1]==0
def cdate(repo,c): return git(repo,'log','-1','--format=%cI',c)[0].strip()
ozfiles=lambda *n: (lambda p: p.split('/')[-1] in n)
# report id -> (repo, commit, scope predicate(repoPath), specificity)
REP={
 'c26':(M,'fd1c3712',lambda p:True,1),
 'c24':(M,'e4455af',lambda p:True,1),
 'can2':(M,'73708b75',lambda p:True,1),
 'tob-vault':(M,'a24ebf01',lambda p:p.startswith('pkg/vault/'),1),
 'tob-pkg':(M,'184494da',lambda p:p.startswith('pkg/'),1),
 'cgy':(M,'2d6ae6a',lambda p:p in ['pkg/pool-gyro/contracts/Gyro2CLPPool.sol','pkg/pool-gyro/contracts/Gyro2CLPPoolFactory.sol','pkg/pool-gyro/contracts/GyroECLPPool.sol','pkg/pool-gyro/contracts/GyroECLPPoolFactory.sol'],2),
 'css':(M,'68cc540',lambda p:p in ['pkg/pool-hooks/contracts/StableSurgeHook.sol','pkg/pool-hooks/contracts/StableSurgePoolFactory.sol'],2),
 'clpo':(M,'d32067a7',lambda p:p.split('/')[-1] in ['LPOracleBase.sol','LPOracleFactoryBase.sol','StableLPOracle.sol','StableLPOracleFactory.sol','WeightedLPOracleFactory.sol'],2),
 'cr1':(RC,'8207b33',lambda p:p in ['contracts/ReClammPool.sol','contracts/ReClammPoolFactory.sol'],2),
 'cr2':(RC,'06b7d84',lambda p:p in ['contracts/ReClammPool.sol','contracts/ReClammPoolFactory.sol'],2),
 'canr':(RC,'a55a5770',lambda p:p in ['contracts/ReClammPool.sol','contracts/ReClammPoolFactory.sol','contracts/ReClammPoolHelper.sol'],2),
 'cr3':(RC,'cff1803',lambda p:p in ['contracts/ReClammPool.sol','contracts/ReClammPoolFactory.sol','contracts/ReClammPoolHelper.sol'],2),
 'cr3-fix':(RC,'1726262',lambda p:p in ['contracts/ReClammPool.sol','contracts/ReClammPoolFactory.sol','contracts/ReClammPoolHelper.sol'],2),
 'oz50-p1':(OZ,'99a4cfc',ozfiles('ERC20.sol','ERC20Permit.sol'),2),
 'oz50-p2':(OZ,'8fff875',ozfiles('EIP712.sol'),2),
 'oz50-p3':(OZ,'b027c35',ozfiles('Ownable.sol','Ownable2Step.sol','ERC165.sol'),2),
 'oz50-p4':(OZ,'b5a3e69',ozfiles('Multicall.sol'),2),
 'oz53':(OZ,'d4b2e98',ozfiles('draft-ERC6909.sol','draft-ERC6909Metadata.sol'),2),
 'oz54':(OZ,'f6fea857',ozfiles('ERC20.sol','ERC20Permit.sol','EIP712.sol','ERC165.sol'),2),
 'oz56':(OZ,'68e4095',ozfiles('ERC20.sol','ERC20Permit.sol','EIP712.sol','Multicall.sol'),2),
 'oz-v2-2021-03':(V2,'1cb36eb',lambda p:p.startswith('contracts/'),1),
}
FULL={k:full(v[0],v[1]) for k,v in REP.items()}
DATE={k:cdate(REP[k][0],FULL[k]) for k in REP}
res={}
for (sp,h),d in D.items():
    cid=next(iter(d['contracts'])); content=sources(cid)[sp]['content']
    loc=L[f'{sp}|{h}']; blob=loc['blob']
    if sp.startswith('@openzeppelin/'):
        repo=OZ; paths=['contracts/'+sp[len('@openzeppelin/contracts/'):]]
        o,_=git(OZ,'log','--all','--reverse','--format=%H','--find-object='+blob,'--',paths[0]); intro=o.split()[0] if o.split() else None
    elif sp in ('contracts/vault/Authorizer.sol','contracts/lib/openzeppelin/AccessControl.sol'):
        repo=V2; paths=[sp,'contracts/authorizer/Authorizer.sol'] if sp.endswith('Authorizer.sol') else [sp]
        o,_=git(V2,'log','--all','--reverse','--format=%H','--find-object='+blob,'--',sp); intro=o.split()[0]
    else:
        hits=loc['hits']; repo=hits[0]['repo']; paths=sorted({x['path'] for x in hits if x['repo']==repo})
        intro=sorted([x for x in hits if not x['status'].startswith('D')],key=lambda x:x['date'])[0]['commit']
    row={'sourcePath':sp,'sha256':h,'blob':blob,'repo':repo,'paths':paths,'intro':intro,'contracts':dict(d['contracts']),'names':sorted(d['contractNames']),'fns':d['fns'],'reports':{}}
    for rid,(rrepo,c,pred,spec) in REP.items():
        if rrepo!=repo: continue
        cand=[p for p in paths if pred(p)]
        if not cand: continue
        got=None
        for p in cand:
            t=show(repo,FULL[rid],p)
            if t is not None: got=(p,t); break
        if not got: continue
        p,t=got; st=compare(content,t)
        if st=='differs':
            st='reviewed-earlier' if intro and anc(repo,FULL[rid],intro) else ('deployed-older' if intro and anc(repo,intro,FULL[rid]) else 'unrelated')
        row['reports'][rid]={'state':st,'path':p,'spec':spec,'date':DATE[rid]}
    res[f'{sp}|{h}']=row
json.dump({'rows':res,'full':FULL,'date':DATE},open(R+'../gen/classify2.json','w'),indent=1)
cnt=collections.Counter(); fcnt=collections.Counter()
for k,row in res.items():
    s=row['reports']; st=[x['state'] for x in s.values()]
    c='same' if any(x in ('identical','identical-normalized','imports-only') for x in st) else 'earlier' if 'reviewed-earlier' in st else 'older' if 'deployed-older' in st else 'unrelated' if 'unrelated' in st else 'none'
    row['class']=c; cnt[c]+=1; fcnt[c]+=row['fns']
    if c!='same' or any(x=='identical-normalized' or x=='imports-only' for x in st): print(c, row['sourcePath'][-45:], row['sha256'][:8], row['fns'], ' '.join(f"{r}:{x['state'][:12]}" for r,x in s.items()))
print(cnt, fcnt)
json.dump({'rows':res,'full':FULL,'date':DATE},open(R+'../gen/classify2.json','w'),indent=1)
