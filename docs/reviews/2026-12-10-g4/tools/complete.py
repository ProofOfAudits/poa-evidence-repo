"""Step 4: every address on the official deployment list is in the catalog build or in notIncluded (scripted, per protocol)."""
import json, os, re, subprocess, glob, sys, tarfile, io
from g4lib import DATA, EV, ghapi, HERE

GROUP = sys.argv[1:] or "resolv llamapay swell pooltogetherv5 sablierlockup uma-oov3 angletransmuter entrypoint-v08 uniswapx-v2 pyth-core-evm stargate-v2 superformv1 usdt0 layerzero-v2 circle-cctp-v2 seaport-v16 polygon-pos-bridge zerox-exchange-proxy silo".split()
ADDR = re.compile(r"0x[0-9a-fA-F]{40}\b")
CACHE = os.path.join(HERE, "dl")
os.makedirs(CACHE, exist_ok=True)


def get(url):
    fn = os.path.join(CACHE, re.sub(r"[^A-Za-z0-9]", "_", url)[-180:])
    if not os.path.exists(fn):
        r = subprocess.run(["curl", "-sSfL", "--max-time", "60", "-A", "Mozilla/5.0", "-o", fn, url], capture_output=True)
        if r.returncode:
            return None
    return open(fn, "rb").read()


def raw(url):
    m = re.match(r"https://github.com/([^/]+/[^/]+)/blob/([^/]+)/(.+?)(#.*)?$", url)
    if m:
        return [f"https://raw.githubusercontent.com/{m.group(1)}/{m.group(2)}/{m.group(3)}"]
    m = re.match(r"https://github.com/([^/]+/[^/]+)/tree/([^/]+)/(.+?)/?$", url)
    if m:
        o = ghapi(f"repos/{m.group(1)}/contents/{m.group(3)}?ref={m.group(2)}")
        return [x["download_url"] for x in o if isinstance(o, list) and x["name"].endswith(".json")] if isinstance(o, list) else []
    return [url.split("#")[0]]


ETH_SECTION = {  # docs pages listing several chains: (start marker regex, end marker regex) of the Ethereum mainnet part
    "uniswapx-v2": (r"(?i)ethereum mainnet", r"(?i)\n#+ |arbitrum|base\b"),
    "llamapay": (r"(?i)ethereum|mainnet", r"(?i)\n\|?\s*(optimism|arbitrum|polygon|avalanche|fantom|bsc|gnosis|base)\b"),
}


def eth_section(t, se):
    m = re.search(se[0], t)
    if not m:
        return t
    rest = t[m.end():]
    e = re.search(se[1], rest)
    return rest[: e.start()] if e else rest


def official(pid, src):
    urls = [u.strip(" ;,()'\"{}") for u in re.findall(r"https?://[^\s'\"{}]+", src)]
    out, notes = {}, []
    for u in urls:
        if u.endswith(".tgz"):
            b = get(u)
            if b:
                t = tarfile.open(fileobj=io.BytesIO(b))
                for mem in t.getmembers():
                    if "/deployments/ethereum-mainnet/" in mem.name and mem.name.endswith(".json"):
                        j = json.load(t.extractfile(mem))
                        if isinstance(j, dict) and j.get("address"):
                            out[j["address"].lower()] = os.path.basename(mem.name)
            continue
        for r in raw(u):
            b = get(r)
            if b is None:
                notes.append(f"could not fetch {r}")
                continue
            t = b.decode("utf-8", "replace")
            if r.endswith(".json"):
                try:
                    j = json.loads(t)
                except Exception:
                    j = None
                if isinstance(j, dict) and j.get("address") and "abi" in j:  # hardhat/foundry deployment file: its own address only
                    out[j["address"].lower()] = os.path.basename(r)
                    continue
                if pid == "zerox-exchange-proxy" and isinstance(j, dict) and "1" in j:
                    t = json.dumps(j["1"])
                if pid == "pyth-core-evm" and isinstance(j, list):
                    t = json.dumps([x for x in j if str(x.get("chain", "")).lower() in ("ethereum", "ethereum_mainnet", "mainnet")])
                if pid == "polygon-pos-bridge" and isinstance(j, dict):
                    t = json.dumps(j.get("Main", j))
                if pid == "uma-oov3" and isinstance(j, list):
                    t = json.dumps([x for x in j if "OptimisticOracleV3" in json.dumps(x)])
            if pid in ETH_SECTION and not r.endswith(".json"):
                t = eth_section(t, ETH_SECTION[pid])
            for a in ADDR.findall(t):
                out.setdefault(a.lower(), os.path.basename(r))
    return out, notes


def catalog_addrs(pid):
    s = set()
    for f in glob.glob(os.path.join(DATA, "catalog", f"{pid}-*.json")):
        if "pinned-state" in f:
            continue
        try:
            d = json.load(open(f))
        except Exception:
            continue
        for c in d.get("contracts", []) if isinstance(d, dict) else []:
            for k in ("address", "implementation", "proxy"):
                v = c.get(k)
                if isinstance(v, str) and ADDR.fullmatch(v):
                    s.add(v.lower())
    cfg = json.load(open(os.path.join(EV, "scripts/catalog-sources", pid + ".json")))
    for a in ADDR.findall(json.dumps(cfg.get("contracts", [])) + json.dumps(cfg.get("instanceEnumerations", []))):
        s.add(a.lower())
    return s, cfg


res = {}
for pid in GROUP:
    cfg = json.load(open(os.path.join(EV, "scripts/catalog-sources", pid + ".json")))
    off, notes = official(pid, cfg.get("deploymentSource", "") + " " + str(cfg.get("deploymentDoc", "")) + " " + str(cfg.get("deploymentRegistry", "")))
    cat, cfg = catalog_addrs(pid)
    ni = json.dumps(cfg.get("notIncluded", []) + cfg.get("limitations", []) if isinstance(cfg.get("limitations", []), list) else cfg.get("notIncluded", [])).lower()
    missing = []
    for a, where in sorted(off.items()):
        if a in cat or a in ni or (a[:10] in ni and a[-4:] in ni) or (a[:8] in ni and a[-4:] in ni):
            continue
        missing.append((a, where))
    res[pid] = {"official": len(off), "catalog": len(cat), "unaccounted": missing, "notes": notes}
    print(f"{pid}: official list addresses {len(off)}, catalog {len(cat)}, unaccounted {len(missing)}", notes or "")
    for a, w in missing[:12]:
        print("    ", a, w)
json.dump(res, open(os.path.join(HERE, "completeness.json"), "w"), indent=1)
