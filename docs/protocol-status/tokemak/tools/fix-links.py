import json,sys
p=sys.argv[1]
cfg=json.load(open(p))
while True:
  keys={c['key'] for c in cfg['contracts']}
  libs={}
  for e in cfg['contracts']:
    s=json.load(open(f"col/{e['key']}.json"))
    libs[e['key']]=(s['compilation']['compilerSettings'].get('libraries') or {}, set(s['stdJsonInput']['sources'].keys()))
  orphan=[]
  for e in cfg['contracts']:
    if e['role']!='linked library': continue
    a=e['address'].lower(); ok=[]
    for k,(L,src) in libs.items():
      if k==e['key']: continue
      for path,m in L.items():
        if any(ad.lower()==a for ad in m.values()) and path in src: ok.append(k)
    nonlib=[k for k in ok if next(c for c in cfg['contracts'] if c['key']==k)['role']!='linked library']
    if ok:
      if e.get('linkedByKey') not in ok: e['linkedByKey']=(nonlib or ok)[0]
    else: orphan.append(e)
  if not orphan: break
  for e in orphan:
    cfg['notIncluded'].append({'item':f"Linked library {e['compilationTarget'].split(':')[-1]} {e['address']}",'reason':'Linked only by contracts left out above (they call another library without verified source); no included contract links it.'})
  cfg['contracts']=[c for c in cfg['contracts'] if c not in orphan]
  print('orphans',[e['key'] for e in orphan])
json.dump(cfg,open(p,'w'),indent=2); print(len(cfg['contracts']))
