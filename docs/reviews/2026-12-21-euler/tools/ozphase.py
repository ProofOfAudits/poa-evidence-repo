"""OpenZeppelin 5.0 release audit: compare each credited OZ file with the commit of the phase that lists it
(Scope pages 6-9), not only with the commit the binding shows.
"""
import json, sys
from eulib import load, one_deployed, deployed, cm, stmt, descent_verdict, fvlib

OZ = "OpenZeppelin/openzeppelin-contracts"
PHASE = {  # file -> (phase, commit, page) from the Contracts 5.0 Release Audit scope (681c82a5)
    "token/ERC20/ERC20.sol": ("Phase 1", "99a4cfca17279b77ae945b30cf9f7e87b21bf6f8", 6),
    "token/ERC20/extensions/ERC20Wrapper.sol": ("Phase 1", "99a4cfca17279b77ae945b30cf9f7e87b21bf6f8", 6),
    "token/ERC20/extensions/ERC4626.sol": ("Phase 1", "99a4cfca17279b77ae945b30cf9f7e87b21bf6f8", 6),
    "token/ERC1155/utils/ERC1155Holder.sol": ("Phase 1", "99a4cfca17279b77ae945b30cf9f7e87b21bf6f8", 6),
    "proxy/Proxy.sol": ("Phase 2", "8fff875589443c607ac4ef2d201a6d8bec5a43c8", 7),
    "proxy/transparent/ProxyAdmin.sol": ("Phase 2", "8fff875589443c607ac4ef2d201a6d8bec5a43c8", 7),
    "access/AccessControl.sol": ("Phase 3", "b027c3541c03348767b62d45721eaa7d50f02b65", 7),
    "access/extensions/AccessControlEnumerable.sol": ("Phase 3", "b027c3541c03348767b62d45721eaa7d50f02b65", 7),
    "access/Ownable2Step.sol": ("Phase 3", "b027c3541c03348767b62d45721eaa7d50f02b65", 7),
    "access/Ownable.sol": ("Phase 3", "b027c3541c03348767b62d45721eaa7d50f02b65", 7),
    "token/ERC721/utils/ERC721Holder.sol": ("Phase 3", "b027c3541c03348767b62d45721eaa7d50f02b65", 8),
    "governance/TimelockController.sol": ("Phase 5", "adbb8c9d27e77452bc2253397908d3d044808e62", 9),
}
if __name__ == "__main__":
    exp = json.load(open(sys.argv[1]))
    seen = {}
    for f in exp["functions"]:
        sp = f["sourcePath"] or ""
        if "lib/openzeppelin-contracts/contracts/" not in sp:
            continue
        rel = sp.split("lib/openzeppelin-contracts/contracts/")[1]
        seen.setdefault((sp, rel), set()).add(f["contractId"])
    for (sp, rel), cids in sorted(seen.items()):
        if rel not in PHASE:
            continue
        ph, c, pg = PHASE[rel]
        for h, dep in {fvlib.sha(x): x for cid in cids for x in deployed(cid, sp)}.items():
            m = cm(dep, OZ, c, "contracts/" + rel)
            v = descent_verdict(OZ, c, "contracts/" + rel, dep) if m and not (m["state"] == "source-identical" or (m.get("statements") or {}).get("state") in ("identical", "imports-only")) else None
            print(f"{rel:55s} {ph} {c[:8]} {stmt(m):35s} descent={v[0] if v else '-'} {(v[1] or '')[:8] if v else ''} {sorted(cids)[:2]}")
