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


PROTOCOLS = [llamapay, sablierlockup]

if __name__ == "__main__":
    only = sys.argv[1:]
    for f in PROTOCOLS:
        if not only or f.__name__ in only:
            f()
    flush()
    json.dump(LOG, open(os.path.join(HERE, "apply-log.json"), "w"), indent=1)
    print(len(LOG), "changes;", sorted(TOUCHED))
