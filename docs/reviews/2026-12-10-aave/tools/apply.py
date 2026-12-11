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


def drop_rulings(d, sha, sp, cids=None, kinds=("weak",), reasons=None, pid=None):
    keep, n = [], 0
    for r in d.get("creditRulings", []):
        if r["documentSha256"] == sha and r["sourcePath"] == sp and r["ruling"] in kinds and (cids is None or not r.get("contractIds") or set(r["contractIds"]) & set(cids)) \
                and (reasons is None or r.get("reason") in reasons) and (pid is None or r.get("protocolId") == pid):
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
    n = 0
    for dd in {id(x): x for x, _ in all_rulings(pid)}.values() if pid else [d]:
        n += drop_rulings(dd, b["citation"]["documentSha256"], b["sourcePath"], b.get("contractIds"), kinds=("weak",), reasons=("earlier-version",), pid=pid)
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


# ============================================================================================== pooltogetherv5
def pooltogetherv5():
    pid = "pooltogetherv5"
    d = doc("scope-pooltogetherv5-booster.v1.json")
    rep = d["reports"][0]
    q = "The code under review can be found within the C4 PoolTogether V5: Part Deux repository , and is composed of 17 smart contracts written in the Solidity programming language and includes 1,001 lines of Solidity code."
    c = cit(rep["sha256"], 1, q, "Scope")
    check_quote(c)
    for b in d["bindings"]:
        name = os.path.basename(b["sourcePath"])
        recite(pid, b, c, "C4 PoolTogether V5: Part Deux repository/",
               f"the report's Scope section names the C4 PoolTogether V5: Part Deux repository (code-423n4/2023-08-pooltogether); its README scope table at 219c0a58 lists "
               f"./pt-v5-vault-boost/src/{name} at GenerationSoftware/pt-v5-vault-boost 9d640051.")


CAND = os.path.join(SUP, "candidates")


def new_report(d, pid, rid, firm, title, date, url, sha, commit, repo, commit_cit, discovered, note, private=True):
    """Add a report record (and its candidate file, modelled on an existing candidate) unless held already."""
    for r in d["reports"]:
        if r["id"] == rid:
            return r
    tmpl = json.load(open(os.path.join(CAND, "layerzero-v2-paladin-lzread-diff.json")))
    c = copy.deepcopy(tmpl)
    k = c["candidate"]
    k["ingestionId"] = f"review-2026-12-10-g4-{rid}"
    k["origin"].update({"url": url, "fetchedAt": "2026-12-10T00:00:00Z", "contentSha256": sha, "discoveredVia": discovered})
    k["report"].update({"title": title, "firmName": firm, "publishedAt": date, "reportUri": url})
    k["reviewedCode"].update({"repositoryUrl": f"https://github.com/{repo}", "reviewedCommit": commit})
    k["claims"] = [{"claimId": "reviewed-revision", "kind": "reviewed_revision", "target": commit,
                    "statement": f"The report lists this revision of {repo} for the assessment" + (" (a private repository)." if private else "."),
                    "sourceLocation": commit_cit, "evidenceLevel": "ai_extracted", "notes": None}]
    for b in k.get("blockers", []):
        if "claimId" in b:
            b["claimId"] = "reviewed-revision"
    cp = f"{pid}-{rid}.json"
    with open(os.path.join(CAND, cp), "w") as f:
        json.dump(c, f, indent=2)
        f.write("\n")
    TOUCHED.add("candidates/" + cp)
    base = copy.deepcopy(next(r for r in d["reports"] if r.get("candidatePath")))
    r = {"id": rid, "protocolId": pid, "firm": firm, "title": title, "dateLabel": f"{date} · report date", "url": url, "sha256": sha,
         "reviewedCommit": commit, "candidatePath": f"/evidence/supplements/candidates/{cp}", "gates": base["gates"],
         "reviewedVersion": None, "textKind": "pdftotext", "textExtractor": "pypdf 7.3.1 page text",
         "citedCommits": [{"sha": commit, "repo": repo, "citation": commit_cit}], "note": note}
    d["reports"].append(r)
    return r


# ============================================================================================== layerzero-v2
def layerzero_v2():
    pid = "layerzero-v2"
    d = doc("full-version-layerzero-v2.v1.json")
    pal = next(r for r in d["reports"] if r["id"] == "lz-paladin-lzread-diff")
    zep = next(r for r in d["reports"] if r["id"] == "lz-zellic-endpointv2")
    for b in [b for b in d["bindings"] if b["reportId"] == pal["id"]]:
        sp = b["sourcePath"]
        dvn = sp.endswith(("DVN.sol", "MultiSig.sol"))
        other = "the file falls back to Zellic's EndpointV2 assessment, whose Scope (page 9) lists it at 2d4d177d" if dvn else \
                "the full-scope review that names it is Zellic's LZ Read assessment (October 2024, scope page 9) of the private LayerZero-Labs/monorepo"
        st = "code not confirmed (Zellic LZ Read, private monorepo commit)"
        if dvn:
            zb = next(x for x in d["bindings"] if x["reportId"] == zep["id"] and x["sourcePath"] == sp)
            st = full_scope_rebind(d, pid, b, zep, copy.deepcopy(zb["citation"]), zb["file"], zb["basis"], zb["codeMatch"]["repo"], zb["codeMatch"]["reviewedCommit"],
                                   zb["codeMatch"]["repoPath"], f"Zellic's EndpointV2 assessment lists {zb['citation']['quote']} in its Scope (page 9); its final review covered all changes up to 2d4d177d.")
            st += " (Zellic EndpointV2, 2d4d177d)"
        withdraw(d, pid, pal["sha256"], sp, b.get("contractIds"),
                 f"{RULE[1]}: Paladin's lzRead Differential Audit is a diff review: its Scope (page 5) is 'All files under packages/layerzero-v2/evm/ compared between 80d5418 and main', "
                 f"and its Summary is a 'Security review of code differences'. A diff-only review does not credit the whole file as same code; {other}.",
                 1, "same code (Paladin lzRead diff) -> " + st)
    # Full-scope fallback for the two read-library files.
    zsha = "6081b97f3df5540892a0bf0567a444241e7690f7a00c0c6e8c31c88a9b45e0e4"
    ccit = cit(zsha, 9, "Versions monorepo: e88bb176ead2f631dcab411bc631212389deb294 monorepo: 56cc7e7ecbc5beb469d6b494e0c5e44de348e5ab", "2.3. Scope")
    check_quote(ccit)
    url = "https://raw.githubusercontent.com/LayerZero-Labs/Audits/28b9ea2124b64a969b6f2b2238e16417c3e389fd/audits/Endpoint%20V2%20-%20EVM/lzRead%20MessageLib%20and%20DVN/lzRead-Zellic-25OCT2024.pdf"
    rep = new_report(d, pid, "lz-zellic-lzread-2024", "Zellic", "LZ Read Smart Contract Security Assessment", "2024-10-25", url, zsha,
                     "56cc7e7ecbc5beb469d6b494e0c5e44de348e5ab", "LayerZero-Labs/monorepo", ccit,
                     "https://github.com/LayerZero-Labs/Audits/tree/28b9ea2124b64a969b6f2b2238e16417c3e389fd",
                     "Added in review 2026-12-10 g4 as the full-scope fallback of Paladin's lzRead diff review (rule 1). The report lists two revisions of the private "
                     "LayerZero-Labs/monorepo (GitHub answers 404); the later one, 56cc7e7e, is recorded.")
    for sp, name in (("contracts/uln/readlib/ReadLib1002.sol", "messagelib/contracts/uln/readlib/ReadLib1002.sol"),
                     ("contracts/uln/readlib/ReadLibBase.sol", "messagelib/contracts/uln/readlib/ReadLibBase.sol")):
        old = next(b for b in d["bindings"] if b["reportId"] == pal["id"] and b["sourcePath"] == sp)
        c = cit(zsha, 9, name, "2.3. Scope")
        check_quote(c)
        d["bindings"].append({"protocolId": pid, "sourcePath": sp, "file": os.path.basename(sp), "reportId": rep["id"], "citation": c, "basis": "scope-list",
                              "pathBasis": "exact-path", "contractIds": old["contractIds"], **({"contracts": old["contracts"]} if old.get("contracts") else {}),
                              "note": (f"{RULE[1]}: full-scope fallback for Paladin's lzRead diff review. Zellic's LZ Read assessment lists {name} in its Scope (page 9) at revisions "
                                       "e88bb176 and 56cc7e7e of the private LayerZero-Labs/monorepo repository; GitHub answers 404 for it, so the deployed file could not be compared "
                                       "with the reviewed file: Audit found, code not confirmed.")})
    # Rule 3: Level K's per-file notes (pages 18, 20) are not a scope section; the Introduction (page 2) states the scope.
    lk = next(r for r in d["reports"] if r["id"] == "lz-levelk-oz-2-0")
    q = "The Zeppelin team asked us to review and audit all of the smart contracts contained in their widely used OpenZeppelin library in order to prepare it for the OpenZeppelin v2.0 release. The audited code is located in the OpenZeppelin/openzeppelin-solidity repository. The version used for this report is commit dac5bccf803696d9d98d269b8c27c7aac5fa1c5c."
    c = cit(lk["sha256"], 2, q, "Introduction (audit scope)")
    check_quote(c)
    for b in [b for b in d["bindings"] if b["reportId"] == lk["id"]]:
        recite(pid, b, c, "OpenZeppelin library (openzeppelin-solidity)/",
               "the report's Introduction (page 2) puts all of the smart contracts of the OpenZeppelin library at dac5bccf in scope, which includes "
               f"{b['codeMatch']['repoPath']} (the v2.0 path of this file).")
    ALT_PATH[(pid, "@openzeppelin/contracts/access/Ownable.sol")] = "contracts/access/Ownable.sol"
    ALT_PATH[(pid, "@openzeppelin/contracts/security/Pausable.sol")] = "contracts/security/Pausable.sol"


# ============================================================================================== superformv1
def superformv1():
    pid = "superformv1"
    d = doc("full-version-superformv1.v1.json")
    per = next(r for r in d["reports"] if r["id"] == "superformv1-persoon")
    fri = next(r for r in d["reports"] if r["id"] == "superformv1-friese")
    qp = ("The reviewed code was stored in the following repositories: https://github.com/superform-xyz/superform- core/tree/2fa594b01e6c970200672a9b79018c11084032e6/src "
          "https://github.com/superform-xyz/ERC1155A/tree/2974a1c2d27885daaae51f822352733b38f61bd1/src")
    cp = cit(per["sha256"], 1, qp, "Scope")
    check_quote(cp)
    cf = cit(fri["sha256"], 4, "Everything in the src folder except vendor is in scope.", "2 Scope of the Audit")
    check_quote(cf)
    for b in d["bindings"]:
        if b["reportId"] == per["id"] and b["citation"]["page"] != 1:
            recite(pid, b, cp, "src/", "the report's Scope (page 1) names the src folders of superform-core at 2fa594b0 and ERC1155A at 2974a1c2, which hold this file. "
                   f"The cited page {b['citation']['page']} is a finding.")
        elif b["reportId"] == fri["id"] and b["citation"]["page"] != 4:
            recite(pid, b, cf, "src/", "the report's Scope of the Audit (page 4) puts everything in the src folder except vendor in scope, which holds this file. "
                   f"The cited page {b['citation']['page']} is a finding.")
    # aERC20.sol is a flattened file: rule2_pass checks the reviewed declaration's history (aERC20, ERC20).


# ============================================================================================== polygon-pos-bridge
def polygon_pos_bridge():
    pid = "polygon-pos-bridge"
    doc("full-version-polygon-pos-bridge.v1.json")
    # Flattened files bound to OpenZeppelin v2.0 Ownable: rule2_pass checks the Ownable declaration's history.


def full_scope_rebind(d, pid, old, rep, c, file, basis, repo, commit, rp, why):
    """New full-scope binding replacing a withdrawn diff-only credit; earlier version only with descent (rule 2)."""
    cids = old["contractIds"]
    dep = one_deployed(cids[0], old["sourcePath"])
    m = cm(dep, repo, commit, rp)
    assert m is not None, (old["sourcePath"], commit)
    b = {"protocolId": pid, "sourcePath": old["sourcePath"], "file": file, "reportId": rep["id"], "citation": c, "basis": basis, "pathBasis": "exact-path",
         "contractIds": cids, **({"contracts": old["contracts"]} if old.get("contracts") else {}), "codeMatch": m}
    if same(m):
        b["note"] = f"{RULE[1]}: full-scope fallback for a diff-only review. {why} The deployed file has the same code as the file at {commit[:8]} ({stmt(m)})."
        status = "same code"
    else:
        v = descent_verdict(repo, commit, rp, dep)
        if v[0] in ("descends", "descends-equivalent"):
            b["note"] = (f"{RULE[1]}: full-scope fallback for a diff-only review. {why} The deployed file differs from the file at {commit[:8]} ({stmt(m)}); "
                         f"its version ({v[1][:8]}) descends from {commit[:8]}" + (f" (the reviewed file is held unchanged by the main-line ancestor {v[2][:8]})" if v[2] else "") + ".")
            d.setdefault("creditRulings", []).append(ruling(pid, rep["sha256"], old["sourcePath"], "weak",
                f"{RULE[1]}: the full-scope review covered {rp} at {commit[:8]}; the deployed file is a later version ({stmt(m)}) descending from it.", "earlier-version", cids))
            status = "earlier version"
        else:
            b["note"] = (f"{RULE[1]}: full-scope fallback for a diff-only review. {why} The deployed file differs from the file at {commit[:8]} ({stmt(m)}). {RULE[2]}: "
                         f"its version ({(v[1] or '?')[:8]}) does not descend from {commit[:8]} and no ancestor of it holds the reviewed file, so it cannot be shown to be a later "
                         "version of the reviewed code: Audit found, code not confirmed.")
            status = "code not confirmed"
    d["bindings"].append(b)
    return status


# ============================================================================================== circle-cctp-v2
def circle_cctp_v2():
    pid = "circle-cctp-v2"
    d = doc("full-version-circle-cctp-v2.v1.json")
    cs = next(r for r in d["reports"] if r["id"] == "fv-circle-cctp-v2-chainsecurity-2025-03")
    R, A = "circlefin/evm-cctp-contracts", "40111601620071988e94e39274c8f48d6f406d6d"
    v1sha = "93ca61efe889e2e78cbd565041c6de0ff08780d309129bc3ec51af8b67009b94"
    ccit = cit(v1sha, 5, "3 06 Dec 2022 40111601620071988e94e39274c8f48d6f406d6d Version 3", "2.1 Scope")
    check_quote(ccit)
    v1 = new_report(d, pid, "fv-circle-cctp-v2-chainsecurity-cctp-v1-2022", "ChainSecurity", "Code Assessment of the Circle EVM Bridge (CCTP V1) Smart Contracts", "2022-12-06",
                    "https://6778953.fs1.hubspotusercontent-na1.net/hubfs/6778953/CCTP/ChainSecurity_Circle_Circle_EVM_Bridge_audit.pdf", v1sha, A, R, ccit,
                    "https://www.chainsecurity.com/security-audit/circle-cctp (web search 2026-12-10)",
                    "Added in review 2026-12-10 g4 as the full-scope review that the CCTP V2 assessment calls the 'previously audited commit' (rule 1). The scope table lists three "
                    "versions; the last, 40111601 (6 Dec 2022), is public in circlefin/evm-cctp-contracts and is recorded.", private=False)
    v1c = cit(v1sha, 5, "The smart contracts inside src folder were in the scope of this code assessment.", "2.1 Scope")
    check_quote(v1c)
    for old in [b for b in d["bindings"] if b["reportId"] == cs["id"] and "only diff with previously audited commit" in b["citation"]["quote"]]:
        sp = old["sourcePath"]
        st = full_scope_rebind(d, pid, old, v1, v1c, "src/", "scope-folder", R, A, old["codeMatch"]["repoPath"],
                               "ChainSecurity's CCTP V1 assessment (Circle EVM Bridge, December 2022) put the smart contracts inside the src folder in scope (2.1 Scope, page 5) at 40111601.")
        withdraw(d, pid, cs["sha256"], sp, old["contractIds"],
                 f"{RULE[1]}: the CCTP V2 assessment's scope list (2.1 Scope, page 5) marks {os.path.basename(sp)} '(only diff with previously audited commit)'. A diff-only review does not "
                 "credit the whole file as same code; the file falls back to the CCTP V1 assessment (src folder at 40111601).",
                 1, f"same code (CCTP V2 diff-only entry) -> {st} (ChainSecurity CCTP V1, 40111601)")
    oz56 = next(r for r in d["reports"] if r["id"] == "fv-circle-cctp-v2-openzeppelin-v5-6")
    oz50 = add_oz50_report(d, pid)
    C = "8fff875589443c607ac4ef2d201a6d8bec5a43c8"
    for old in [b for b in d["bindings"] if b["reportId"] == oz56["id"]]:
        sp, name = old["sourcePath"], os.path.basename(old["sourcePath"])
        c = cit(oz50["sha256"], 7, name, "Scope Phase 2")
        check_quote(c)
        st = full_scope_rebind(d, pid, old, oz50, c, name, "scope-list", OZ, C, old["codeMatch"]["repoPath"],
                               f"The OpenZeppelin Contracts 5.0 audit lists {name} in Phase 2 (page 7) at 8fff875; Contracts 5.1 reviewed only changes to other files, and 5.3 and 5.6 are diff audits.")
        withdraw(d, pid, oz56["sha256"], sp, old["contractIds"],
                 f"{RULE[6]}: the OpenZeppelin Contracts v5.6 audit is 'a diff audit of the OpenZeppelin Contracts library between release v5.4.0 at commit c64a1ed' and v5.6.0-rc.1 "
                 "(Scope, page 5). A library diff audit follows rule 1 and does not credit the whole file; the file falls back to the Contracts 5.0 audit, Phase 2 (8fff875).",
                 6, f"same code (OZ 5.6 diff) -> {st} (OZ 5.0 Phase 2)")


# ============================================================================================== usdt0
def usdt0():
    pid = "usdt0"
    d = doc("full-version-usdt0.v1.json")
    # Rule 3: Hexens cites finding contexts; its Scope (page 5) names pull request #934, which adds every one of these files.
    hx = next(r for r in d["reports"] if r["id"] == "fv-usdt0-hexens")
    hscope = next(b for b in d["bindings"] if b["reportId"] == hx["id"] and b["basis"] == "scope-folder")
    for b in d["bindings"]:
        if b["reportId"] == hx["id"] and b is not hscope:
            recite(pid, b, copy.deepcopy(hscope["citation"]), hscope["file"],
                   "the report's Scope (page 5) names LayerZero-Labs/devtools pull request #934 (fixes at b509b39f); the pull request adds this file whole "
                   "(GitHub pull request files: status 'added'), so the review of the pull request covers the whole file.")
    # Rule 4: Ackee's 'with all imports (recursively)' covers only the files the listed contracts import directly at eb93dbb.
    ak = next(r for r in d["reports"] if r["id"] == "fv-usdt0-safe-ackee-1-4-0")
    q = ("The audit has been performed on the commit eb93dbb, and the scope was the following contracts with all imports (recursively): • SafeL2.sol • proxies/SafeProxyFactory.sol "
         "• handler/CompatibilityFallbackHandler.sol • libraries/MultiSendCallOnly.sol • libraries/SignMessageLib.sol")
    c = cit(ak["sha256"], 9, q, "3. Executive Summary (scope)")
    check_quote(c)
    DIRECT = {"contracts/Safe.sol": "SafeL2.sol, CompatibilityFallbackHandler.sol and SignMessageLib.sol import ./Safe.sol / ../Safe.sol",
              "contracts/proxies/SafeProxy.sol": "proxies/SafeProxyFactory.sol imports ./SafeProxy.sol"}
    eig = load("full-version-eigenlayer.v1.json")
    nm_src = next(r for r in eig["reports"] if r["id"] == "fv-eigenlayer-safe-nethermind-v1-3-0")
    nm = None
    for b in [b for b in d["bindings"] if b["reportId"] == ak["id"]]:
        sp = b["sourcePath"]
        if sp in DIRECT:
            if b["citation"]["page"] != 9 or b["citation"]["quote"] != q:
                recite(pid, b, c, "SafeL2.sol, SafeProxyFactory.sol and their direct imports/", f"the report's scope (Executive Summary, page 9) lists contracts 'with all imports'; {DIRECT[sp]} at eb93dbb, a direct import (rule 4).")
            else:
                b["note"] = f"{RULE[4]}: {DIRECT[sp]} at eb93dbb, a direct import of a listed contract. " + (b.get("note") or "")
            continue
        withdraw(d, pid, ak["sha256"], sp, b["contractIds"],
                 f"{RULE[4]}: Ackee's scope (page 9) lists SafeL2.sol, proxies/SafeProxyFactory.sol, handler/CompatibilityFallbackHandler.sol, libraries/MultiSendCallOnly.sol and "
                 f"libraries/SignMessageLib.sol 'with all imports (recursively)'. At eb93dbb none of them imports {sp} directly (it is imported through Safe.sol), so it is not in scope."
                 + (" The earlier citation (page 27, 'Target: FallbackManager.sol') is a finding, not a scope section (rule 3)." if sp.endswith("FallbackManager.sol") else ""),
                 "4" + ("+3" if sp.endswith("FallbackManager.sol") else ""), "Ackee credit withdrawn (not a direct import); fallback: Nethermind NM-0993")
        # Full-scope reviews that name the file, held for other protocols: Nethermind NM-0993 (Safe v1.3.0 line), then Certora Safe v1.5.0.
        src = None
        for fname, rid, newid, why in (("full-version-eigenlayer.v1.json", "fv-eigenlayer-safe-nethermind-v1-3-0", "fv-usdt0-safe-nethermind-v1-3-0",
                                        "Nethermind's Safe Smart Account review (NM-0993) lists {sp} in its Audited Files (page 4) at 767ef36b."),
                                       ("full-version-acrossv3.v1.json", "acrossv3-held-b16606521360", "fv-usdt0-safe-certora-v1-5-0",
                                        "Certora's Safe v1.5.0 assessment lists {sp} in its scope at 834e798a.")):
            other = load(fname)
            ob = next((x for x in other["bindings"] if x["reportId"] == rid and x["sourcePath"] == sp and (x.get("codeMatch") or {}).get("reviewedCommit")), None)
            if ob:
                src = (other, rid, newid, why.format(sp=sp), ob)
                break
        if not src:
            add_search("full-version-usdt0-audit-search.v1.json", pid, sp, b["contractIds"],
                       f"{os.path.basename(sp)} (Safe 1.4.1): Ackee's Safe 1.4.0 audit covers it only through the recursive imports of its listed contracts, which rule 4 (owner-approved "
                       "2026-12-09) does not accept. Searched 2026-12-10: the audit reports in safe-global/safe-smart-account docs/ (1.0.0 to 1.5.0, library contracts 1.4.1) and the "
                       "Safe reports held for other protocols (Certora and Nethermind v1.3.0, Certora v1.5.0); none names it in a scope list. {n} report held.",
                       search_reports(d, {ak["sha256"]}))
            LOG[-1]["change"] = "Ackee credit withdrawn (not a direct import) -> no report"
            continue
        other, rid, newid, why, ob = src
        rep = next((r for r in d["reports"] if r["id"] == newid), None)
        if rep is None:
            rep = copy.deepcopy(next(r for r in other["reports"] if r["id"] == rid))
            rep["id"], rep["protocolId"] = newid, pid
            d["reports"].append(rep)
        st = full_scope_rebind(d, pid, b, rep, copy.deepcopy(ob["citation"]), sp, ob.get("basis") or "scope-list", ob["codeMatch"]["repo"], ob["codeMatch"]["reviewedCommit"],
                               ob["codeMatch"]["repoPath"], why)
        LOG[-1]["change"] = f"Ackee credit withdrawn (not a direct import) -> {st} ({rep['firm']} {rep['title'][:40]})"
    # Rule 5: SafeProxy is credited at the fix-review commit cb4b2b1; check it did not change after eb93dbb.
    for b in d["bindings"]:
        if b["reportId"] == ak["id"] and b["sourcePath"] == "contracts/proxies/SafeProxy.sol":
            m = b["codeMatch"]
            a, z = fetch(m["repo"], ak["reviewedCommit"], m["repoPath"]), fetch(m["repo"], m["reviewedCommit"], m["repoPath"])
            assert a == z, "SafeProxy changed between eb93dbb and cb4b2b1"


def rule5_fallback(d, pid, b, rep, initial, why):
    """Rule 5: the final (fix-check) commit does not count for this file; compare with the initial reviewed commit."""
    m0 = b["codeMatch"]
    cids = cids_of(pid, b)
    dep = one_deployed(cids[0], b["sourcePath"])
    m = cm(dep, m0["repo"], initial, m0["repoPath"])
    assert m is not None and not same(m), (b["sourcePath"], initial)
    b["codeMatch"] = m
    v = descent_verdict(m0["repo"], initial, m0["repoPath"], dep)
    head = (f"{RULE[5]}: {why} so the final commit {m0['reviewedCommit'][:8]} does not count as reviewed for this file. The deployed file equals {m0['reviewedCommit'][:8]} and differs "
            f"from the initial reviewed commit {initial[:8]} ({stmt(m)}).")
    if v[0] in ("descends", "descends-equivalent"):
        b["note"] = head + f" Its version ({v[1][:8]}) descends from {initial[:8]}: Audited earlier version."
        d.setdefault("creditRulings", []).append(ruling(pid, rep["sha256"], b["sourcePath"], "weak",
            f"{RULE[5]}: the report reviewed {m0['repoPath']} at {initial[:8]}; the deployed file is a later version ({stmt(m)}) descending from it.", "earlier-version", b.get("contractIds")))
        return "earlier version"
    b["note"] = head + f" {RULE[2]}: its version does not descend from {initial[:8]}: Audit found, code not confirmed."
    return "code not confirmed"


# ============================================================================================== silo
def silo():
    pid = "silo"
    d = doc("full-version-silo.v1.json")
    reps = {r["id"]: r for r in d["reports"]}
    by = lambda pre: next(r for r in d["reports"] if r["sha256"].startswith(pre))
    R = "silo-finance/silo-contracts-v2"
    full = lambda s: ghapi(f"repos/{R}/commits/{s}")["sha"]
    # Rule 6: OpenZeppelin 5.1 Phase 1 is a diff review of files changed since 5.0.
    oz51 = by("b616df3485")
    for b in [b for b in d["bindings"] if b["reportId"] == oz51["id"]]:
        withdraw(d, pid, oz51["sha256"], b["sourcePath"], b["contractIds"],
                 f"{RULE[6]}: the OpenZeppelin Contracts 5.1 audit lists {os.path.basename(b['sourcePath'])} under Phase 1, whose scope 'was limited to the changes introduced in some "
                 "contracts that were previously audited for the v5.0.0 release' (page 5). A library diff audit does not credit the whole file; the file falls back to the Contracts 5.0 "
                 "audit, Phase 3 (b027c35), already bound here.", 6, "same code (OZ 5.1 Phase 1 diff) -> OZ 5.0 Phase 3 binding")
    # Rule 3: Nonces.sol is named only in a typographical-errors note (N-53, page 68); no scope list of the Contracts 5.0 audit names it.
    oz50 = by("681c82a547")
    nb = next(b for b in d["bindings"] if b["reportId"] == oz50["id"] and b["sourcePath"].endswith("utils/Nonces.sol"))
    withdraw(d, pid, oz50["sha256"], nb["sourcePath"], nb["contractIds"],
             f"{RULE[3]}: the Contracts 5.0 audit names Nonces.sol only in N-53 'Typographical Errors - Phase 5' (page 68) and in the release overview; none of its five scope lists "
             "(pages 6 to 9) names Nonces.sol, so it is not in scope.", 3, "earlier version -> no report (named only in a typographical-errors note)")
    add_search("full-version-silo-audit-search.v1.json", pid, nb["sourcePath"], nb["contractIds"],
               "Nonces.sol (OpenZeppelin Contracts 5.x): the OpenZeppelin Contracts 5.0 audit names it only in N-53 'Typographical Errors - Phase 5' (page 68) and in the release overview, "
               "not in any of its five scope lists (rule 3, owner-approved 2026-12-09). The Contracts 5.1, 5.3 and 5.6 audits (diff audits of the files changed since the previous release) "
               "do not list it either. Searched 2026-12-10: the OpenZeppelin audits held in data/supplements. {n} report held.", search_reports(d, {oz50["sha256"]}))
    # Rule 3: Cantina's Dynamic Kink Model credit cited a finding's diff; the Security Review Summary (page 4) names the reviewed repository.
    can = by("d2eb6ecfc8")
    c = cit(can["sha256"], 4, "From Sep 23rd to Sep 30th the Cantina team conducted a review of silo-contracts-v2 on commit hash 499f0ce6.", "2 Security Review Summary")
    check_quote(c)
    for b in [b for b in d["bindings"] if b["reportId"] == can["id"]]:
        recite(pid, b, c, "silo-contracts-v2 repository/", "the report's Security Review Summary (page 4), its only statement of what was reviewed, names silo-contracts-v2 at 499f0ce6, which holds this file.")
    # Rule 1: Enigma Dark's Silo V3 review covers the commit range d1827be...80ab80d; Silo.sol, SiloConfig.sol and SiloIncentivesControllerFactory.sol are
    # listed as 'Modified files (existing files with changes)' (page 3), i.e. reviewed as a diff.
    en = by("e2237e6331")
    for b in [b for b in d["bindings"] if b["reportId"] == en["id"] and same(b.get("codeMatch"))]:
        withdraw(d, pid, en["sha256"], b["sourcePath"], b["contractIds"],
                 f"{RULE[1]}: Enigma Dark's Silo V3 review covers the commit range d1827be...80ab80d (page 2) and lists {os.path.basename(b['sourcePath'])} under 'Modified files (existing "
                 "files with changes)' (Scope, page 3), so it reviewed the changes to this file, not the whole file. A diff-only review does not credit the whole file as same code.",
                 1, "Enigma V3 same-code credit withdrawn (modified file, diff review)")
    # Rule 5: same code at a final commit whose changes after the initial commit are not fixes of the report's findings.
    R5 = [("37d20919a9", "f77309ddd7", ["silo-core/contracts/Silo.sol", "silo-core/contracts/SiloFactory.sol", "silo-core/contracts/SiloLens.sol", "silo-core/contracts/lib/SiloLensLib.sol"],
           "between the initial commit f77309dd and the final commit 2ad3aec6 the file changed in release commits (#1761 'expose decimals offset for share tokens', #1783 'silo ID for v3', "
           "#1764/#1785 licences, 'silo lens getVersions', #1796 'linter fixes'), none of which the report names as the fix of a finding,"),
          ("c11b018fae", "f77309ddd7", ["silo-core/contracts/lib/SiloLensLib.sol"],
           "between the initial commit f77309dd and the final commit 39d5d6e4 the file changed in 64073961 ('silo lens getVersions', release 4.0.0), which the report names as the fix of no finding,"),
          ("24d55a6a48", "8b56c53", ["silo-core/contracts/interestRateModel/InterestRateModelV2Factory.sol"],
           "between the initial commit 8b56c53 and the latest commit 3db357d the file changed in #1192 ('InterestRateModelV2Factory reorg protection'), which the report does not name as the fix of any finding,")]
    for pre, ini, paths, why in R5:
        rep = by(pre)
        I = full(ini)
        for b in [b for b in d["bindings"] if b["reportId"] == rep["id"] and same(b.get("codeMatch")) and b["codeMatch"]["repoPath"] in paths]:
            st = rule5_fallback(d, pid, b, rep, I, why)
            log(pid, b["sourcePath"], b["contractIds"], 5, f"same code at the final commit -> {st} (compared with the initial commit {I[:8]})")


# ============================================================================================== stargate-v2
def stargate_v2():
    pid = "stargate-v2"
    d = doc("full-version-stargate-v2.v1.json")
    sp = "src/messaging/CreditMessagingMintableBurnable.sol"
    zp = next(r for r in d["reports"] if r["id"] == "stargate-v2-zellic-credit-messaging")
    unh = next(r for r in d["reports"] if r["id"] == "stargate-v2-unh-iol-credit-messaging")
    zb = next(b for b in d["bindings"] if b["reportId"] == zp["id"] and b["sourcePath"] == sp)
    ub = next(b for b in d["bindings"] if b["reportId"] == unh["id"] and b["sourcePath"] == sp)
    withdraw(d, pid, zp["sha256"], sp, zb.get("contractIds"),
             f"{RULE[1]}: the Zellic Patch Review's Scope (page 5) sets the target as 'Only changes between 1d37fcc...c2c9c7f'. A diff-only review does not credit the whole file as same code; "
             "the file falls back to its full-scope review, UNH-IOL's assessment, whose Scope (page 5) lists CreditMessagingMintableBurnable.sol at c2c9c7fb.",
             1, "same code (Zellic patch diff) -> same code (UNH-IOL full-scope review at c2c9c7fb)")
    m = cm(one_deployed(ub["contractIds"][0], sp), zb["codeMatch"]["repo"], "c2c9c7fb0a3867b590257fea6ee13ad87a24ed56", zb["codeMatch"]["repoPath"])
    assert same(m)
    ub["codeMatch"] = m
    ub["note"] = ((ub.get("note") or "") + " " if ub.get("note") else "") + (
        f"{RULE[1]}: this full-scope review replaces the Zellic Patch Review (a diff-only review) as the same-code evidence. UNH-IOL's Scope (page 5) lists "
        "packages/stg-evm-v2/src/messaging/CreditMessagingMintableBurnable.sol in stargate-protocol/stargate-v2 at f123e95d, 7c50c9b2 and c2c9c7fb; the deployed file is identical to the file at c2c9c7fb.")
    # OZ 4.9 'EIP712.sol' binding on the flattened LPToken.sol: rule2_pass checks the EIP712 declaration's history.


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
# The repository was continued under another name with the full history (0x-monorepo -> 0xProject/protocol).
ALT_REPO = {"zerox-exchange-proxy": ["0xProject/protocol"]}
# The library moved the file after the reviewed release: (pid, sourcePath) -> later repo path.
ALT_PATH = {}
# version-not-found cases checked by hand (closest version in the history differs): key -> rule-2 note.
VNF_DECIDED = {}
DECL_NOTES = []  # flattened files whose reviewed declaration was found in a descending commit


def vnf(pid, sp, commits, note):
    for c in commits:
        VNF_DECIDED[(pid, sp, c)] = note


vnf("zerox-exchange-proxy", "/Users/michaelzhu/protocol/contracts/staking/contracts/src/Staking.sol",
    ["b8e01d7be535196a3145a431291183ecfbb333c6", "d21f978deff1be9321837c0d202ff188d94cb28c"],
    "no commit of contracts/staking/contracts/src/Staking.sol in 0xProject/0x-monorepo (77 commits) or its continuation 0xProject/protocol (78 commits) holds the deployed code "
    "(the closest, 74a2c3a1, differs in 13 normalized statements), so the deployed version is not in public history and cannot be shown to descend from the reviewed commit.")


def all_rulings(pid):
    """(doc, ruling) for every credit ruling of pid in any supplement file."""
    out = []
    for f in sorted(os.listdir(SUP)):
        if not f.endswith(".json") or "audit-search" in f:
            continue
        try:
            x = json.load(open(os.path.join(SUP, f)))
        except Exception:
            continue
        if isinstance(x, dict) and any(r.get("protocolId") == pid for r in x.get("creditRulings", [])):
            dd = doc(f)
            out += [(dd, r) for r in dd.get("creditRulings", []) if r.get("protocolId") == pid]
    return out


def rule2_pass(pids):
    for pid in pids:
        RUL = all_rulings(pid)
        for f in supp_files(pid):
            d = doc(f)
            for b in d["bindings"]:
                if b.get("protocolId") != pid or not b.get("codeMatch") or b["codeMatch"].get("state") != "source-differs":
                    continue
                sha, sp = b["citation"]["documentSha256"], b["sourcePath"]
                weak = [r for _, r in RUL if r["documentSha256"] == sha and r["sourcePath"] == sp and r["ruling"] == "weak" and r.get("reason") == "earlier-version"
                        and (not r.get("contractIds") or not b.get("contractIds") or set(r["contractIds"]) & set(b["contractIds"]))]
                if not weak:
                    continue
                m = dict(b["codeMatch"])
                if not m.get("reviewedCommit"):
                    # The report names no commit but lists the reviewed file's git blob SHA-1 (e.g. Consensys 0x v3):
                    # the reviewed commit is a commit of the path history holding that blob.
                    import re as _re
                    h = _re.findall(r"\b[0-9a-f]{40}\b", b["citation"]["quote"])
                    rc = blob_commit(m["repo"], m["repoPath"], h[0]) if h else None
                    if not rc:
                        no_descent(d, pid, b, f"the report names no commit and the reviewed file (git blob {h[0][:12] if h else '?'}) is not found in the history of {m['repo']}:{m['repoPath']}, "
                                              "so the deployed version cannot be shown to descend from the reviewed code.")
                        continue
                    m["reviewedCommit"] = rc
                key = (pid, sp, m["reviewedCommit"])
                if key in RULE2_OVERRIDE:
                    v, note = RULE2_OVERRIDE[key]
                    if v == "no-descent":
                        no_descent(d, pid, b, note)
                    continue
                cids = cids_of(pid, b)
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
                if (pid, sp) in ALT_PATH:
                    for h, x in deps.items():
                        if verdicts[h][0] == "version-not-found":
                            c2 = find_version(x, m["repo"], ALT_PATH[(pid, sp)], None, pages=10)
                            if c2 and descends(m["repo"], m["reviewedCommit"], c2):
                                verdicts[h] = ("descends", c2, None)
                for repo2 in ALT_REPO.get(pid, []):
                    for h, x in deps.items():
                        if verdicts[h][0] == "version-not-found":
                            c2 = find_version(x, repo2, m["repoPath"], None, pages=10)
                            if c2 and descends(repo2, m["reviewedCommit"], c2):
                                verdicts[h] = ("descends", c2, None)
                # Flattened deployed files: look for the reviewed declaration (contract named after the reviewed file) in the history.
                name = os.path.basename(m["repoPath"] or "")[:-4]
                for h, x in deps.items():
                    if verdicts[h][0] == "version-not-found" and name:
                        v, want = decl_version(x, name, m["repo"], m["repoPath"])
                        if v and descends(m["repo"], m["reviewedCommit"], v):
                            verdicts[h] = ("descends", v, None)
                            DECL_NOTES.append((pid, sp, name, v))
                        elif v:
                            rvd = extract_decl(fetch(m["repo"], m["reviewedCommit"], m["repoPath"]), name)
                            eq = next((y for y in path_commits(m["repo"], m["repoPath"], v, 5)
                                       if rvd and extract_decl(fetch(m["repo"], y, m["repoPath"]), name) is not None
                                       and fvlib.compare(rvd, extract_decl(fetch(m["repo"], y, m["repoPath"]), name))["state"] == "identical"), None)
                            verdicts[h] = ("descends-equivalent", v, eq) if eq else ("no-descent-decl", v, None)
                if {v[0] for v in verdicts.values()} == {"no-descent-decl"}:
                    v = next(iter(verdicts.values()))
                    no_descent(d, pid, b, f"the deployed {sp} is a flattened file; its {name} declaration equals {name} in {m['repo']} at {v[1][:8]}, which does not descend from the "
                                          f"reviewed commit {m['reviewedCommit'][:8]} (GitHub compare: {compare_status(m['repo'], m['reviewedCommit'], v[1])}), and no ancestor of it holds "
                                          "the reviewed declaration, so the deployed version cannot be shown to be a later version of the reviewed code.")
                    continue
                if {v[0] for v in verdicts.values()} == {"version-not-found"} and key in VNF_DECIDED:
                    no_descent(d, pid, b, VNF_DECIDED[key])
                    continue
                vs = {v[0] for v in verdicts.values()}
                if vs <= {"descends", "descends-equivalent"}:
                    continue
                if vs == {"no-descent"}:
                    vc = sorted({v[1][:8] for v in verdicts.values()})
                    note = (f"the deployed file's code is found in {m['repo']} at {', '.join(vc)}, which does not descend from the reviewed commit {m['reviewedCommit'][:8]} "
                            f"(GitHub compare: {compare_status(m['repo'], m['reviewedCommit'], next(iter(verdicts.values()))[1])}), and no ancestor of it holds the reviewed file, "
                            "so the deployed version cannot be shown to be a later version of the reviewed code.")
                    no_descent(d, pid, b, note)
                elif vs <= {"descends", "descends-equivalent", "no-descent"} and cids:
                    # Mixed: split the earlier-version ruling to the contracts whose deployed version descends.
                    good, bad = [], []
                    for cid in cids:
                        hs = {fvlib.sha(x) for x in deployed(cid, sp)}
                        (bad if any(verdicts[h][0] == "no-descent" for h in hs) else good).append(cid)
                    for dd, r in RUL:
                        if r in weak:
                            r["contractIds"] = sorted(set(r.get("contractIds") or cids) & set(good))
                    vc = sorted({v[1][:8] for v in verdicts.values() if v[0] == "no-descent"})
                    b["note"] = ((b.get("note") or "") + " " + f"{RULE[2]}: for {', '.join(sorted(bad))} the deployed version (code at {', '.join(vc)} in {m['repo']}) does not "
                                 f"descend from the reviewed commit {m['reviewedCommit'][:8]}: Audit found, code not confirmed; for the other contracts it descends (earlier version).").strip()
                    log(pid, sp, bad, 2, "earlier version -> code not confirmed (no descent, these contracts only)")
                else:
                    MANUAL.append({"protocolId": pid, "file": f, "sourcePath": sp, "repo": m["repo"], "reviewedCommit": m["reviewedCommit"], "repoPath": m["repoPath"], "verdicts": sorted(vs), "contractIds": len(cids)})


PROTOCOLS = [llamapay, sablierlockup, uma_oov3, entrypoint_v08, uniswapx_v2, angletransmuter, seaport_v16, pooltogetherv5, stargate_v2, layerzero_v2, superformv1,
             polygon_pos_bridge, circle_cctp_v2, usdt0, silo]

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
