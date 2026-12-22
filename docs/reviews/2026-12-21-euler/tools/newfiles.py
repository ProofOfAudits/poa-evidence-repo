"""Review 2026-12-21 part 2 (2026-12-22): reports for the Euler-owned contracts added in build euler-ddbd443b (oracle
adapters, hook targets, IRMs; completeness/missing-contracts.json). Called from apply.py after repo_scope_misses().

Same rules as the rest of the review (veersec docs/evidence/rules-2026-12-21/README.md):
  S1  a file is in scope only when the report's scope section lists it (file identity: same path beyond the base name,
      or the file declares the named contract) or a quoted folder covers it;
  S2  a repository-level scope (Spearbit 'Repository euler-price-oracle Commit eeb184') is applied by repo_scope_misses;
  C1/C3/C4  only the commits the report states as reviewed for that file count (commit roles, FIXLATER);
  K1/K2  same code at a reviewed commit, else earlier version only with descent, else code not confirmed.
A file no report lists gets an audit-search entry that says what was searched.

Flattened deployed files (no folder) hold several contracts: each node contract is bound on its own (binding
`contracts`) and compared by its contract body (part2lib.contract_body), as check_same_code does.
"""
import copy, json, os, re, sys

from eulib import EV, WEB, SUP, fetch, fvlib, ghapi, deployed, same, stmt, quote_on_page, qsha, descends

sys.path.insert(0, os.path.join(WEB, "docs/evidence/part2-2026-11-28"))
import part2lib  # noqa: E402

EPO, PER, EVC, EVK = "euler-xyz/euler-price-oracle", "euler-xyz/evk-periphery", "euler-xyz/ethereum-vault-connector", "euler-xyz/euler-vault-kit"
CAND = os.path.join(SUP, "candidates")
DATE = "2026-12-22"

# Deployed path prefix -> (repository, prefix to drop). Longest first. A path that still holds lib/ after the prefix is a
# dependency of that repository (S2: not its own file) and is left to the dependency's own reports.
PREFIX = [
    ("dependencies/euler-price-oracle-1/dependencies/ethereum-vault-connector-1.0.1/", EVC),
    ("dependencies/euler-price-oracle-1/lib/ethereum-vault-connector/", EVC),
    ("lib/euler-price-oracle/lib/ethereum-vault-connector/", EVC),
    ("dependencies/euler-price-oracle-1/", EPO),
    ("external/euler-price-oracle/", EPO),
    ("lib/euler-price-oracle/", EPO),
    ("lib/ethereum-vault-connector/", EVC),
    ("lib/euler-vault-kit/", EVK),
]
# Contracts compiled in the repository itself (paths src/...): the repository by the folder, checked by the comparison.
OWN_SRC = [(("src/adapter/", "src/EulerRouter.sol", "src/lib/Governable.sol"), EPO), (("src/HookTarget/", "src/AccessControl/", "src/Integrations/"), PER)]


def repo_of_path(sp):
    for pre, repo in PREFIX:
        if sp.startswith(pre):
            rel = sp[len(pre):]
            return (None, None) if rel.startswith("lib/") or "/lib/" in rel.split("src/", 1)[0] else (repo, rel)
    for pres, repo in OWN_SRC:
        if sp.startswith(pres):
            return repo, sp
    return None, None


# ------------------------------------------------------------------------------------------------ report records
NEW_REPORTS = [
    dict(rid="fv-euler-yaudit-epo-oracle-update", firm="yAudit", title="Euler Price Oracles review (LidoFundamentalOracle, FixedRateOracle, RateProviderOracle)",
         date="2024-09-06", file="Euler_Price_Oracle_yAudit_OracleUpdate_Report.pdf",
         sha="01232e8b4a81819472a929fc81d2632765a2b86e15e5cc30fb5632d608dc2197", commit="8c4aeedd12b987543498b772a081e8cd261072be", page=2,
         quote="the review was limited to the latest commit at the start. This was commit 8c4aeedd12b987543498b772a081e8cd261072be for the EPO repository"),
    dict(rid="fv-euler-yaudit-pendle-oracle", firm="yAudit", title="Euler PendleOracle review", date="2024-09-17",
         file="Euler_Price_Oracle_yAudit_PendleOracle_Report.pdf",
         sha="7d39c9b3fb6603efd3fdfdc3fa4fdf5f105f1e78ef4a500de9734d4b7a32af22", commit="1582bb4c15b907a0256ec9d649b3eef3ca963739", page=2,
         quote="the review was limited to the latest commit, 1582bb4c15b907a0256ec9d649b3eef3ca963739 for the Euler PendleOracle repo"),
    dict(rid="fv-euler-electisec-epo-pr78-79", firm="Electisec", title="Euler-price-oracle PR#78 and PR#79 review", date="2025-02-18",
         file="Euler_Price_Oracle_Electisec_Report.pdf",
         sha="9157a5f9d2f00817d5df0bb733cd8e4aba27478daba19b75d7cf4d3803bbbdae", commit="82011641e57cc6623fb841611152e85a56df9b63", page=2,
         quote="This was commit 82011641e57cc6623fb841611152e85a56df9b63 for PR#78"),
]
URL = "https://raw.githubusercontent.com/euler-xyz/euler-price-oracle/63f20a44d2b2c15d186101850ed62d5a6215e4a9/audits/"


def add_records(A):
    d = A.doc(A.SUPP)
    tmpl = json.load(open(os.path.join(CAND, "euler-openzeppelin-epo.json")))
    for x in NEW_REPORTS:
        if any(r["id"] == x["rid"] for r in d["reports"]):
            continue
        assert quote_on_page(x["sha"], x["page"], x["quote"]), x["rid"]
        c = {"documentSha256": x["sha"], "locator": f"page:{x['page']};section:Review Summary", "page": x["page"], "quote": x["quote"], "quoteSha256": qsha(x["quote"])}
        url = URL + x["file"]
        k = copy.deepcopy(tmpl)
        k["ingestionId"] = f"review-2026-12-21-euler-{x['rid']}"
        k["origin"].update({"url": url, "fetchedAt": "2026-12-22T00:00:00Z", "contentSha256": x["sha"], "discoveredVia": "github:euler-xyz/euler-price-oracle audits/"})
        k["report"].update({"title": x["title"], "firmName": x["firm"], "publishedAt": None, "reportUri": url})
        k["reviewedCode"].update({"repositoryUrl": f"https://github.com/{EPO}", "reviewedCommit": x["commit"]})
        k["claims"] = [{"claimId": "reviewed-revision", "kind": "reviewed_revision", "target": x["commit"],
                        "statement": f"The report states this revision of {EPO} as the one the review was limited to.",
                        "sourceLocation": c, "evidenceLevel": "ai_extracted", "notes": None}]
        for b in k.get("blockers", []):
            if "claimId" in b:
                b["claimId"] = "reviewed-revision"
        cp = f"euler-{x['rid'][len('fv-euler-'):]}.json"
        with open(os.path.join(CAND, cp), "w") as f:
            json.dump(k, f, indent=1, ensure_ascii=False)
            f.write("\n")
        base = next(r for r in d["reports"] if r["id"] == "fv-euler-openzeppelin-epo")
        d["reports"].append({"id": x["rid"], "protocolId": "euler", "firm": x["firm"], "title": x["title"],
                             "dateLabel": f"review dated {x['date']} · euler-price-oracle", "url": url, "sha256": x["sha"],
                             "reviewedCommit": x["commit"], "candidatePath": f"/evidence/supplements/candidates/{cp}", "gates": base["gates"],
                             "reviewedVersion": f"euler-price-oracle: {x['commit'][:10]}", "textExtractor": base["textExtractor"],
                             "note": f"Added in review 2026-12-21 (part 2, {DATE}) with the oracle adapters of build euler-ddbd443b."})
        A.LOG.append({"record": x["rid"], "added": True, "why": "new report of the euler-price-oracle audits/ folder that lists a file of the new build"})


# ------------------------------------------------------------------------------------------------ scope tables (S1)
# document prefix -> (record id, repository, page, section, {repo path: quote}, file label, basis, reviewed commits or None
# for every reviewed commit of the document, why). The quote is the file's own entry in the scope section.
def _tree(names):
    return {p: os.path.basename(p) for p in names}


EPO_CORE = ["src/EulerRouter.sol", "src/adapter/BaseAdapter.sol", "src/adapter/CrossAdapter.sol", "src/adapter/chainlink/ChainlinkOracle.sol",
            "src/adapter/chronicle/ChronicleOracle.sol", "src/adapter/lido/LidoOracle.sol", "src/adapter/pyth/PythOracle.sol",
            "src/adapter/redstone/RedstoneCoreOracle.sol", "src/lib/Governable.sol"]
OMNISCIA = {"src/adapter/BaseAdapter.sol": (10, "src/adapter/BaseAdapter.sol (BAR)"), "src/adapter/chainlink/ChainlinkOracle.sol": (10, "src/adapter/chainlink/ChainlinkOracle.sol (COE)"),
            "src/adapter/chronicle/ChronicleOracle.sol": (10, "src/adapter/chronicle/ChronicleOracle.sol (COL)"), "src/EulerRouter.sol": (10, "src/EulerRouter.sol (ERR)"),
            "src/lib/Governable.sol": (10, "src/lib/Governable.sol (GEL)"), "src/adapter/lido/LidoOracle.sol": (10, "src/adapter/lido/LidoOracle.sol (LOE)"),
            "src/adapter/pyth/PythOracle.sol": (10, "src/adapter/pyth/PythOracle.sol (POE)"), "src/adapter/redstone/RedstoneCoreOracle.sol": (11, "src/adapter/redstone/RedstoneCoreOracle.sol (RCO)")}
TABLES = [
    # ChainSecurity, Price Oracles: 'All files in the ./src/ folder were in scope.' (Scope 2.1, page 5), versions a89b2a4 and e6e8799 (C4 'After Intermediate Report').
    dict(doc="5b8c5c7a", rid="fv-euler-chainsecurity-epo", repo=EPO, folder="src/", page=5, section="Scope", quote="All files in the ./src/ folder were in scope.",
         file="./src/", basis="scope-folder", why="ChainSecurity's Price Oracles assessment: 'All files in the ./src/ folder were in scope.' (Scope, page 5)"),
    dict(doc="c51c98ea", rid="fv-euler-openzeppelin-epo", repo=EPO, files=_tree(EPO_CORE), page=4, section="Scope", basis="scope-list", commits=["eeb1847df7d9d58029de37225dabf963bf1a65e6"],
         why="OpenZeppelin's Price Oracle Audit lists the file in its Scope (page 4: 'We audited the euler-xyz/euler-price-oracle repository at commit eeb1847'); the file declares the listed contract"),
    dict(doc="a2951d73", rid="fv-euler-omniscia-epo", repo=EPO, files={p: q for p, (_, q) in OMNISCIA.items()}, pages={p: pg for p, (pg, _) in OMNISCIA.items()}, section="Scope",
         basis="scope-list", why="Omniscia's EVK Price Oracles audit lists the file under Target Contracts Assessed (Scope, pages 10-11)"),
    dict(doc="b8956f43", rid="fv-euler-yaudit-evc-evk-epo", repo=EPO, files=_tree(EPO_CORE), page=11, section="Scope", basis="scope-list",
         commits=["416d131f79e66bc54574194ea922bce232ce398c"],
         why="yAudit's EVC, EVK and Price Oracle review lists the file under 'Price oracle repo: src' (Scope, page 11), reviewed at 416d131f for the EPO repo (page 8)"),
    dict(doc="01232e8b", rid="fv-euler-yaudit-epo-oracle-update", repo=EPO, page=2, section="Scope", basis="scope-list",
         files=_tree(["src/adapter/lido/LidoFundamentalOracle.sol", "src/adapter/fixed/FixedRateOracle.sol", "src/adapter/rate/RateProviderOracle.sol"]),
         why="yAudit's Euler Price Oracles review lists the file in its scope at commit 8c4aeedd (page 2)"),
    dict(doc="7d39c9b3", rid="fv-euler-yaudit-pendle-oracle", repo=EPO, page=2, section="Scope", basis="scope-list",
         files={"src/adapter/pendle/PendleOracle.sol": "src/adapter/pendle/PendleOracle.sol"},
         why="yAudit's Euler PendleOracle review lists src/adapter/pendle/PendleOracle.sol in its scope at commit 1582bb4c (page 2)"),
    dict(doc="9157a5f9", rid="fv-euler-electisec-epo-pr78-79", repo=EPO, page=2, section="Scope", basis="scope-list", commits=["82011641e57cc6623fb841611152e85a56df9b63"],
         files={"src/adapter/pendle/PendleUniversalOracle.sol": "src/adapter/pendle/PendleUniversalOracle.sol"},
         why="Electisec's euler-price-oracle PR#78 and PR#79 review lists src/adapter/pendle/PendleUniversalOracle.sol in its scope, reviewed at 82011641 for PR#78 (page 2)"),
    # BailSec, Euler Auxiliary: the Project Details table (page 3) lists ChainlinkInfrequentOracleXStocks.sol at euler-price-oracle 6055a513.
    # The repository holds it as ChainlinkInfrequentOraclXStocks.sol (the file declares ChainlinkInfrequentOracleXStocks); 78a9d56e renamed it.
    dict(doc="36cc7d8b", rid="fv-euler-bailsec-swapverifier", repo=EPO, page=3, section="Project Details", basis="renamed-file",
         commits=["6055a513adb688919ff40c09c9ec46b35df73499"],
         files={"src/adapter/chainlink/ChainlinkInfrequentOraclXStocks.sol": "ChainlinkInfrequentOracleXStocks.sol"},
         renamed={"src/adapter/chainlink/ChainlinkInfrequentXStocksOracle.sol": ("src/adapter/chainlink/ChainlinkInfrequentOraclXStocks.sol",
                  "de566fd1 (to ChainlinkInfrequentOracleXStocks.sol) and 78a9d56e (to ChainlinkInfrequentXStocksOracle.sol)")},
         why="BailSec's Euler Auxiliary audit lists ChainlinkInfrequentOracleXStocks.sol at euler-price-oracle 6055a513 (Project Details, page 3); "
             "the file at 6055a513 is src/adapter/chainlink/ChainlinkInfrequentOraclXStocks.sol and declares that contract; git renamed it to "
             "ChainlinkInfrequentOracleXStocks.sol in de566fd1 ('fix typo in xStocks oracle file name') and to ChainlinkInfrequentXStocksOracle.sol "
             "in 78a9d56e ('rename xStocks oracle contract')"),
    # yAudit, EVK Custom Liquidator & Selector Access Control: the files of page 4, at 6c74e21 (rule C3, commit-scope.v1.json).
    dict(doc="f4b7d4d6", rid="fv-euler-yaudit-selector-access-control", repo=PER, page=4, section="Scope", basis="scope-list",
         commits=["6c74e21ead5074df9125b1511d4613b92172bfc1"],
         files=_tree(["src/HookTarget/BaseHookTarget.sol", "src/HookTarget/HookTargetAccessControl.sol", "src/AccessControl/SelectorAccessControl.sol"]),
         why="yAudit's EVK Custom Liquidator & Selector Access Control review lists the file (Scope, page 4) for the 6c74e21 review of 'the Custom Liquidators and Selector Access Control features' (page 3)"),
]


def table_hits(A, repo, rel):
    """[(table, sha, reviewed path, citation)] of the scope tables that cover repo:rel."""
    out = []
    for t in TABLES:
        if t["repo"] != repo:
            continue
        sha = A.fullsha(t["doc"])
        rp = rel
        if t.get("renamed") and rel in t["renamed"]:
            rp = t["renamed"][rel][0]
        if "folder" in t:
            if not rel.startswith(t["folder"]):
                continue
            q, pg = t["quote"], t["page"]
        elif rp in t["files"]:
            q, pg = t["files"][rp], (t.get("pages") or {}).get(rp, t.get("page"))
        else:
            continue
        out.append((t, sha, rp, A.cit(sha, pg, q, t["section"])))
    return out


# ------------------------------------------------------------------------------------------------ flattened files
def _git_versions(repo, rp):
    r = part2lib.Repos()
    log = r.git(repo, "log", "--all", "--format=%H", "--", rp)
    return r, (log.decode().split() if log else [])


def body_same(a, b, node):
    x, y = part2lib.contract_body(a, node), part2lib.contract_body(b, node)
    if x is None or y is None:
        return None
    c = fvlib.compare(x, y)
    return c


def flat_cm(dep, rv, commit, repo, rp, c):
    m = fvlib.code_match(dep, rv, commit, repo, rp)
    m["statements"] = {"state": c["state"], "changed": c["changed"]}
    return m


def flat_recheck(A, t, sha, sp, cid, node, repo, rp, citation, why):
    """Status of node contract `node` of the flattened file sp, compared by its body with repo:rp at the table's reviewed commits."""
    dep = deployed(cid, sp)[0]
    commits = t.get("commits") or [c for c, _ in A.reviewed_commits(sha, sp) if len(c) == 40]
    kept = []
    for c in commits:
        ok4, why4 = A.c4_ok(sha, c, repo, rp)  # rule C4: a fix-check commit counts only when the report names every change
        if not ok4:
            A.C4_LOG.append({"documentSha256": sha, "commit": c, "sourcePath": sp, "repo": repo, "repoPath": rp, "reason": why4})
            continue
        if not A.rules1221.allowed(sha, c, sp, rp)[0]:  # rule C3: the phase that lists the node contract's file
            continue
        kept.append(c)
    best = None
    for c in kept:
        rv = fetch(repo, c, rp)
        if rv is None:
            continue
        cmp_ = body_same(rv, dep, node)
        if cmp_ is None:
            continue
        k = (0 if cmp_["state"] in ("identical", "imports-only") else 1, cmp_["changed"])
        if best is None or k < best[0]:
            best = (k, c, rv, cmp_)
    base = {"protocolId": "euler", "documentSha256": sha, "sourcePath": sp, "contractIds": [cid], "contracts": [node]}
    rul = A.doc(A.SUPP).setdefault("creditRulings", [])
    if best is None:
        return None
    _, c, rv, cmp_ = best
    m = flat_cm(dep, rv, c, repo, rp, cmp_)
    if best[0][0] == 0:
        rul.insert(0, {**base, "ruling": "compared", "codeMatch": m,
                       "note": f"{why}. The deployed source is a single flattened file; its {node} contract has the same code as {node} in {repo}@{c[:8]} ({rp}), a commit the report states it reviewed."})
        return "same code"
    r, versions = _git_versions(repo, rp)
    hit = next((v for v in versions if (lambda f: f is not None and (body_same(f, dep, node) or {}).get("state") in ("identical", "imports-only"))(fetch(repo, v, rp))), None)
    if hit and descends(repo, c, hit):
        n = (f"{why}. The deployed source is a single flattened file; its {node} contract differs from {node} at the reviewed commit {c[:8]} "
             f"({cmp_['changed']} normalized statements differ). Its version ({hit[:8]}) descends from {c[:8]}: Audited earlier version.")
        rul.insert(0, {**base, "ruling": "weak", "reason": "earlier-version", "note": n})
        rul.insert(0, {**base, "ruling": "compared", "codeMatch": m, "note": n})
        return "earlier version"
    n = (f"{why}. The deployed source is a single flattened file; its {node} contract differs from {node} at the reviewed commit {c[:8]} "
         f"({cmp_['changed']} normalized statements differ), and no public commit that descends from {c[:8]} holds the deployed {node}: Audit found, code not confirmed.")
    rul.insert(0, {**base, "ruling": "compared", "codeMatch": m, "note": n})
    return "code not confirmed"


# ------------------------------------------------------------------------------------------------ no report
SEARCHED = ("Searched 2026-12-22: the held Euler reports (60), the audits/ folders of euler-xyz/euler-price-oracle (12 reports) and "
            "euler-xyz/evk-periphery (25 reports), and GitHub code search of the euler-xyz organization for the file and contract name.")
NO_REPORT = {
    "src/adapter/chainlink/ChainlinkInfrequentOracle.sol": "ChainlinkInfrequentOracle.sol: no report lists it. BailSec's Euler Auxiliary audit names it only as the base of the in-scope ChainlinkInfrequentOracleXStocks ('an extension which is added towards the ChainlinkInfrequentOracle contract', page 5), which is not a scope statement (S1).",
    "src/adapter/ondo/OndoOracle.sol": "OndoOracle.sol: no report names it.",
    "src/adapter/idle/IdleTranchesOracle.sol": "IdleTranchesOracle.sol: no report names it.",
    "src/Integrations/Idle-Fasanara/HookTarget.sol": "src/Integrations/Idle-Fasanara/HookTarget.sol (added in evk-periphery 9725b2e 'feat: contracts for Idle-Fasanara integration'): no report names it.",
    "HookTargetAccessControlKeyring": "HookTargetAccessControlKeyring (evk-periphery src/HookTarget/HookTargetAccessControlKeyring.sol, documented in docs/hook-target-access-control-keyring.md): no report names it.",
    "IRMFixedCyclicalBinaryMonthly": "IRMFixedCyclicalBinaryMonthly (evk-periphery, added in 5cf673f 'feat: IRMFixedCyclicalBinaryMonthly'): no report names it.",
}
REDSTONE = ("{f}: RedStone's evm-connector, vendored by euler-price-oracle under lib/redstone-oracles-monorepo. It is third-party library code: "
            "every Euler report that covers the price oracles leaves ./lib/ out ('Any contracts not in ./src/, in particular the ./lib/ folder is out of scope', "
            "ChainSecurity, page 5). RedStone's own audits were not searched in this review.")


def search(A, sp, cids, summary):
    """Audit-search entry for this path and these contracts only."""
    A.add_search(sp, cids, summary, set())
    A.doc(A.SEARCH)["searches"][-1].update({"contractIds": sorted(cids), "matchPaths": True, "searchedAt": DATE})


EVCUTIL = "lib/ethereum-vault-connector/src/utils/EVCUtil.sol"
CS_EVC = "69ca4747"  # ChainSecurity's EVC report, a catalog report bound by the catalog's reportBindingPath


def evc_tables(A):
    """Scope entries for src/utils/EVCUtil.sol of the EVC repository, taken from the full reviews that already cover the
    non-flattened copy (same citation, file and basis). Diff-only reviews (rule S4) are left out."""
    out = []
    for b in A.doc(A.SUPP)["bindings"]:
        sha = b["citation"]["documentSha256"]
        if b.get("protocolId") != "euler" or b["sourcePath"] != EVCUTIL or b.get("basis") not in ("scope-list", "scope-folder") or sha[:8] in A.DIFF_ONLY:
            continue
        out.append(dict(doc=sha[:8], rid=b["reportId"], repo=EVC, files={"src/utils/EVCUtil.sol": b["file"]}, basis=b["basis"], citation=b["citation"],
                        why=f"The report covers src/utils/EVCUtil.sol of ethereum-vault-connector (page {b['citation']['page']}: '{b['citation']['quote']}'), "
                            "as for the non-flattened EVCUtil.sol of the other contracts"))
    return out


def evcutil_catalog_report(A):
    """New contracts' EVCUtil.sol copies that ChainSecurity's EVC catalog report covers: compare them at its reviewed commits."""
    sha = next(r["sha256"] for f in A.EXPORT["functions"] for s in f["sources"] for r in [s["report"]] if r["sha256"].startswith(CS_EVC))
    rows = {}
    for f in A.EXPORT["functions"]:
        if f["protocolId"] == "euler" and f["contractId"].startswith("euler-x-") and f["sourcePath"].endswith("src/utils/EVCUtil.sol") \
                and not part2lib.flattened(f["sourcePath"]) and any(s["report"]["sha256"] == sha and not s.get("codeMatch") for s in f["sources"]):
            rows.setdefault(f["sourcePath"], set()).add(f["contractId"])
    for sp, cids in sorted(rows.items()):
        A.recheck(sha, sp, sorted(cids), EVC, "src/utils/EVCUtil.sol",
                  f"Added in review 2026-12-21 (part 2, {DATE}): ChainSecurity's EVC report covers src/utils/EVCUtil.sol (catalog binding); compared at its reviewed commits.",
                  "S1", "not-compared", rel_override="src/utils/EVCUtil.sol")


OZU = {"AccessControlUpgradeable": "lib/openzeppelin-contracts-upgradeable/contracts/access/AccessControlUpgradeable.sol",
       "AccessControlEnumerableUpgradeable": "lib/openzeppelin-contracts-upgradeable/contracts/access/extensions/AccessControlEnumerableUpgradeable.sol"}


def oz_flattened(A, sp, node, cid):
    """An OpenZeppelin upgradeable contract inside a flattened file gets the credits of the non-flattened copy of the
    same library file in this build (library-same-version binding and its rulings), when its contract body has the same
    normalized code as that copy. Returns the number of bindings added."""
    lib = OZU.get(node)
    if not lib:
        return 0
    dep = deployed(cid, sp)[0]
    twins = [f["contractId"] for f in A.EXPORT["functions"] if f["protocolId"] == "euler" and f["sourcePath"] == lib]
    twin = next((t for t in sorted(set(twins)) if (body_same(deployed(t, lib)[0], dep, node) or {}).get("state") in ("identical", "imports-only")), None)
    if twin is None:
        return 0
    d = A.doc(A.SUPP)
    n = 0
    for b in [b for b in d["bindings"] if b.get("protocolId") == "euler" and b["sourcePath"] == lib and (not b.get("contractIds") or twin in b["contractIds"])]:
        sha = b["citation"]["documentSha256"]
        rul = [r for r in d.get("creditRulings", []) if r.get("protocolId") == "euler" and r["documentSha256"] == sha and r["sourcePath"] == lib
               and (not r.get("contractIds") or twin in r["contractIds"])]
        if any(r["ruling"] == "withdrawn" for r in rul):
            continue
        why = (f"The flattened file holds OpenZeppelin {node}; its contract body has the same normalized code as {lib} of {twin} in this "
               f"build, so it gets that file's library credit. Added in review 2026-12-21 (part 2, {DATE}).")
        nb = {k: v for k, v in b.items() if k not in ("contractIds", "codeMatch")}
        nb.update({"sourcePath": sp, "contractIds": [cid], "contracts": [node], "note": (b.get("note") or "") + " " + why})
        d["bindings"].append(nb)
        for r in rul:
            nr = {k: v for k, v in r.items() if k not in ("contractIds", "codeMatch")}
            if nr["ruling"] == "compared":
                continue
            nr.update({"sourcePath": sp, "contractIds": [cid], "contracts": [node], "note": r["note"] + " " + why})
            d["creditRulings"].insert(0, nr)
        A.log(sp, [cid], "library", "no-report", "inferred" if any(r.get("reason") == "inferred" for r in rul) else "library credit", why)
        n += 1
    return n


def run(A):
    add_records(A)
    evcutil_catalog_report(A)
    evc = evc_tables(A)
    rows = {}
    for f in A.EXPORT["functions"]:
        if f["protocolId"] == "euler" and f["contractId"].startswith("euler-x-") and f["group"] == "no-report":
            rows.setdefault(f["sourcePath"], {}).setdefault(f["nodeContract"], set()).add(f["contractId"])
    bound = {(b["citation"]["documentSha256"], b["sourcePath"]) for b in A.doc(A.SUPP)["bindings"] if b.get("protocolId") == "euler"}
    for sp, nodes in sorted(rows.items()):
        cids = sorted(set().union(*nodes.values()))
        if part2lib.flattened(sp):
            for node, ncs in sorted(nodes.items()):
                for cid in sorted(ncs):
                    for rp_repo in (EPO, PER, EVC):
                        hits = []
                        for t in TABLES + evc:
                            if t["repo"] != rp_repo or "files" not in t:
                                continue
                            for rp, q in t["files"].items():
                                if os.path.basename(rp) == f"{node}.sol":
                                    sha = A.fullsha(t["doc"])
                                    hits.append((t, sha, rp, t.get("citation") or A.cit(sha, (t.get("pages") or {}).get(rp, t.get("page")), q, t["section"])))
                        for t, sha, rp, c in hits:
                            st = flat_recheck(A, t, sha, sp, cid, node, rp_repo, rp, c, t["why"])
                            if st is None:
                                continue
                            b = A.add_binding(t["rid"], sp, [cid], t["files"][rp] if t["basis"] != "scope-folder" else t["file"], c, t["basis"],
                                              f"{t['why']}. Added in review 2026-12-21 (part 2, {DATE}): node contract {node} of the flattened file, compared by its contract body.")
                            b["contracts"] = [node]
                            A.log(sp, [cid], "S1", "no-report", st, f"{t['why']} ({node})")
                for cid in sorted(ncs):
                    oz_flattened(A, sp, node, cid)
                if node in NO_REPORT:
                    search(A, sp, ncs, NO_REPORT[node] + " " + SEARCHED)
            continue
        repo, rel = repo_of_path(sp)
        if "redstone-oracles-monorepo" in sp:
            search(A, sp, cids, REDSTONE.format(f=os.path.basename(sp)))
            continue
        if repo is None:
            continue
        hits = table_hits(A, repo, rel)
        n = 0
        for t, sha, rp, c in hits:
            if (sha, sp) in bound:
                continue
            ok = [x for x in (t.get("commits") or [cc for cc, _ in A.reviewed_commits(sha, sp) if len(cc) == 40]) if fetch(repo, x, rp) is not None]
            if not ok:
                continue  # the file is not in the reviewed tree (a folder scope covers only files that exist there)
            note = f"{t['why']}. Added in review 2026-12-21 (part 2, {DATE})."
            if t.get("renamed") and rel in t["renamed"]:
                note += f" The deployed file is {rel}; git records the renames from {rp} in {t['renamed'][rel][1]}."
            A.add_binding(t["rid"], sp, cids, t["file"] if t["basis"] == "scope-folder" else os.path.basename(rp), c, t["basis"], note)
            bound.add((sha, sp))
            A.recheck(sha, sp, cids, repo, rp, f"Added in review 2026-12-21 (part 2, {DATE}): {t['why']}.", "S1", "no-report",
                      only=t.get("commits"), rel_override=rel if rp != rel else None)
            n += 1
        key = sp if sp in NO_REPORT else next((k for k in NO_REPORT if rel == k), None)
        if not n and key:
            search(A, sp, cids, NO_REPORT[key] + " " + SEARCHED)
