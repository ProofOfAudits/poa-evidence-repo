"""Compare Across deployed files with full-scope review versions (rule 1 fallbacks)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from arbcmp import fetch, deployed, fvlib

ITEMS = [
    # (contractId, deployed sourcePath, repo, commit, repoPath, label)
    ("acrossv3-ethereum-spokepool-2b8e84", "contracts/spoke-pools/SpokePool.sol", "across-protocol/contracts-v2", "c01d48cdb2e72812b6b9780fe215d44faced50ba", "contracts/SpokePool.sol", "uma-2023"),
    ("acrossv3-ethereum-spokepool-2b8e84", "contracts/spoke-pools/SpokePool.sol", "across-protocol/contracts-v2", "bf03255cbd1db3045cd2fbf1580f24081f46b43a", "contracts/SpokePool.sol", "uma-2022"),
    ("acrossv3-counterfactual-beacon-proxy", "node_modules/@openzeppelin/contracts/proxy/Proxy.sol", "OpenZeppelin/openzeppelin-contracts", "8fff875589443c607ac4ef2d201a6d8bec5a43c8", "contracts/proxy/Proxy.sol", "oz50-p2"),
    ("acrossv3-counterfactualbeacon-ea2a49", "node_modules/@openzeppelin/contracts/proxy/utils/UUPSUpgradeable.sol", "OpenZeppelin/openzeppelin-contracts", "8fff875589443c607ac4ef2d201a6d8bec5a43c8", "contracts/proxy/utils/UUPSUpgradeable.sol", "oz50-p2"),
    ("acrossv3-counterfactual-beacon-proxy", "node_modules/@openzeppelin/contracts/proxy/Proxy.sol", "OpenZeppelin/openzeppelin-contracts", "c64a1edb67b6e3f4a15cca8909c9482ad33a02b0", "contracts/proxy/Proxy.sol", "oz54-base"),
    ("acrossv3-counterfactualbeacon-ea2a49", "node_modules/@openzeppelin/contracts/proxy/utils/UUPSUpgradeable.sol", "OpenZeppelin/openzeppelin-contracts", "c64a1edb67b6e3f4a15cca8909c9482ad33a02b0", "contracts/proxy/utils/UUPSUpgradeable.sol", "oz54-base"),
]

if __name__ == "__main__":
    out = []
    for cid, sp, repo, commit, rp, label in ITEMS:
        deps = deployed(cid, sp)
        rv = fetch(repo, commit, rp)
        for dep in deps:
            cm = None if rv is None else fvlib.code_match(dep, rv, commit, repo, rp)
            out.append({"contractId": cid, "sourcePath": sp, "label": label, "codeMatch": cm})
            print(label, cid, sp, None if cm is None else (cm["state"], cm["statements"], cm["changedLines"]))
        if not deps:
            print("NO DEPLOYED", cid, sp)
    json.dump(out, open(os.path.join(os.path.dirname(__file__), "acrosscmp.json"), "w"), indent=1)
