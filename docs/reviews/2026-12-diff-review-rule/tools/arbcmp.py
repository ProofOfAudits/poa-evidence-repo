"""Compare the deployed Arbitrum files credited by ToB 2024-10 (diff review) with every full-scope review version."""
import json, os, re, subprocess, sys, hashlib
sys.path.insert(0, "/projects/sandbox/work/fix-arb-across/web/docs/evidence/full-versions-2026-11-21")
os.environ.setdefault("FV_CLONE_DIR", "/tmp/fvclones")
import fvlib

EV = "/projects/sandbox/work/fix-arb-across/ev/data"
CACHE = "/projects/sandbox/work/fix-arb-across/gen/gh"
os.makedirs(CACHE, exist_ok=True)


def fetch(repo, commit, path):
    fn = os.path.join(CACHE, hashlib.sha256(f"{repo}@{commit}:{path}".encode()).hexdigest()[:24])
    if not os.path.exists(fn):
        r = subprocess.run(["curl", "-sSfL", "--max-time", "60", "-o", fn, f"https://raw.githubusercontent.com/{repo}/{commit}/{path}"], capture_output=True)
        if r.returncode:
            open(fn + ".missing", "w").close()
            return None
    return open(fn, encoding="utf-8").read() if os.path.exists(fn) else None


def deployed(cid, source_path):
    src = os.path.join(EV, "catalog/sources")
    out = []
    for f in sorted(os.listdir(src)):
        if not re.fullmatch(re.escape(cid) + r"-[0-9a-f]{16}\.json", f):
            continue
        s = json.load(open(os.path.join(src, f)))["sources"]
        for k, v in s.items():
            t = v["content"] if isinstance(v, dict) else v
            if k == source_path or k.endswith("/" + source_path):
                out.append(t)
    return out


CANDIDATES = {
    "c4-2024-05": ("code-423n4/2024-05-arbitrum-foundation", "fa413646bb4776c114234bcde97bab901f3653e0", "{p}"),
    "consensys-2022-06": ("OffchainLabs/nitro", "ae5c3ba600e6bd41b0e3a5090179f5f63cae6bb0", "contracts/{p}"),
    "tob-2022-10": ("OffchainLabs/nitro", "cc7bd52a5ba27087a86161073f272d1f79fefa0b", "contracts/{p}"),
    "tob-2024-10-head": ("OffchainLabs/nitro-contracts", "acb2fd2703b8bda7c1dc15090d4b09052db4766f", "{p}"),
    "c4-oos-base-77ee9de": ("OffchainLabs/nitro-contracts", "77ee9de042de225fab560096f7624f3d13bd12cb", "{p}"),
    "bold-6b42a38f": ("OffchainLabs/bold", "6b42a38fc28f9b6a7864001fe797b9f07dad6357", "contracts/{p}"),
}

if __name__ == "__main__":
    sup = json.load(open(os.path.join(EV, "supplements/full-version-arbitrum-bridge.v1.json")))
    rows = []
    for b in sup["bindings"]:
        if b["reportId"] != "fv-arbitrum-bridge-trailofbits-2024-10":
            continue
        for cid in b["contractIds"]:
            for dep in deployed(cid, b["sourcePath"]):
                row = {"sourcePath": b["sourcePath"], "contractId": cid, "deployedSha256": fvlib.sha(dep), "vs": {}}
                for name, (repo, commit, pat) in CANDIDATES.items():
                    rp = pat.format(p=b["sourcePath"])
                    rv = fetch(repo, commit, rp)
                    row["vs"][name] = None if rv is None else fvlib.code_match(dep, rv, commit, repo, rp)
                rows.append(row)
                print(b["sourcePath"], cid, {k: (None if v is None else (v["state"], v["statements"]["state"], v["statements"]["changed"])) for k, v in row["vs"].items()}, flush=True)
    json.dump(rows, open("/projects/sandbox/work/fix-arb-across/gen/arbcmp.json", "w"), indent=1)
