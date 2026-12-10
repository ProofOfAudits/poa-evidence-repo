"""Review 2026-12-10 g4: apply the owner-approved rules of 2026-12-09 to the g4 protocols.

Run from a clean checkout of the evidence repo main (EV, default ./ev): every touched supplement is first restored
from origin/main, so the script is idempotent. Helpers in g4lib.py; rule-2 descent results in rule2.json.
"""
import json, os, subprocess, sys, copy
from g4lib import *

RULE = {
    1: "Rule 1 (diff-only reviews, owner-approved 2026-12-09)",
    2: "Rule 2 (earlier version needs descent, owner-approved 2026-12-09)",
    3: "Rule 3 (scope only from a scope section, owner-approved 2026-12-09)",
    4: "Rule 4 (direct imports only, owner-approved 2026-12-09)",
    5: "Rule 5 (fix-review commits, owner-approved 2026-12-09)",
    6: "Rule 6 (library diff audits, owner-approved 2026-12-09)",
}
TOUCHED = set()
FILES = {}


def restore(name):
    p = os.path.join("data/supplements", name)
    subprocess.run(["git", "-C", EV, "checkout", "origin/main", "--", p], check=True)


def doc(name):
    if name not in FILES:
        restore(name)
        raw = open(os.path.join(SUP, name)).read()
        FILES[name] = (load(name), indent_of(name), "\\u" in raw)
    TOUCHED.add(name)
    return FILES[name][0]


def flush():
    for name, (d, ind, asc) in FILES.items():
        save(name, d, ind, asc)


def cit(sha, page, quote, section):
    return {"documentSha256": sha, "locator": f"page:{page};section:{section}", "page": page, "quote": quote,
            "quoteSha256": qsha(quote), "section": section}


def check_quote(c):
    pg = pages(c["documentSha256"])
    import re
    N = lambda s: re.sub(r"[^a-z0-9]", "", s.lower().replace("ﬁ", "fi").replace("ﬂ", "fl"))
    t = pg[0] if len(pg) == 1 else pg[c["page"] - 1]
    assert N(c["quote"]) in N(t), (c["documentSha256"][:10], c["page"], c["quote"][:80])


def ruling(pid, sha, sp, kind, note, reason=None, cids=None):
    r = {"protocolId": pid, "documentSha256": sha, "sourcePath": sp}
    if cids:
        r["contractIds"] = sorted(cids)
    r["ruling"] = kind
    if reason:
        r["reason"] = reason
    r["note"] = note
    return r


def drop_rulings(d, sha, sp, cids=None, kinds=("weak",)):
    keep, n = [], 0
    for r in d.get("creditRulings", []):
        if r["documentSha256"] == sha and r["sourcePath"] == sp and r["ruling"] in kinds and (cids is None or not r.get("contractIds") or set(r["contractIds"]) & set(cids)):
            n += 1
            continue
        keep.append(r)
    d["creditRulings"] = keep
    return n


def stmt(c):
    return f"{c['statements']['changed']} normalized statements differ" if c["statements"]["state"] == "differs" else "same code"


LOG = []  # per-change log rows: (protocol, sourcePath, contractIds, rule, change)


def log(pid, sp, cids, rule, change):
    LOG.append({"protocolId": pid, "sourcePath": sp, "contractIds": sorted(cids) if cids else None, "rule": rule, "change": change})


# ============================================================================================== llamapay
def llamapay():
    pid = "llamapay"
    d = doc("full-version-llamapay.v1.json")
    rep = d["reports"][0]
    sha = rep["sha256"]
    q = "In the following, we show the Git repositories of the reviewed files and the commit hash value used in this audit. • https://github.com/LlamaPay/llamapay.git (527ece9)"
    c = cit(sha, 4, q, "1.1 About LlamaPay (reviewed repository)")
    check_quote(c)
    R, C = "LlamaPay/llamapay", rep["reviewedCommit"]
    files = [("contracts/LlamaPay.sol", ["llamapay-stream"]), ("contracts/fork/BoringBatchable.sol", ["llamapay-stream"]), ("contracts/LlamaPayFactory.sol", ["llamapay-factory"])]
    nb = []
    for sp, cids in files:
        m = cm(one_deployed(cids[0], sp), R, C, sp)
        assert same(m), sp
        nb.append({"protocolId": pid, "reportId": rep["id"], "sourcePath": sp, "file": "llamapay repository/", "pathBasis": "exact-path", "basis": "scope-folder",
                   "citation": c, "contractIds": cids, "codeMatch": m,
                   "note": (f"{RULE[3]}: the report's own scope statement (page 4) names the reviewed repository LlamaPay/llamapay at 527ece9, and {sp} is in that repository at 527ece95. "
                            "The deployed file is identical to the file at the reviewed commit." +
                            (" The earlier binding cited only a finding listing (page 12, Listing 3.1), which is not a scope section; it is replaced by this scope citation." if sp == "contracts/LlamaPay.sol" else
                             " The audit search had recorded this file as named by no report; the repository scope covers it."))})
        log(pid, sp, cids, 3 if sp == "contracts/LlamaPay.sol" else "3 (no-report miss)", "re-cited to the page-4 repository scope" if sp == "contracts/LlamaPay.sol" else "added same-code binding (repository scope)")
    d["bindings"] = nb
    s = doc("full-version-llamapay-audit-search.v1.json")
    for x in s["searches"]:
        keep = [i for i, p in enumerate(x["paths"]) if p not in [f[0] for f in files]]
        x["paths"] = [x["paths"][i] for i in keep]
        x["files"] = sorted({os.path.basename(p) for p in x["paths"]})


# ============================================================================================== sablierlockup
def sablierlockup():
    pid = "sablierlockup"
    d = doc("full-version-sablierlockup.v1.json")
    cant = next(r for r in d["reports"] if r["id"] == "fv-sablierlockup-cantina-2026-03")
    A, B = cant["reviewedCommit"], "f9c14e2f6d4ba6a9d4309cb45408ba20e6a0d393"
    # Rule 5: f9c14e2f (fix check) counts only for files changed after 7c9d5d4b solely to fix Cantina findings.
    # Per-file commits in 7c9d5d4b..f9c14e2f (GitHub compare + commits?path, PR of each commit):
    #   SablierBatchLockup 7033273e, SablierLockupPriceGated ca470bc3: PR #1416 "Addresses Cantina findings 1, 10" -> fix
    #   SablierLockup 12118485: PR #1423 "Audit fixes - cantina" -> fix
    #   LockupHelpers 8ffd70e4 (PR #1428 Cantina 5, 6, 12, 14, 15), 159ff104 (PR #1429 Cantina 2, 17, 22, 25) -> fix
    #   Comptrollerable 0a5ed9d1: PR #1434 "Address Cyfrin findings" -> not a fix for this report
    #   LockupMath 2e0abaf7: PR #1440 "Addresses Cyfrin findings 8, 10, ..." -> not a fix for this report
    NOT_FIX = {"utils/src/Comptrollerable.sol": "0a5ed9d1 (PR #1434, 'Address Cyfrin findings')",
               "lockup/src/libraries/LockupMath.sol": "2e0abaf7 (PR #1440, 'Addresses Cyfrin findings 8, 10, 12, 24, 26, 29, 35')"}
    for b in d["bindings"]:
        if b["reportId"] != cant["id"] or b["codeMatch"]["reviewedCommit"] != B or b["codeMatch"]["repoPath"] not in NOT_FIX:
            continue
        m = cm(one_deployed(b["contractIds"][0], b["sourcePath"]), b["codeMatch"]["repo"], A, b["codeMatch"]["repoPath"])
        assert not same(m) and descends(b["codeMatch"]["repo"], A, B)
        b["codeMatch"] = m
        b["note"] = (f"{RULE[5]}: the review was of commit 7c9d5d4b (page 4, Scope); the Cantina Managed team then checked the fixes on f9c14e2f (page 4). "
                     f"Between 7c9d5d4b and f9c14e2f this file changed in commit {NOT_FIX[b['codeMatch']['repoPath']]}, which fixes another firm's findings, not this report's, "
                     f"so f9c14e2f does not count as reviewed for it. The deployed file equals f9c14e2f and differs from 7c9d5d4b ({stmt(m)}); f9c14e2f descends from 7c9d5d4b in sablier-labs/lockup.")
        d.setdefault("creditRulings", []).append(ruling(pid, cant["sha256"], b["sourcePath"], "weak",
            f"{RULE[5]}: the report reviewed {b['codeMatch']['repoPath']} at 7c9d5d4b; the deployed file is the later version at f9c14e2f ({stmt(m)}), which descends from 7c9d5d4b. "
            "The fix check on f9c14e2f does not cover changes that fix another report's findings.",
            "earlier-version", b["contractIds"]))
        log(pid, b["sourcePath"], b["contractIds"], 5, "same code -> earlier version (compared with 7c9d5d4b; the change after it fixes Cyfrin findings, not Cantina's)")
    # Rule 6: OpenZeppelin 5.1 Phase 1 is a diff review of the files changed since 5.0.
    oz51 = next(r for r in d["reports"] if r["sha256"].startswith("b616df3485"))
    sp = "node_modules/@openzeppelin/contracts/token/ERC721/ERC721.sol"
    d["creditRulings"].append(ruling(pid, oz51["sha256"], sp, "withdrawn",
        f"{RULE[6]}: the OpenZeppelin Contracts 5.1 audit lists ERC721.sol under Phase 1, whose scope 'was limited to the changes introduced in some contracts that were previously audited for the v5.0.0 release' (page 5). "
        "A diff-only review does not credit the whole file. The full-scope review of ERC721.sol is the Contracts 5.0 audit, Phase 3 (commit b027c35, page 8), but b027c35 is not an ancestor of any release "
        "(GitHub compare b027c35...v5.1.0: diverged) and no main-line commit holds the reviewed file, so the deployed v5.1 file cannot be shown to descend from it (rule 2): Audit found, code not confirmed.",
        cids=["sablierlockup-lockup"]))
    oz50 = add_oz50_report(d, pid)
    dep = one_deployed("sablierlockup-lockup", sp)
    m = cm(dep, "OpenZeppelin/openzeppelin-contracts", "b027c3541c03348767b62d45721eaa7d50f02b65", "contracts/token/ERC721/ERC721.sol")
    assert descent_verdict("OpenZeppelin/openzeppelin-contracts", "b027c3541c03348767b62d45721eaa7d50f02b65", "contracts/token/ERC721/ERC721.sol", dep)[0] == "no-descent"
    c = cit(oz50["sha256"], 8, "ERC721.sol", "Scope Phase 3")
    check_quote(c)
    d["bindings"].append({"protocolId": pid, "reportId": oz50["id"], "sourcePath": sp, "file": "ERC721.sol", "pathBasis": "exact-path", "basis": "scope-list",
                          "citation": c, "contractIds": ["sablierlockup-lockup"], "codeMatch": m,
                          "note": (f"{RULE[2]}: Contracts 5.0 audit Phase 3 names ERC721.sol (page 8) at b027c35; the deployed file (release v5.1.0) differs ({stmt(m)}). "
                                   "b027c35 is not an ancestor of the v5.x releases (GitHub compare: diverged) and no main-line commit holds the reviewed file, so the deployed version "
                                   "cannot be shown to descend from the reviewed commit: Audit found, code not confirmed.")})
    log(pid, sp, ["sablierlockup-lockup"], "6+2", "same code (OZ 5.1 Phase 1 diff) -> code not confirmed (OZ 5.0 Phase 3, no descent)")


OZ50_SHA = "681c82a547" 


def add_oz50_report(d, pid):
    for r in d["reports"]:
        if r["sha256"].startswith(OZ50_SHA):
            return r
    # copy the record held for another protocol
    src = load("library-audits-2026-12-03.v1.json")
    r = copy.deepcopy(next(x for x in src["reports"] if x["sha256"].startswith(OZ50_SHA)))
    r["id"] = f"fv-{pid}-oz-v5-0"
    r["protocolId"] = pid
    d["reports"].append(r)
    return r


def withdraw(d, pid, sha, sp, cids, note, rule, change):
    drop_rulings(d, sha, sp, cids, kinds=("weak", "compared"))
    d.setdefault("creditRulings", []).append(ruling(pid, sha, sp, "withdrawn", note, cids=cids))
    log(pid, sp, cids, rule, change)


def add_search(name, pid, sp, cids, summary, reports, date="2026-12-10"):
    s = doc(name)
    s["searches"].append({"protocolId": pid, "files": [os.path.basename(sp)], "paths": [sp], "matchPaths": True,
                          **({"contractIds": sorted(cids)} if cids else {}), "manual": True, "searchedAt": date,
                          "summary": summary, "reports": reports})


def search_reports(d, shas=None):
    return [{"firm": r["firm"], "title": r["title"], "url": r["url"], "sha256": r["sha256"]} for r in d["reports"] if shas is None or r["sha256"] in shas]


# ============================================================================================== uma-oov3
def uma_oov3():
    pid = "uma-oov3"
    d = doc("full-version-uma-oov3.v1.json")
    rep = d["reports"][0]
    sp = "contracts/common/implementation/MultiCaller.sol"
    withdraw(d, pid, rep["sha256"], sp, ["uma-oov3"],
             f"{RULE[3]}: the report's Scope section lists only packages/core/contracts/optimistic-asserter (OptimisticAsserter.sol, the escalation managers and three interfaces) at fed1c567. "
             "MultiCaller.sol is linked only inside a finding, so it is not in scope and the report does not credit it.",
             3, "earlier version -> no report (named only in a finding)")
    add_search("full-version-uma-oov3-audit-search.v1.json", pid, sp, ["uma-oov3"],
               "MultiCaller.sol: OpenZeppelin's UMA Optimistic Asserter audit (January 2023) links MultiCaller.sol only inside a finding; its Scope section lists the "
               "optimistic-asserter folder at fed1c567 (OptimisticAsserter.sol, FullPolicyEscalationManager.sol, BaseEscalationManager.sol and three interfaces), so the file is not in scope "
               "(rule 3, owner-approved 2026-12-09). Also searched 2026-12-10: OpenZeppelin's UMA audit posts (UMA Continuous Audit, Phases 4 to 6, L2 Bridges, Incremental, and UMA and Across Incremental); "
               "only the UMA and Across Incremental diff audit (March 2026) mentions MultiCaller, inside a finding, and its scopes are pull-request diffs of other repositories. {n} report held.",
               search_reports(d))
    # OptimisticOracleV3.sol: the deployed version (eed3c65d) descends from fed1c567 -> earlier version stands (rule 2 checked).
    dep = one_deployed("uma-oov3", "contracts/optimistic-oracle-v3/implementation/OptimisticOracleV3.sol")
    assert descends("UMAprotocol/protocol", rep["reviewedCommit"], find_version(dep, "UMAprotocol/protocol", "packages/core/contracts/optimistic-oracle-v3/implementation/OptimisticOracleV3.sol", None, 5))
    RULE2_OVERRIDE[(pid, "contracts/optimistic-oracle-v3/implementation/OptimisticOracleV3.sol", rep["reviewedCommit"])] = ("descends", "renamed file: deployed version eed3c65d descends from fed1c567")


def no_descent(d, pid, b, rule2note):
    """Rule 2: keep the binding and its comparison, drop its weak earlier-version ruling (-> Audit found, code not confirmed)."""
    n = drop_rulings(d, b["citation"]["documentSha256"], b["sourcePath"], b.get("contractIds"), kinds=("weak",))
    b["note"] = ((b.get("note") or "").rstrip() + " " if b.get("note") else "") + f"{RULE[2]}: {rule2note} Audit found, code not confirmed."
    log(pid, b["sourcePath"], b.get("contractIds"), 2, "earlier version -> code not confirmed (no descent)")
    return n


OZ = "OpenZeppelin/openzeppelin-contracts"


def oz_no_descent_note(commit, rp, phase):
    return (f"the Contracts 5.0 audit reviewed {rp} in {phase} at {commit[:7]}; that commit is not an ancestor of any OpenZeppelin Contracts release "
            f"(GitHub compare {commit[:7]}...v5.0.0 and ...master: diverged), and no main-line commit holds the reviewed file, so the deployed version cannot be shown to descend from the reviewed code.")


# ============================================================================================== entrypoint-v08
def entrypoint_v08():
    pid = "entrypoint-v08"
    d = doc("full-version-entrypoint-v08.v1.json")
    sb = next(r for r in d["reports"] if r["id"] == "fv-entrypoint-v08-spearbit")
    R, A, B = "eth-infinitism/account-abstraction", "ed8a5c79b50361b2f1742ee9efecd45f494df597", sb["reviewedCommit"]
    assert descends(R, A, B)
    q = "Repository account-abstraction, ERCs Commit ed8a5c79, 0b018104, 62a7f8b3"
    c = cit(sb["sha256"], 6, q, "4 Executive Summary (Summary)")
    check_quote(c)
    # PRs between ed8a5c79 and 57f9a8d7 that touched the file and are not named as a fix anywhere in the report.
    NOT_FIX = {"contracts/core/EntryPoint.sol": "#546, #563, #566, #572 and #576",
               "contracts/core/StakeManager.sol": "#546", "contracts/core/SenderCreator.sol": "#555"}
    for b in d["bindings"]:
        if b["reportId"] != sb["id"]:
            continue
        old = b["citation"]["quote"]
        b["citation"], b["file"], b["basis"] = c, "account-abstraction repository/", "scope-folder"
        note = (f"{RULE[3]}: the report's Summary table (page 6) names the reviewed repository account-abstraction at ed8a5c79; the earlier citation "
                f"('{old}') was a finding's context line, which is not a scope section. ")
        if b["sourcePath"] in NOT_FIX:
            m = cm(one_deployed(b["contractIds"][0], b["sourcePath"]), R, A, b["sourcePath"])
            assert not same(m)
            b["codeMatch"] = m
            note += (f"{RULE[5]}: the fixes were checked on 57f9a8d7 (page 6), but between ed8a5c79 and 57f9a8d7 the file also changed in pull requests "
                     f"{NOT_FIX[b['sourcePath']]}, which the report names as the fix of no finding, so 57f9a8d7 does not count as reviewed for this file. "
                     f"The deployed file equals 57f9a8d7 and differs from ed8a5c79 ({stmt(m)}); 57f9a8d7 descends from ed8a5c79.")
            d["creditRulings"].append(ruling(pid, sb["sha256"], b["sourcePath"], "weak",
                f"{RULE[5]}: the report reviewed {b['sourcePath']} at ed8a5c79; the deployed file is the later version at 57f9a8d7 ({stmt(m)}), which descends from ed8a5c79.",
                "earlier-version", b["contractIds"]))
            log(pid, b["sourcePath"], b["contractIds"], "3+5", "same code -> earlier version (re-cited to the repository scope; compared with ed8a5c79)")
        else:
            note += ("Between ed8a5c79 and the fix-check commit 57f9a8d7 the file changed only in pull requests #558, #565 and #568, which the report names as fixes (rule 5), "
                     "so the comparison with 57f9a8d7 stands.")
            log(pid, b["sourcePath"], b["contractIds"], 3, "re-cited to the repository scope (same code stands)")
        b["note"] = note


def recite(pid, b, c, file, why):
    old = b["citation"]["quote"]
    b["citation"], b["file"], b["basis"] = c, file, "scope-folder" if file.endswith("/") else "scope-list"
    b["note"] = (f"{RULE[3]}: {why} The earlier citation ('{old[:120]}') was a finding's file reference, which is not a scope section. " + (b.get("note") or "")).strip()
    log(pid, b["sourcePath"], b.get("contractIds"), 3, "re-cited to the report's scope statement (status unchanged)")


# ============================================================================================== uniswapx-v2
def uniswapx_v2():
    pid = "uniswapx-v2"
    d = doc("full-version-uniswapx-v2.v1.json")
    rep = d["reports"][0]
    q = "From Mar 12th to Mar 21st the Cantina team conducted a review of UniswapX on commit hash abd7a0b0."
    c = cit(rep["sha256"], 4, q, "2 Security Review Summary")
    check_quote(c)
    for b in d["bindings"]:
        recite(pid, b, c, "UniswapX repository/", "the report's Security Review Summary (page 4), its only statement of what was reviewed, names the UniswapX repository at abd7a0b0, which holds this file.")


# ============================================================================================== angletransmuter
def angletransmuter():
    pid = "angletransmuter"
    d = doc("full-version-angletransmuter.v1.json")
    rep = next(r for r in d["reports"] if r["id"] == "fv-angletransmuter-code4rena-mitigation")
    q = "The code under review can be found within the C4 Angle Protocol repository , and is composed of 24 smart contracts written in the Solidity programming language and includes 2276 lines of Solidity code."
    c = cit(rep["sha256"], 1, q, "Scope")
    check_quote(c)
    for b in d["bindings"]:
        if b["reportId"] == rep["id"]:
            recite(pid, b, c, "C4 Angle Protocol repository/",
                   "the report's Scope section names the C4 Angle Protocol repository (code-423n4/2023-06-angle, whose README scope table lists transmuter/contracts/transmuter/facets/Swapper.sol at 9707ee4e). "
                   "Rule 5: the mitigation review confirmed the QA & GAS mitigation at 66bba3f5 (Mitigation Review Scope); between 9707ee4e and 66bba3f5 Swapper.sol changed only in 864c1c47 "
                   "(mitigation of H-01 and M-03) and 66bba3f5 itself, both listed as mitigations of this report's findings, so 66bba3f5 counts as reviewed for this file.")


# ============================================================================================== seaport-v16
def seaport_v16():
    pid = "seaport-v16"
    C = "5de7302bc773d9821ba4759e47fc981680911ea0"
    for sp, vc in (("src/lib/Consideration.sol", "7ca0a993"), ("src/lib/ReentrancyGuard.sol", "1a0a4758")):
        RULE2_OVERRIDE[(pid, sp, C)] = ("no-descent",
            f"the deployed Seaport 1.6 file is not in the history of ProjectOpenSea/seaport (searched at contracts/lib, src/lib and src/core/lib); its code is in the separate "
            f"repository ProjectOpenSea/seaport-core at {vc}, whose history starts with 'move to src folder' (2023-05-12) and does not contain the reviewed commit 5de7302b "
            "(GitHub answers 404 for it there), so the deployed version cannot be shown to descend from the reviewed commit.")


GROUP = "resolv llamapay swell pooltogetherv5 sablierlockup uma-oov3 angletransmuter entrypoint-v08 uniswapx-v2 pyth-core-evm stargate-v2 superformv1 usdt0 layerzero-v2 circle-cctp-v2 seaport-v16 polygon-pos-bridge zerox-exchange-proxy silo".split()
MANUAL = []  # rule-2 results that need a manual decision


def supp_files(pid):
    out = []
    for f in sorted(os.listdir(SUP)):
        if not f.endswith(".json") or "audit-search" in f:
            continue
        try:
            x = json.load(open(os.path.join(SUP, f)))
        except Exception:
            continue
        if isinstance(x, dict) and any(b.get("protocolId") == pid for b in x.get("bindings", [])):
            out.append(f)
    return out


RULE2_OVERRIDE = {}
# The repository moved the files after the review; the deployed version is searched at the later path too.
ALT_PREFIX = {"pyth-core-evm": ["target_chains/ethereum/contracts/"]}  # (pid, sourcePath, reviewedCommit) -> (verdict, note) decided by hand


def rule2_pass(pids):
    for pid in pids:
        for f in supp_files(pid):
            if f.startswith("library-"):
                continue
            d = doc(f)
            for b in d["bindings"]:
                if b.get("protocolId") != pid or not b.get("codeMatch") or b["codeMatch"].get("state") != "source-differs":
                    continue
                sha, sp = b["citation"]["documentSha256"], b["sourcePath"]
                weak = [r for r in d.get("creditRulings", []) if r["documentSha256"] == sha and r["sourcePath"] == sp and r["ruling"] == "weak" and r.get("reason") == "earlier-version"
                        and (not r.get("contractIds") or not b.get("contractIds") or set(r["contractIds"]) & set(b["contractIds"]))]
                if not weak:
                    continue
                m = b["codeMatch"]
                key = (pid, sp, m["reviewedCommit"])
                if key in RULE2_OVERRIDE:
                    v, note = RULE2_OVERRIDE[key]
                    if v == "no-descent":
                        no_descent(d, pid, b, note)
                    continue
                cids = b.get("contractIds") or []
                deps = {}
                for cid in cids:
                    for x in deployed(cid, sp):
                        deps[fvlib.sha(x)] = x
                verdicts = {h: descent_verdict(m["repo"], m["reviewedCommit"], m["repoPath"], x) for h, x in deps.items()}
                for pre in ALT_PREFIX.get(pid, []):
                    for h, x in deps.items():
                        if verdicts[h][0] == "version-not-found":
                            c2 = find_version(x, m["repo"], pre + sp, None, pages=10)
                            if c2 and descends(m["repo"], m["reviewedCommit"], c2):
                                verdicts[h] = ("descends", c2, None)
                vs = {v[0] for v in verdicts.values()}
                if vs <= {"descends", "descends-equivalent"}:
                    continue
                if vs == {"no-descent"}:
                    vc = sorted({v[1][:8] for v in verdicts.values()})
                    note = (f"the deployed file's code is found in {m['repo']} at {', '.join(vc)}, which does not descend from the reviewed commit {m['reviewedCommit'][:8]} "
                            f"(GitHub compare: {compare_status(m['repo'], m['reviewedCommit'], next(iter(verdicts.values()))[1])}), and no ancestor of it holds the reviewed file, "
                            "so the deployed version cannot be shown to be a later version of the reviewed code.")
                    no_descent(d, pid, b, note)
                else:
                    MANUAL.append({"protocolId": pid, "file": f, "sourcePath": sp, "repo": m["repo"], "reviewedCommit": m["reviewedCommit"], "repoPath": m["repoPath"], "verdicts": sorted(vs), "contractIds": len(cids)})


PROTOCOLS = [llamapay, sablierlockup, uma_oov3, entrypoint_v08, uniswapx_v2, angletransmuter, seaport_v16]

if __name__ == "__main__":
    only = sys.argv[1:]
    for f in PROTOCOLS:
        if not only or f.__name__ in only:
            f()
    rule2_pass([p for p in GROUP if not only or p.replace("-", "_") in only])
    flush()
    json.dump(MANUAL, open(os.path.join(HERE, "rule2-manual.json"), "w"), indent=1)
    json.dump(LOG, open(os.path.join(HERE, "apply-log.json"), "w"), indent=1)
    print(len(LOG), "changes;", sorted(TOUCHED))
