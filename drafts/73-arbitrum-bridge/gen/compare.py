"""Compare every catalog defining file with the file at each commit a held report states, for reports whose scope can reach it."""
import json, subprocess, hashlib, difflib, os, sys, collections
sys.path.insert(0, os.path.dirname(__file__))
from groups import groups, contracts, W
from solparse import norm, strip_comments
import re
sha = lambda s: hashlib.sha256(s.encode()).hexdigest()
def git(repo, *a):
    r = subprocess.run(['git', '-C', f'{W}/repos/{repo}', *a], capture_output=True, text=True, timeout=600)
    return r.stdout if r.returncode == 0 else None
def show(repo, c, p):
    for _ in range(4):
        x = git(repo, 'show', f'{c}:{p}')
        if x is not None: return x
    raise SystemExit(f'cannot read {repo} {c}:{p}')
def blobid(repo, c, p):
    x = git(repo, 'rev-parse', f'{c}:{p}'); return x.strip() if x else None
def hashobj(t): return subprocess.run(['git', 'hash-object', '--stdin'], input=t.encode(), capture_output=True).stdout.decode().strip()
def dep(cid, sp): return json.load(open(f'{W}/col/{cid}.json'))['sources'][sp]['content']
IMPORT = re.compile(r'^\s*import\s[^;]*;', re.M)
PRAGMA = re.compile(r'^\s*pragma\s[^;]*;', re.M)
def stmts(t, drop_imports=False):
    t = strip_comments(t); t = PRAGMA.sub('', t)
    if drop_imports: t = IMPORT.sub('', t)
    t = re.sub(r'\s+', ' ', t)
    return [s.strip() for s in t.replace('{', ';').replace('}', ';').split(';') if s.strip()]
def diffcount(a, b): return sum(1 for l in difflib.unified_diff(a, b, lineterm='', n=0) if l[:1] in '+-' and not l.startswith(('+++', '---')))
def compare(d, r):
    if d == r: return dict(state='identical', changedLines=0, statements=dict(state='identical', changed=0))
    cl = diffcount(r.splitlines(), d.splitlines())
    sa, sb = stmts(r), stmts(d)
    if sa == sb: return dict(state='normalized', changedLines=cl, statements=dict(state='identical', changed=0))
    if stmts(r, True) == stmts(d, True): return dict(state='imports-only', changedLines=cl, statements=dict(state='imports-only', changed=diffcount(sa, sb)))
    return dict(state='differs', changedLines=cl, statements=dict(state='differs', changed=diffcount(sa, sb)))

NITRO_OLD = lambda sp: 'contracts/' + sp if sp.startswith('src/') else None
TB = lambda sp: ('packages/arb-bridge-peripherals/' + sp) if sp.startswith('contracts/tokenbridge/') else ('packages/' + sp) if sp.startswith('arb-bridge-eth/') else None
TB_CLASSIC = lambda sp: ('packages/arb-bridge-eth/' + sp) if sp.startswith('contracts/') and not sp.startswith('contracts/tokenbridge/') else None
def tb_any(sp):
    return TB(sp) or TB_CLASSIC(sp)
# report id -> (local repo, [commits], path function, contract filter)
REPORTS = {
  'consensys-2021': ('token-bridge-contracts', ['d730bc40932c24e239577d16b1737455ab75ee26'], tb_any, lambda cid: contracts[cid]['compiler'].startswith('0.6.11')),
  'tob-2023-govbridge-tb': ('token-bridge-contracts', ['b30dfcda019a5756061638677dae9b28384c7275'], lambda sp: sp if sp.startswith('contracts/tokenbridge/') else None, lambda cid: contracts[cid]['compiler'].startswith('0.6.11')),
  'tob-2023-govbridge-gov': ('governance', ['e4562df1fd165042f6fc5400063dd4a23d10e855', '6bd1a880df96b36508b55a10c8f29327711f3750', 'cf6762d45678847cd901544f90989d852dfdd6ea'], lambda sp: sp if sp == 'src/UpgradeExecutor.sol' else None, lambda cid: True),
  'tob-2022-nitro-1': ('nitro', ['77a0422b8ccb8c4406cbccc4c2336d3362f0113f'], lambda sp: 'solgen/src/' + sp[4:] if sp.startswith('src/') else None, lambda cid: contracts[cid]['compiler'].startswith(('0.8.9', '0.8.17')) and cid not in ('arbitrum-loser-stake-escrow',)),
  'tob-2022-nitro-2': ('nitro', ['cc7bd52a5ba27087a86161073f272d1f79fefa0b'], NITRO_OLD, lambda cid: contracts[cid]['compiler'].startswith(('0.8.9', '0.8.17'))),
  'consensys-2022-nitro': ('nitro', ['ae5c3ba600e6bd41b0e3a5090179f5f63cae6bb0'], NITRO_OLD, lambda cid: contracts[cid]['compiler'].startswith(('0.8.9', '0.8.17'))),
  'tob-2023-bold': ('bold', ['a55f3547f3ef7ebe051b4ed5881f9928a8b4fb73','a55262291fcafdf817ff03cf4b2848b35e296584','59003322f6527ada1b2ef6ee1d6527fc8e01738b','45af73ab267985a34417812760a76695ca95095d','193cc8cb6630e26941e6abcad30aafe0a2fe619b','56ad6d01077b963042ef6a5b7d1807ba9296565f','28770065aeaeba40f72f8ef8158e9dcf72aa6678','f8853e2b27cb882d89a2e8102838d143d63bf1cc','aefb72f1a90b7ca313f6fb29930ae57da5b21a65','c8d60a59cc39435562a695eec80693c5fb1bd521','c2cc7813cdc3b8d6be73d3dbc32f9afc9ed536e6'], lambda sp: 'contracts/' + sp if sp.startswith('src/') else None, lambda cid: contracts[cid]['compiler'].startswith('0.8.17')),
  'tob-2024-05-bold': ('bold', ['c4e068b568ff662f49ed191c5c3188ea7b6138b2'], lambda sp: 'contracts/' + sp if sp.startswith('src/') else None, lambda cid: contracts[cid]['compiler'].startswith('0.8.17')),
  'c4-2024-bold': ('c4bold', ['6f861c85b281a29f04daacfe17a2099d7dad5f8f'], lambda sp: sp if sp.startswith('src/') else None, lambda cid: contracts[cid]['compiler'].startswith('0.8.17')),
  'tob-2024-08-bold': ('bold', ['6b42a38fc28f9b6a7864001fe797b9f07dad6357'], lambda sp: 'contracts/' + sp if sp.startswith('src/') else None, lambda cid: contracts[cid]['compiler'].startswith('0.8.17')),
  'tob-2024-08-dac': ('fund-distribution-contracts', ['b390734d934e6d8b05b78e5ef38739c4b8e668b6'], lambda sp: sp if sp.startswith('src/FeeRouter/') else None, lambda cid: cid == 'arbitrum-loser-stake-escrow'),
  'tob-2024-10-nitro': ('nitro-contracts', ['acb2fd2703b8bda7c1dc15090d4b09052db4766f'], lambda sp: sp if sp.startswith('src/') else None, lambda cid: contracts[cid]['compiler'].startswith('0.8.17')),
  'tob-2025-12-arbos50': ('nitro-contracts', ['5882897088883eb22afbab02e0c79c9f0437e1c5'], lambda sp: sp if sp.startswith('src/') else None, lambda cid: contracts[cid]['compiler'].startswith('0.8.17')),
  'tob-2026-01-extda': ('nitro-contracts', ['940373b68d0e9cffa006eb9e6d0b4376138d531c'], lambda sp: sp if sp.startswith('src/') else None, lambda cid: contracts[cid]['compiler'].startswith('0.8.17')),
  'chainsecurity-2024-feerouter': ('fund-distribution-contracts', ['5d945cf8d2d100928117e1b523257ebd7146fef1', '61f4f60384e2ecba8250287dfb2778ce30bd82b0'], lambda sp: sp if sp.startswith('src/FeeRouter/') else None, lambda cid: cid == 'arbitrum-loser-stake-escrow'),
  'tob-2024-03-teleporter': ('l1-l3-teleport-contracts', ['6a764526843965ace519c6e066fc8d90e9d43fbe'], lambda sp: sp if sp.startswith('contracts/') else None, lambda cid: cid == 'arbitrum-l1-teleporter'),
  'tob-2025-07-ue': ('upgrade-executor', ['eaa9d607464abb8683a3fe526acbf6d877f924e0'], lambda sp: sp if sp == 'src/UpgradeExecutor.sol' else None, lambda cid: True),
}
if __name__ == '__main__':
    out = []
    for (cid, sp, cn), fs in sorted(groups().items(), key=lambda x: str(x[0])):
        d = dep(cid, sp); db = hashobj(d)
        for rid, (repo, commits, pf, cf) in REPORTS.items():
            if not cf(cid): continue
            rp = pf(sp)
            if not rp: continue
            for c in commits:
                b = blobid(repo, c, rp)
                if not b: continue
                if b == db: res = dict(state='identical', changedLines=0, statements=dict(state='identical', changed=0)); rt = d
                else:
                    rt = show(repo, c, rp); res = compare(d, rt)
                out.append(dict(report=rid, contractId=cid, sourcePath=sp, contract=cn, functions=len(fs), repo=repo, commit=c, repoPath=rp,
                                deployedSha256=sha(d), reviewedSha256=sha(rt), **res))
                print(f"{rid:28s} {cid:42s} {sp:62s} {c[:8]} {res['state']} {res['statements']}", flush=True)
    json.dump(out, open(f'{W}/gen/comparisons.json', 'w'), indent=1)
