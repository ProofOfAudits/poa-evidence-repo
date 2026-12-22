"""Add the Euler-owned contracts the vaults and routers reach at the pinned block (missing-contracts.json) to
scripts/catalog-sources/euler.json, by rule D1 of veersec docs/evidence/rules-2026-12-21 (the protocol's own code:
euler-price-oracle, euler-vault-kit and evk-periphery files, also when a curator deployed or vendored them), one entry
per code class. Third-party code and contracts without verified source go to notIncluded by category (D2).

Idempotent: entries this script added before (key prefix euler-x-) are replaced. Run from the repository root:
  python3 docs/protocol-status/euler/completeness/gen_config.py
"""
import json, os, re, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
CFG = os.path.join(ROOT, "scripts/catalog-sources/euler.json")
MISSING = json.load(open(os.path.join(HERE, "missing-contracts.json")))
SOURCE = ("https://github.com/ProofOfAudits/poa-evidence-repo/blob/protocol/9-euler/docs/protocol-status/euler/completeness/"
          "missing-contracts.json (vault oracle, interestRateModel and hookConfig of the 897 EVault proxies; ConfigSet and "
          "FallbackOracleSet of every EulerRouter, getConfiguredOracle and fallbackOracle at block 26,392,435; CrossAdapter legs; "
          "two providers)")
# Compilation targets of Euler code (D1). Flattened files and root builds were checked by name and contract against the
# euler-xyz repositories (euler-price-oracle, evk-periphery, euler-vault-kit) on 2026-12-22.
OWN = re.compile(r"^((lib/|dependencies/|external/)(euler-price-oracle|evk-periphery|euler-vault-kit)(-\d+)?/|src/adapter/(CrossAdapter|chainlink/|fixed/)|"
                 r"src/HookTarget/|src/Integrations/Idle-Fasanara/|RateProviderOracle\.sol:|HookTargetAccessControlKeyring\.sol:|"
                 r"IRMFixedCyclicalBinaryMonthly\.sol:|HookTargetAccessControl_flat\.sol:)")


def slug(target):
    name = target.split(":")[1]
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"(?<!^)(?=[A-Z][a-z])", "-", name).lower()).strip("-")


def main():
    cfg = json.load(open(CFG))
    cfg["contracts"] = [c for c in cfg["contracts"] if not c["key"].startswith("euler-x-")]
    cfg["instanceEnumerations"] = [e for e in cfg.get("instanceEnumerations", []) if not e["id"].startswith("x-")]
    have = {c["address"].lower() for c in cfg["contracts"]}
    members = collections.defaultdict(list)
    for a in MISSING["addresses"]:
        if a["classIndex"] is not None:
            members[a["classIndex"]].append(a)
    used = collections.Counter()
    own_n = third_n = 0
    third = collections.Counter()
    for cl in MISSING["classes"]:
        ms = members[cl["index"]]
        if not OWN.match(cl["target"]):
            third[cl["target"].split(":")[1]] += len(ms)
            third_n += len(ms)
            continue
        own_n += len(ms)
        base = slug(cl["target"])
        used[base] += 1
        key = f"euler-x-{base}-{used[base]}"
        sample = cl["sample"].lower()
        reasons = sorted({r for m in ms for r in m["reachedAs"]})
        note = (f"Reached at the pinned block through the Euler vaults and routers ({', '.join(reasons)}); not in the address book. "
                f"Euler code (rule D1): compilation target {cl['target']}, compiler {cl['compiler']}.")
        e = {"key": key, "address": sample, "storage": "self", "deploymentNote": note, "compilationTarget": cl["target"]}
        if len(ms) == 1:
            e["role"] = "direct contract"
        else:
            e["role"] = "instance class"
            e["instances"] = {"enumeration": f"x-{key[8:]}"}
            e["sampleNote"] = (f"{len(ms)} contracts reached at the pinned block have this sample's runtime outside the sample's immutable "
                               "ranges (constructor parameters such as base, quote and feed); each is checked on two providers.")
            cfg["instanceEnumerations"].append({
                "id": f"x-{key[8:]}", "note": f"Contracts with the code of {cl['target']} reached at the pinned block (missing-contracts.json class {cl['index']}).",
                "list": {"static": sorted(m["address"] for m in ms), "source": SOURCE}, "compare": "outside-immutables", "storeRuntime": "hash"})
        assert sample not in have, sample
        cfg["contracts"].append(e)
    unverified = [a for a in MISSING["addresses"] if a["classIndex"] is None]
    ni = [x for x in cfg["notIncluded"] if not x["item"].startswith(("Oracle adapters, hook targets", "Third-party oracles", "Contracts the vaults and routers reach without", "Liquidators and other contracts that call"))]
    ni.append({"item": "Liquidators and other contracts that call the Euler contracts",
               "reason": "They call the vaults; the included Euler code does not call them, so they are not part of the protocol's code path (rule D1)."})
    ni.append({"item": "Third-party oracles, hooks and wrappers configured per vault or router",
               "reason": (f"{third_n} contracts of {len(third)} other projects (rule D2): "
                          + ", ".join(f"{k} {v}" for k, v in sorted(third.items(), key=lambda x: (-x[1], x[0])))
                          + ". They are listed with addresses in docs/protocol-status/euler/completeness/missing-contracts.json.")})
    ni.append({"item": "Contracts the vaults and routers reach without verified source",
               "reason": (f"{len(unverified)} contracts are verified on neither Sourcify nor as a same-code twin of a verified contract "
                          "(runtime compared outside the immutable ranges); listed in missing-contracts.json.")})
    cfg["notIncluded"] = ni
    cfg["limitations"] = [l for l in cfg["limitations"] if not (isinstance(l, str) and l.startswith("Not included in this build"))] + [
        f"Oracle adapters, hook targets and IRMs the vaults and routers reach at the pinned block: {own_n} contracts of Euler code in "
        f"{sum(1 for c in MISSING['classes'] if OWN.match(c['target']))} code classes are included; third-party and unverified ones are not (notIncluded)."]
    if {"computed": "not-included"} not in cfg["limitations"]:
        cfg["limitations"].append({"computed": "not-included"})
    with open(CFG, "w") as f:
        json.dump(cfg, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print("own", own_n, "third", third_n, "unverified", len(unverified), "entries", sum(1 for c in cfg["contracts"] if c["key"].startswith("euler-x-")))


if __name__ == "__main__":
    main()
