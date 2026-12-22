"""Review 2026-12-21 Euler: apply the owner-approved rules of 2026-12-09 (and the true-positive / true-negative rules
they rest on) to the Euler V2 evidence.

Idempotent: every touched supplement is first restored from origin/main, then all corrections are applied.
Corrections are credit rulings (explorer rule R5) in full-version-euler.v1.json, which loads before the Part 2 files,
plus audit-search entries for files that end with no credited report. Euler rulings of recompare-2026-11-28.v1.json
that a correction replaces are removed there (only protocolId "euler" entries).

Run from this folder:  EV=<evidence repo> python3 apply.py <part2 export of main>
"""
import copy, json, os, subprocess, sys
import re
import newfiles
sys.path.insert(0, os.path.join(os.environ.get("WEB", "/projects/sandbox/veersec"), "docs/evidence/rules-2026-12-21"))
import rules1221  # noqa: E402
from eulib import (EV, DATA, CATALOG, SUP, SUPP, SEARCH, fetch, cm, same, stmt, deployed, one_deployed, descent_verdict, descends, fvlib,
                   load, save, qsha, quote_on_page, pages, role, range_commits, commit_prs, ghapi, compare_status, norm_ws)

PID = "euler"
DATE = "2026-12-21"
RULE = {
    1: "Rule 1 (diff-only reviews, owner-approved 2026-12-09)",
    2: "Rule 2 (earlier version needs descent, owner-approved 2026-12-09)",
    3: "Rule 3 (scope only from a scope section, owner-approved 2026-12-09)",
    5: "Rule 5 (fix-review commits, owner-approved 2026-12-09)",
    6: "Rule 6 (library diff audits, owner-approved 2026-12-09)",
    "R": "Reviewed-commit rule (commit roles, owner rule 2026-11-30)",
}
FILES = {}
LOG = []
OZ = "OpenZeppelin/openzeppelin-contracts"
DOC = {  # short sha -> full sha of the held documents used below
}


def restore(name):
    subprocess.run(["git", "-C", EV, "checkout", "origin/main", "--", os.path.join("data/supplements", name)], check=True)


def doc(name):
    if name not in FILES:
        restore(name)
        FILES[name] = load(name)
    return FILES[name]


def flush():
    for name, d in FILES.items():
        save(name, d)


EXPORT = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else None


def contracts_at(sp):
    """Catalog contracts whose functions live in source path sp (from the export)."""
    return sorted({f["contractId"] for f in EXPORT["functions"] if f["protocolId"] == PID and f["sourcePath"] == sp})


def fullsha(prefix):
    for r in doc(SUPP)["reports"]:
        if r["sha256"].startswith(prefix):
            return r["sha256"]
    cat = json.load(open(os.path.join(DATA, CATALOG)))
    for r in cat["reports"]:
        if r["sha256"].startswith(prefix):
            return r["sha256"]
    raise KeyError(prefix)


def cit(sha, page, quote, section):
    assert quote_on_page(sha, page, quote), (sha[:8], page, quote[:80])
    return {"documentSha256": sha, "locator": f"page:{page};section:{section}", "page": page, "quote": quote, "quoteSha256": qsha(quote)}


def _overlap(r, cids):
    return not r.get("contractIds") or set(r["contractIds"]) & set(cids)


def clear(sha, sp, cids, kinds=("weak", "compared", "withdrawn")):
    """Remove Euler rulings for (document, path) that apply to any of cids, in full-version-euler and recompare.
    A removed ruling that also applied to other contracts at the path is re-added restricted to those contracts."""
    allc = contracts_at(sp)
    for name in (SUPP, "recompare-2026-11-28.v1.json"):
        d = doc(name)
        keep = []
        for r in d.get("creditRulings", []):
            if r.get("protocolId") == PID and r["documentSha256"] == sha and r["sourcePath"] == sp and r["ruling"] in kinds and _overlap(r, cids):
                rest = sorted((set(r.get("contractIds") or allc)) - set(cids))
                if rest:
                    r2 = copy.deepcopy(r)
                    r2["contractIds"] = rest
                    keep.append(r2)
                continue
            keep.append(r)
        d["creditRulings"] = keep


def ruling(sha, sp, cids, kind, note, reason=None, codeMatch=None, citation=None, file=None, basis=None):
    r = {"protocolId": PID, "documentSha256": sha, "sourcePath": sp}
    if cids:
        r["contractIds"] = sorted(cids)
    r["ruling"] = kind
    if reason:
        r["reason"] = reason
    if codeMatch:
        r["codeMatch"] = codeMatch
    if citation:
        r["citation"] = citation
        if file:
            r["file"] = file
        if basis:
            r["basis"] = basis
    r["note"] = note
    # Corrections go first, so they take precedence over any earlier ruling of the same key (first match wins).
    doc(SUPP).setdefault("creditRulings", []).insert(0, r)
    return r


def log(sp, cids, rule, before, after, why):
    LOG.append({"sourcePath": sp, "contractIds": sorted(cids), "rule": rule, "before": before, "after": after, "why": why})


def deps_of(cids, sp):
    out = {}
    for c in cids:
        for x in deployed(c, sp):
            out.setdefault(fvlib.sha(x), (x, []))[1].append(c)
    return out


def nocm(dep, repo, rp, commit=None):
    """codeMatch of a credit whose reviewed file cannot be compared."""
    return {"state": "not-established", "reviewedCommit": commit, "repo": repo, "repoPath": rp, "deployedSha256": fvlib.sha(dep),
            "reviewedSha256": None, "changedLines": None}


def set_compared(sha, sp, cids, repo, commit, rp, why, rule, before, citation=None, file=None, basis=None, weak_reason="earlier-version"):
    """Compare each deployed variant of sp (per contract group) with repo@commit:rp and set the source to the result:
    same code; earlier version (descends, rule 2); or code not confirmed (no descent / file absent)."""
    res = {}
    for h, (dep, cs) in deps_of(cids, sp).items():
        m = cm(dep, repo, commit, rp)
        clear(sha, sp, cs, kinds=("weak", "compared"))
        if m is None:
            raise SystemExit(f"{sp}: absent at {repo}@{commit[:8]}:{rp}")
        elif same(m):
            ruling(sha, sp, cs, "compared", f"{why} The deployed file has the same code as {repo}@{commit[:8]} ({rp}): {stmt(m)}.", codeMatch=m, citation=citation, file=file, basis=basis)
            st = "same code"
        else:
            v = descent_verdict(repo, commit, rp, dep)
            if v[0] in ("descends", "descends-equivalent"):
                n = (f"{why} The deployed file differs from {repo}@{commit[:8]} ({rp}): {stmt(m)}. Its version ({v[1][:8]}) descends from {commit[:8]}"
                     + (f" (the reviewed file is held unchanged by the ancestor {v[2][:8]})" if v[2] else "") + ".")
                ruling(sha, sp, cs, "compared", n, codeMatch=m, citation=citation, file=file, basis=basis)
                ruling(sha, sp, cs, "weak", n, reason=weak_reason)
                st = "earlier version"
            else:
                n = (f"{why} The deployed file differs from {repo}@{commit[:8]} ({rp}): {stmt(m)}. {RULE[2]}: "
                     + (f"its version ({v[1][:8]}) does not descend from {commit[:8]} and no ancestor of it holds the reviewed file"
                        if v[1] else "no commit in the public history of the file holds the deployed code")
                     + ", so it cannot be shown to be a later version of the reviewed code: Audit found, code not confirmed.")
                ruling(sha, sp, cs, "compared", n, codeMatch=m, citation=citation, file=file, basis=basis)
                st = "code not confirmed"
        log(sp, cs, rule, before, st, why)
        res[h] = st
    return res


def withdraw(sha, sp, cids, note, rule, before, after):
    clear(sha, sp, cids)
    ruling(sha, sp, cids, "withdrawn", note)
    log(sp, cids, rule, before, after, note)


def add_binding(rid, sp, cids, file, citation, basis, note):
    """A scope binding of the report record rid (the citation quotes the report's scope entry)."""
    d = doc(SUPP)
    b = {"protocolId": PID, "sourcePath": sp, "file": file, "reportId": rid, "citation": citation, "basis": basis, "pathBasis": "exact-path",
         "contractIds": sorted(cids), "note": note}
    d["bindings"].append(b)
    return b


def add_search(sp, cids, summary, shas):
    s = doc(SEARCH)
    reps = [{"firm": r["firm"], "title": r["title"], "url": r["url"], "sha256": r["sha256"]} for r in doc(SUPP)["reports"] if r["sha256"] in shas]
    s["searches"].append({"protocolId": PID, "files": [os.path.basename(sp)], "paths": [sp], "contracts": sorted(cids), "manual": True,
                          "searchedAt": DATE, "summary": summary, "reports": reps})


# ============================================================================== OpenZeppelin library files
OZ50, OZ51, OZ53 = "681c82a5", "b616df34", "5a90a4fc"
PH = {  # Contracts 5.0 Release Audit scope phases (pages 6-9)
    1: ("99a4cfca17279b77ae945b30cf9f7e87b21bf6f8", 6, "We audited the OpenZeppelin/openzeppelin-contracts repository at commit 99a4cfc and the following files were in scope"),
    2: ("8fff875589443c607ac4ef2d201a6d8bec5a43c8", 7, "We audited the OpenZeppelin/openzeppelin-contracts repository at commit 8fff875 and the following files were in scope"),
    3: ("b027c3541c03348767b62d45721eaa7d50f02b65", 7, "We audited the OpenZeppelin/openzeppelin-contracts repository at commit b027c35 and the following files were in scope"),
    5: ("adbb8c9d27e77452bc2253397908d3d044808e62", 9, "We audited the OpenZeppelin/openzeppelin-contracts repository at commit adbb8c9 and the following files were in scope"),
}
OZFILES = {  # repo path (contracts/...) -> phase
    "access/AccessControl.sol": 3, "access/Ownable.sol": 3, "access/Ownable2Step.sol": 3, "access/extensions/AccessControlEnumerable.sol": 3,
    "token/ERC721/utils/ERC721Holder.sol": 3, "proxy/Proxy.sol": 2, "proxy/transparent/ProxyAdmin.sol": 2,
    "token/ERC20/ERC20.sol": 1, "token/ERC20/extensions/ERC20Wrapper.sol": 1, "token/ERC20/extensions/ERC4626.sol": 1,
    "token/ERC1155/utils/ERC1155Holder.sol": 1, "governance/TimelockController.sol": 5,
}
PAGE_OF = {"token/ERC721/utils/ERC721Holder.sol": 8}  # Phase 3 continues on page 8


def oz():
    s50, s51, s53 = fullsha(OZ50), fullsha(OZ51), fullsha(OZ53)
    pre = "lib/openzeppelin-contracts/contracts/"
    for rel, ph in OZFILES.items():
        sp = pre + rel
        cids = contracts_at(sp)
        if not cids:
            continue
        commit, page, lead = PH[ph]
        page = PAGE_OF.get(rel, page)
        name = os.path.basename(rel)
        why = (f"The OpenZeppelin Contracts 5.0 Release Audit lists {name} in Scope Phase {ph} (page {page}: '{lead}'), so the reviewed "
               f"version of {rel} is the file at {commit[:7]}, not the commit of another phase.")
        # Rule 6: the 5.1 and 5.3 audits are diff audits of the files changed since the previous release.
        for sha, label, q, pg in ((s51, "5.1", "The scope of this audit was limited to the changes introduced in some contracts that were previously audited", 5),
                                  (s53, "5.3", "OpenZeppelin Contracts Release v5.3 Diff Audit", 1)):
            grp = [f for f in EXPORT["functions"] if f["protocolId"] == PID and f["sourcePath"] == sp and any(x["report"]["sha256"] == sha for x in f["sources"])]
            if grp:
                cs = sorted({f["contractId"] for f in grp})
                withdraw(sha, sp, cs, f"{RULE[6]}: the OpenZeppelin Contracts {label} audit is a diff audit ('{q}', page {pg}); it does not credit the whole file. "
                         f"The file falls back to the Contracts 5.0 audit, which lists {name} in Scope Phase {ph} at {commit[:7]}.", 6, grp[0]["group"], "OZ 5.0 phase binding")
        have50 = {f["contractId"] for f in EXPORT["functions"] if f["protocolId"] == PID and f["sourcePath"] == sp and any(x["report"]["sha256"] == s50 for x in f["sources"])}
        missing = sorted(set(cids) - have50)
        c = cit(s50, page, name, "Scope")
        if missing:
            add_binding("fv-euler-oz-v5-0", sp, missing, name, c, "library-same-version",
                        f"OpenZeppelin's Contracts 5.0 Release Audit lists {name} in Scope Phase {ph} (page {page}) at commit {commit[:7]}. Added in review {DATE}.")
        set_compared(s50, sp, cids, OZ, commit, "contracts/" + rel, why, "R", "see export")
    # Rule 6 on the transpiled upgradeable copy: the 5.1 audit lists AccessControlEnumerable.sol under its diff-only
    # Phase 1, so its credit is withdrawn; the 5.0 audit lists the file in Phase 3 (page 7). The upgradeable copy stays
    # inferred, as every other upgradeable copy credited from the 5.0 audit.
    sp = "lib/openzeppelin-contracts-upgradeable/contracts/access/extensions/AccessControlEnumerableUpgradeable.sol"
    cids = contracts_at(sp)
    if cids:
        withdraw(s51, sp, cids, f"{RULE[6]}: the OpenZeppelin Contracts 5.1 audit lists AccessControlEnumerable.sol under Phase 1, whose scope 'was limited to the "
                 "changes introduced in some contracts that were previously audited' (page 5). The file falls back to the Contracts 5.0 audit, Scope Phase 3 (page 7).",
                 6, "inferred", "OZ 5.0 phase binding")
        old = next(b for b in doc(SUPP)["bindings"] if b["sourcePath"] == sp and b["reportId"] == "fv-euler-oz-v5-1")
        add_binding("fv-euler-oz-v5-0", sp, cids, "AccessControlEnumerable.sol", cit(s50, 7, "AccessControlEnumerable.sol", "Scope"), "library-same-version",
                    old["note"].replace("Contracts 5.1 Release Audit", "Contracts 5.0 Release Audit (Scope Phase 3, page 7)") + f" Added in review {DATE} (rule 6).")
        ruling(s50, sp, cids, "weak", "OpenZeppelin's Contracts 5.0 Release Audit names the non-upgradeable AccessControlEnumerable.sol (Scope Phase 3, page 7); the deployed "
               "AccessControlEnumerableUpgradeable.sol is the transpiled openzeppelin-contracts-upgradeable copy, which the audit does not name, so the credit is inferred.",
               reason="inferred")


# ============================================================================== reviewed commits, rule 5
# Rule 5 exclusions: (document prefix, commit prefix, source path) -> why the final / fix-review commit does not count.
# Rule C4 (rule 5 per file, proposal 2026-12-21): later commits that a report labels as fix checks, with the label
# (page and words of the report) and the earlier reviewed commits they follow. A version-log row whose note does not
# say fixes is a reviewed version of its own and is not listed.
FIXLATER = {
    "c90719f0": {"55d1a1f": (["ae7795f"], "ChainSecurity's version table (page 5) notes Version 2 as 'first round of fixes'")},
    "5b8c5c7a": {"e6e8799": (["a89b2a4"], "ChainSecurity's version table (page 5) notes Version 2 as 'After Intermediate Report'")},
    "a5a7b24e": {"54c1af6": (["ec46a58"], "ChainSecurity's version table (page 5) notes Version 2 as 'Version with Fixes'")},
    "7f89ca57": {"8e981ae": (["e3e496f"], "ChainSecurity's version table (page 5) notes Version 2 as 'Version with fixes'"),
                 "12757bf": (["8e981ae"], "ChainSecurity's version table (page 5) notes Version 3 as 'Version with fixes'")},
    "8f210b9e": {"92b946d": (["9578317"], "MixBytes' project log (page 8) notes 92b946d as 'Commit for the reaudit'")},
    "101d8ec8": {"dfaf4e9": (["a438c1e"], "MixBytes' versions log (page 5) notes dfaf4e9 as 'Commit for the Re-audit'")},
    "43308242": {"685ee26": (["a73c52b"], "Certora's Project Scope (page 4) lists 685ee26 as 'Latest Fix Commit'")},
    "787c0d76": {"b95775f": (["12c0220"], "Pashov's summary (page 4) lists b95775f as 'Fixes review commit hash'")},
    "70209b0c": {"06c0817": (["3d70bf2", "0467fb7"], "Pashov's summary (page 4) lists 06c0817 as 'Fixes review commit hash'")},
    "d62a6db0": {"617f3aa": (["642d879"], "Spearbit's summary (page 4) lists 617f3a...7f2a as 'Fix commit'")},
    "bd64303f": {"cb4b2b1": (["eb93dbb"], "Ackee's Revision 1.1 (page 10) is the fix review on cb4b2b1")},
    "c8c3f2e2": {"fb2dd77": (["a44880b"], "Omniscia's revisions after the audited commit a44880b are alleviation (fix) revisions"),
                 "0f2192a": (["a44880b"], "Omniscia's revisions after the audited commit a44880b are alleviation (fix) revisions")},
    "a2951d73": {"eeb1847": (["c910932"], "Omniscia's revisions after the audited commit c910932 are alleviation (fix) revisions")},
    "ab891c14": {"577d199": (["69626eb"], "Omniscia's revisions after the audited commit 69626eb are alleviation (fix) revisions"),
                 "c943dcb": (["69626eb"], "Omniscia's revisions after the audited commit 69626eb are alleviation (fix) revisions")},
}
_TXT = {}


def doc_text(sha):
    if sha not in _TXT:
        p = pages(sha) or []
        _TXT[sha] = " ".join(norm_ws(x) for x in p)
    return _TXT[sha]


def named_in_report(sha, c, prs, msg):
    """How the report names a change: its commit, its pull request, or a finding id its message gives. None if not."""
    t = doc_text(sha)
    flat = t.replace(" ", "").lower()
    if c[:7].lower() in flat:
        return f"commit {c[:7]} is written in the report"
    for n, title in prs:
        if re.search(rf"(?i)(\bPR\s?#?|pull request\s?#?|pull/){n}\b", t):
            return f"pull request #{n} is named in the report"
    words = msg + " " + " ".join(x for _, x in prs)
    up = flat.upper()
    # Finding ids in each firm's format: M-01 / L-06 (Pashov), EVR-08M / EVC-01S (Omniscia), CS-EVK-002 (ChainSecurity),
    # "Issue 2.4.6" (MixBytes section numbers). Letter-spaced report text is compared with spaces removed.
    for fid in re.findall(r"\b(?:[A-Z]{1,5}-){1,2}\d{1,3}[A-Z]?\b", words):
        if fid.upper() in up:
            return f"finding {fid} of the report"
    for sec, n in re.findall(r"(?i)issue\s+(\d+\.\d+)\.(\d+)", words):
        # MixBytes numbers a finding by its section: "2.4 Low" then L-1, L-2, ... ("Issue 2.4.6" is L-6).
        m = re.search(rf"(?<![\d.]){re.escape(sec)}\s+(Critical|High|Medium|Low)\b", t)
        if m and re.search(rf"\b{m.group(1)[0]}-{int(n)}\b", t):
            return f"finding {m.group(1)[0]}-{int(n)} (section {sec}.{n}) of the report"
    return None


def c4_ok(sha, later, repo, path):
    """(ok, why): a fix-check commit `later` of the report counts for `path` when every normalized code change since the
    nearest earlier reviewed commit holding the file is a change the report names (commit, pull request or finding)."""
    spec = FIXLATER.get(sha[:8], {}).get(later[:7])
    if not spec:
        return True, None
    firsts, label = spec
    best = None
    for f7 in firsts:
        f = (ghapi(f"repos/{repo}/commits/{f7}") or {}).get("sha")
        if not f or fetch(repo, f, path) is None or compare_status(repo, f, later) not in ("ahead", "identical"):
            continue
        best = f
    if best is None:
        return False, f"{label}; no earlier reviewed commit of the report holds {path}, so the fix check does not show a review of the file"
    bad = []
    for c in range_commits(repo, best, later, path):
        o = ghapi(f"repos/{repo}/commits/{c}")
        if len(o.get("parents") or []) > 1:
            continue
        p = (o.get("parents") or [{}])[0].get("sha")
        x, y = (fetch(repo, p, path) if p else None), fetch(repo, c, path)
        if x is not None and y is not None and fvlib.compare(x, y)["state"] in ("identical", "imports-only"):
            continue
        prs = commit_prs(repo, c)
        msg = (o.get("commit", {}).get("message") or "").split("\n")[0]
        if not named_in_report(sha, c, prs, msg):
            bad.append(f"{c[:8]} ('{msg[:60]}'" + (f", #{prs[0][0]} {prs[0][1][:40]}" if prs else "") + ")")
    if not bad:
        return True, None
    return False, (f"{label}. Between {best[:8]} and {later[:8]} {path} has code changes the report does not name as fixes: "
                   + "; ".join(bad[:6]) + ("; ..." if len(bad) > 6 else ""))


C4_LOG = []


def reviewed_commits(sha, sp):
    """[(full commit, repos)] of a held document's reviewed commits (commit roles), minus the rule-5 exclusions for sp."""
    e = role.__globals__["roles"]().get(sha)
    out = []
    for c in (e or {}).get("commits", []):
        if c.get("role") != "reviewed" or not c.get("full"):
            continue
        out.append((c["full"], c.get("repos") or []))
    return out


def commit_public(repo, c):
    o = ghapi(f"repos/{repo}/commits/{c}")
    return isinstance(o, dict) and o.get("sha", "").startswith(c[:7])


def repo_rel(sp, repo):
    """The deployed file's path inside repo (lib/<name>/... prefix dropped), for the version search."""
    name = repo.split("/")[1]
    for pre in (f"lib/{name}/", f"lib/{name.replace('euler-legacy-', '')}/"):
        if sp.startswith(pre):
            return sp[len(pre):]
    return sp


def recheck(sha, sp, cids, repo, rp, why, rule, before, citation=None, file=None, basis=None, shown_cms=(), only=None, rel_override=None):
    """Compare the deployed file with every reviewed commit of the document (rule-5 exclusions applied) and set the source:
      same code at a reviewed commit                      -> same code (no weak ruling)
      else the closest reviewed commit holding the file   -> earlier version only with descent (rule 2), else code not confirmed
      else a reviewed commit of the repository not public -> weak commit-not-public
      else (no reviewed commit holds the file)            -> same code at a non-reviewed commit: weak inferred; otherwise code not confirmed"""
    commits = []
    for c, r in reviewed_commits(sha, sp):
        if len(c) < 40:
            o = ghapi(f"repos/{repo}/commits/{c}")
            if not (isinstance(o, dict) and o.get("sha", "").startswith(c)):
                continue
            c = o["sha"]
        ok, why5 = c4_ok(sha, c, repo, rp)
        if not ok:
            why = f"{why} {RULE[5]} (C4): {why5}, so {c[:8]} does not count as reviewed for this file."
            C4_LOG.append({"documentSha256": sha, "commit": c, "sourcePath": sp, "repo": repo, "repoPath": rp, "reason": why5})
            continue
        ok3, why3 = rules1221.allowed(sha, c, sp, rp)
        if not ok3:  # rule C3: a phase or repository commit counts only for the files that phase lists
            continue
        commits.append((c, r))
    if only:  # rule C3: the commits of the phase or repository that lists the file
        commits = [(c, r) for c, r in commits if any(c.startswith(o) for o in only)]
    rel = rel_override or repo_rel(sp, repo)
    res = {}
    for h, (dep, cs) in deps_of(cids, sp).items():
        shown = next((m for m in shown_cms if m.get("deployedSha256") == h), shown_cms[0] if shown_cms else None)
        best, private = None, []
        for c, r in commits:
            m = None
            for p in dict.fromkeys([rp, rel]):
                m = cm(dep, repo, c, p)
                if m is not None:
                    break
            if m is None:
                if (not r or repo in r) and not commit_public(repo, c):
                    private.append(c)
                continue
            k = (0 if same(m) else 1, (m.get("statements") or {}).get("changed") or 0)
            if best is None or k < best[0]:
                best = (k, c, p, m)
        clear(sha, sp, cs, kinds=("weak", "compared"))
        if best is not None and same(best[3]):
            _, c, p, m = best
            ruling(sha, sp, cs, "compared", f"{why} The deployed file has the same code as {repo}@{c[:8]} ({p}), a commit the report states it reviewed: {stmt(m)}.",
                   codeMatch=m, citation=citation, file=file, basis=basis)
            st = "same code"
        elif best is not None:
            _, c, p, m = best
            v = descent_verdict(repo, c, p, dep)
            if v[0] not in ("descends", "descends-equivalent") and rel != p:
                v2 = descent_verdict(repo, c, rel, dep)
                v = v2 if v2[0] in ("descends", "descends-equivalent") else v
            head = f"{why} At the reviewed commit {c[:8]} ({repo}, {p}) the deployed file differs: {stmt(m)}."
            if v[0] in ("descends", "descends-equivalent"):
                n = head + f" Its version ({v[1][:8]}) descends from {c[:8]}" + (f" (the reviewed file is held unchanged by the ancestor {v[2][:8]})" if v[2] else "") + ": Audited earlier version."
                ruling(sha, sp, cs, "compared", n, codeMatch=m, citation=citation, file=file, basis=basis)
                ruling(sha, sp, cs, "weak", n, reason="earlier-version")
                st = "earlier version"
            else:
                n = (head + f" {RULE[2]}: " + (f"its version ({v[1][:8]}) does not descend from {c[:8]} and no ancestor of it holds the reviewed file"
                                               if v[1] else "no commit in the public history of the file holds the deployed code")
                     + ", so it cannot be shown to be a later version of the reviewed code: Audit found, code not confirmed.")
                ruling(sha, sp, cs, "compared", n, codeMatch=m, citation=citation, file=file, basis=basis)
                st = "code not confirmed"
        elif private:
            n = f"{why} The reviewed commit {', '.join(x[:8] for x in private)} is not public in {repo}, so the deployed code cannot be compared with it."
            if shown and (shown.get("statements") or {}).get("state"):
                ruling(sha, sp, cs, "compared", n, codeMatch=shown, citation=citation, file=file, basis=basis)
            ruling(sha, sp, cs, "weak", n, reason="commit-not-public")
            st = "commit not public"
        else:
            n = (f"{why} The report states {'no reviewed commit' if not commits else 'reviewed commits ' + ', '.join(x[:8] for x, _ in commits)}"
                 f"{'' if not commits else ', none of which holds ' + rp + ' in ' + repo}, so the deployed code cannot be compared with the reviewed code.")
            if shown and (shown.get("statements") or {}).get("state"):
                sr = (role(sha, shown.get("reviewedCommit") or "") or {}).get("role")
                n += (f" The comparison shown is with {(shown.get('reviewedCommit') or '')[:8]}, a commit the report names only "
                      f"{'where a fix was made' if sr == 'fix' else 'without stating it as reviewed'}.")
                ruling(sha, sp, cs, "compared", n, codeMatch=shown, citation=citation, file=file, basis=basis)
                if same(shown):
                    ruling(sha, sp, cs, "weak", n + " The same code is only at that commit, so the credit is inferred.", reason="inferred")
                    st = "inferred"
                else:
                    st = "code not confirmed"
            else:
                st = "code not confirmed"
        log(sp, cs, rule, before, st, why)
        res[h] = st
    return res


def sources_of_export(sha=None, sp=None):
    """{(sha, sp): {cids, repo, rp, group, basis, page, quote}} of the included sources in the export."""
    out = {}
    for f in EXPORT["functions"]:
        if f["protocolId"] != PID or (sp and f["sourcePath"] != sp):
            continue
        for s in f["sources"]:
            if s.get("effect") not in (None, "included") or (sha and s["report"]["sha256"] != sha):
                continue
            k = (s["report"]["sha256"], f["sourcePath"])
            e = out.setdefault(k, {"cids": set(), "groups": set(), "cm": [], "basis": s["basis"], "citation": s.get("citation"), "weak": set()})
            e["cids"].add(f["contractId"])
            e["groups"].add(f["group"])
            if s.get("codeMatch"):
                e["cm"].append(s["codeMatch"])
            e["weak"].add((s.get("weak") or {}).get("reason"))
    return out


def repo_of(e):
    for m in e["cm"]:
        if m.get("repo") and m.get("repoPath"):
            return m["repo"], m["repoPath"]
    return None, None


# ============================================================================== main
# ============================================================================== rule 3 and rule 1
# Rule 3: credits that cite a finding's file reference. Reports whose summary states a repository and commit are re-cited
# to that statement (the whole repository at that commit is the scope, as in the llamapay re-citation of review g4).
RECITE = {  # document prefix -> (page, quote, file label)
    "6b6f9a64": (4, "Repository ethereum-vault-connector Commit c30606", "ethereum-vault-connector repository/"),
    "5e969ea3": (6, "Repository euler-vault-kit Commit 2bcd7e", "euler-vault-kit repository/"),
    "1a80d7e4": (5, "Repository euler-price-oracle Commit eeb184", "euler-price-oracle repository/"),
    "d62a6db0": (4, "Repository euler-earn Commit 642d87", "euler-earn repository/"),
    "3d66ed06": (4, "the Cantina team conducted a review of euler-swap on commit hash a8cf4966", "euler-swap repository/"),
    "44ccb014": (4, "the Cantina team conducted a review of euler-swap on commit hash 54c1af6d", "euler-swap repository/"),
    "8d3553b9": (4, "the Cantina team conducted a review of euler-swap on commit hash 6f5bde45", "euler-swap repository/"),
}
# Reports with no scope section that covers the cited files: finding-only credits are withdrawn.
NO_SCOPE = {
    "3cba607d": "Cantina's Euler v2 Competition report has no scope section: its Security Review Summary (page 6) says only "
                "'From May 20th to Jun 17th Cantina hosted a competition based on Euler-v2', with no repository, commit or file list, and the file is "
                "named only in a finding's context",
}
# Rule 1: reviews whose scope is only a diff.
DIFF_RANGES = {  # document -> {repository: (base, head)} from the report's 'Repository Commit' table (page 2 or 3)
    "c31387b3": {"euler-xyz/evk-periphery": ("ad5325fe", "469d9cfe")},
    "5f9be757": {"euler-xyz/ethereum-vault-connector": ("e66a518e", "883f048b"), "euler-xyz/evk-periphery": ("475b0514", "7c5b7249"),
                 "euler-xyz/euler-earn": ("e42a2a45", "7e8a1396")},
}
DIFF_ONLY = {
    "c31387b3": (3, "The review was limited to the changes between the above commits",
                 "Enigma Dark's MigrationHelper review (PR #423) is a diff review: 'The review was limited to the changes between the above commits' (Scope, page 3), "
                 "evk-periphery diff ad5325fe...469d9cfe"),
    "5f9be757": (3, "The review was limited to the changes between the above commits",
                 "Enigma Dark's review of EVC #209, EVK Periphery #445 and Euler Earn #46 is a diff review: 'The review was limited to the changes between the above "
                 "commits' (Scope, page 3), the three pull-request diffs"),
}


def fix_records():
    """Report records whose reviewedCommit is not a reviewed commit of the document (commit roles): use the reviewed one."""
    fixed = {  # documents with several reviewed commits: the initial reviewed commit the report names first
        "fv-euler-openzeppelin-evc": "69626eba206ae301b919f021e71b49feaf7ea8f5",
        "fv-euler-spearbit-euler-earn-legacy": "642d8796feb939b2c29e54ed253042d7d143a1e6",
        "fv-euler-yaudit-evk-periphery-guardians": "c8b4af83b37a49d86be379e7427ee325dfdde036",
        "fv-euler-yaudit-selector-access-control": "6c74e21ead5074df9125b1511d4613b92172bfc1",
        "fv-euler-pashov-securitize": "3d70bf28e13625d99bb3b90ab5b3d28ec2b7f264",
    }
    drafts = {"1a80d7e4": "Spearbit's Price Oracle review", "44ccb014": "Cantina's EulerSwap review of March 2025",
              "3d66ed06": "Cantina's EulerSwap Uniswap v4 hook review of April 2025"}
    for r in doc(SUPP)["reports"]:
        if r["sha256"][:8] in drafts:
            assert "DRAFT" in " ".join((pages(r["sha256"]) or [])[:2]), r["id"]
            if not r.get("draft"):
                r["draft"] = True
                LOG.append({"record": r["id"], "draft": True, "why": f"R2: {drafts[r['sha256'][:8]]} says DRAFT on its first pages"})
    for r in doc(SUPP)["reports"]:
        rc = r.get("reviewedCommit")
        if r["id"] in fixed:
            r["reviewedCommit"] = fixed[r["id"]]
        elif rc and (role(r["sha256"], rc) or {}).get("role") != "reviewed":
            rev = [c for c, _ in reviewed_commits(r["sha256"], None) if len(c) == 40]
            r["reviewedCommit"] = rev[0] if rev else None
        if r.get("reviewedCommit") != rc:
            LOG.append({"record": r["id"], "reviewedCommit": [rc, r.get("reviewedCommit")]})


DONE = set()
# S1: a report that lists its files and says that nothing else is in scope covers only the listed files, whatever a
# general sentence about the repository says.
EXPLICIT_LIST = {
    "a5a7b24e": (5, "Any files not explicilty mentioned in the Scope are not part of this review.",
                 ["src/EulerSwap.sol", "src/EulerSwapPeriphery.sol", "src/interfaces/IEulerSwap.sol", "src/interfaces/IEulerSwapPeriphery.sol",
                  "src/interfaces/IUniswapV2Callee.sol"],
                 "ChainSecurity's EulerSwap assessment lists the files it covers (Scope, page 5: src/EulerSwap.sol, src/EulerSwapPeriphery.sol and three "
                 "interfaces) and states 'Any files not explicilty mentioned in the Scope are not part of this review.'"),
}


def rule3_and_1():
    for (sha, sp), e in sources_of_export().items():
        cids = sorted(e["cids"])
        p = sha[:8]
        if p in EXPLICIT_LIST:
            pg, q, files, why = EXPLICIT_LIST[p]
            assert quote_on_page(sha, pg, q)
            if not any(sp == f or sp.endswith("/" + f) for f in files):
                withdraw(sha, sp, cids, f"{RULE[3]} (S1): {why} {os.path.basename(sp)} is not listed, so the report does not cover it; its general sentence about "
                         "the repository does not widen the listed scope.", 3, "/".join(sorted(e["groups"])), "withdrawn")
                DONE.add((sha, sp))
                continue
        if p in DIFF_ONLY:
            pg, q, why = DIFF_ONLY[p]
            assert quote_on_page(sha, pg, q)
            repo, rp = repo_of(e)
            rng = DIFF_RANGES[p].get(repo)
            base = (ghapi(f"repos/{repo}/commits/{rng[0]}") or {}).get("sha") if rng else None
            head = (ghapi(f"repos/{repo}/commits/{rng[1]}") or {}).get("sha") if rng else None
            if base and head and fetch(repo, base, rp) is None and fetch(repo, head, rp) is not None:
                # S4: the diff creates the file, so it holds every line: a full review of the file at the head.
                why2 = (f"S4 (proposal 2026-12-21): {why}. {rp} does not exist at the diff's base {base[:8]} and exists at its head {head[:8]}, "
                        "so the diff contains the whole file and the review covers all of it.")
                recheck(sha, sp, cids, repo, rp, why2, "S4", "/".join(sorted(e["groups"])), shown_cms=e["cm"])
                DONE.add((sha, sp))
            else:
                withdraw(sha, sp, cids, f"{RULE[1]}: {why}. {rp} exists at the diff's base, so the review covered only its changes; "
                         "a diff-only review does not credit the whole file.", 1, "/".join(sorted(e["groups"])), "withdrawn")
        elif e["basis"] in ("finding", "finding-target") and p in NO_SCOPE:
            withdraw(sha, sp, cids, f"{RULE[3]}: {NO_SCOPE[p]}, so the report does not put the file in scope.", 3, "/".join(sorted(e["groups"])), "withdrawn")


def searches():
    """No audit-search entry is needed: the files a diff-only review created are credited under S4."""
    return


RECITE_REPO = {"6b6f9a64": "euler-xyz/ethereum-vault-connector", "5e969ea3": "euler-xyz/euler-vault-kit", "1a80d7e4": "euler-xyz/euler-price-oracle",
               "d62a6db0": "euler-legacy-xyz/euler-earn-legacy", "3d66ed06": "euler-xyz/euler-swap", "44ccb014": "euler-xyz/euler-swap",
               "8d3553b9": "euler-xyz/euler-swap"}
REPO_PREFIX = {"euler-xyz/ethereum-vault-connector": ["lib/ethereum-vault-connector/", "lib/euler-price-oracle/lib/ethereum-vault-connector/",
                                                       "dependencies/euler-price-oracle-1/lib/ethereum-vault-connector/",
                                                       "dependencies/euler-price-oracle-1/dependencies/ethereum-vault-connector-1.0.1/"],
               "euler-xyz/euler-vault-kit": ["lib/euler-vault-kit/"],
               # 2026-12-22 build: the price oracle repository is also vendored as a soldeer dependency and under external/
               "euler-xyz/euler-price-oracle": ["lib/euler-price-oracle/", "dependencies/euler-price-oracle-1/", "external/euler-price-oracle/"],
               "euler-xyz/euler-swap": ["lib/euler-swap/"]}
REPO_CONTRACTS = {"euler-legacy-xyz/euler-earn-legacy": {"euler-earn-factory-v1", "euler-earn-implementation-v1"},
                  "euler-xyz/euler-swap": {"euler-swap-v1-factory", "euler-swap-v1-implementation", "euler-swap-v1-periphery"}}


def repo_scope_misses():
    """Files with no credited report that a repository-level scope (RECITE) covers: the file is in that repository at the
    report's reviewed commit. Adds the binding and compares (rule 2, rule 5 as everywhere)."""
    rows = {}
    for f in EXPORT["functions"]:
        if f["protocolId"] == PID and f["group"] == "no-report":
            rows.setdefault(f["sourcePath"], set()).add(f["contractId"])
    for pre, repo in RECITE_REPO.items():
        sha = fullsha(pre)
        pg, q, label = RECITE[pre]
        c = cit(sha, pg, q, "Executive Summary" if "Repository" in q else "Security Review Summary")
        rid = next(r["id"] for r in doc(SUPP)["reports"] if r["sha256"] == sha)
        for sp, cids in sorted(rows.items()):
            rel = None
            for p in sorted(REPO_PREFIX.get(repo, []), key=len):
                if sp.startswith(p):
                    rel = sp[len(p):]
            if rel is None and repo == "euler-xyz/euler-price-oracle" and sp.startswith(("src/adapter/", "src/EulerRouter.sol", "src/lib/Governable.sol")) \
                    and all(c.startswith("euler-x-") for c in cids):
                rel = sp  # 2026-12-22 build: adapters verified from the price oracle repository itself (paths src/...)
            if rel is None and cids & REPO_CONTRACTS.get(repo, set()) and sp.startswith("src/"):
                rel = sp
                cids = cids & REPO_CONTRACTS[repo]
            if rel is None or "/lib/" in "/" + rel:
                continue
            held = [x for x, _ in reviewed_commits(sha, sp) if len(x) == 40 and fetch(repo, x, rel) is not None]
            if not held:
                continue
            add_binding(rid, sp, sorted(cids), label, c, "scope-folder",
                        f"{RULE[3]}: the report's summary states the reviewed repository and commit ('{q}', page {pg}); {rel} is in {repo} at {held[0][:8]}. Added in review {DATE}.")
            recheck(sha, sp, sorted(cids), repo, rel, f"Added in review {DATE}: the repository scope ('{q}', page {pg}) covers {rel}.", "3", "no-report",
                    rel_override=rel)


def recite_of(sha, basis):
    if basis in ("finding", "finding-target") and sha[:8] in RECITE:
        pg, q, label = RECITE[sha[:8]]
        return cit(sha, pg, q, "Executive Summary" if "Repository" in q else "Security Review Summary"), label, "scope-folder"
    return None, None, None


def sweep():
    """Every included Euler source with a code comparison (repository and path known), except the OpenZeppelin release
    audits (oz()): compare again at the reviewed commits of its report (commit roles, rule-5 exclusions, rule 2)."""
    for (sha, sp), e in sources_of_export().items():
        if (sha, sp) in DONE or sha[:8] in (OZ50, OZ51, OZ53) or sha[:8] in DIFF_ONLY or (sha[:8] in NO_SCOPE and e["basis"] in ("finding", "finding-target")):
            continue
        repo, rp = repo_of(e)
        if not repo:
            continue
        if "/" not in sp:
            continue  # flattened file (compared by the node contract's declaration in Part 2): left as it is
        shown = [m.get("reviewedCommit") for m in e["cm"] if m.get("reviewedCommit")]
        bad = [c for c in shown if (role(sha, c) or {}).get("role") != "reviewed"]
        r5 = any(c[:7] in FIXLATER.get(sha[:8], {}) for c in shown)
        if not bad and not r5 and e["cm"] and all(same(m) for m in e["cm"]) and recite_of(sha, e["basis"])[0] is None:
            continue  # same code at a commit the report states as reviewed: unchanged
        why = (f"{RULE['R']}: the comparison shown used commit {bad[0][:8]}, which this report does not state as reviewed "
               f"({(role(sha, bad[0]) or {}).get('role') or 'unclassified'})." if bad else f"Review {DATE}: compared again at the reviewed commits of the report.")
        c, label, basis = recite_of(sha, e["basis"])
        if c:
            why = (f"{RULE[3]}: the credit cited a finding's file reference, which is not a scope section; the report's summary states the reviewed "
                   f"repository and commit ('{c['quote']}', page {c['page']}), which covers the file. " + why)
        recheck(sha, sp, sorted(e["cids"]), repo, rp, why, "R" if bad else ("3" if c else "check"), "/".join(sorted(e["groups"])), shown_cms=e["cm"],
                citation=c, file=label, basis=basis)


if __name__ == "__main__":
    fix_records()
    oz()
    rule3_and_1()
    sweep()
    repo_scope_misses()
    newfiles.run(sys.modules[__name__])
    searches()
    flush()
    # Checker data (rules C3 and C4) for veersec docs/evidence/rules-2026-12-21/commit-scope.v1.json.
    s50 = fullsha(OZ50)
    PHASE_FILES = {
        "99a4cfc": (6, ["ERC20.sol", "IERC20.sol", "ERC20Burnable.sol", "ERC20Capped.sol", "ERC20FlashMint.sol", "ERC20Pausable.sol", "ERC20Permit.sol", "ERC20Votes.sol",
                        "ERC20Wrapper.sol", "ERC4626.sol", "IERC20Metadata.sol", "IERC20Permit.sol", "SafeERC20.sol", "ERC1155.sol", "IERC1155.sol", "IERC1155Receiver.sol",
                        "ERC1155Burnable.sol", "ERC1155Pausable.sol", "ERC1155Supply.sol", "ERC1155URIStorage.sol", "IERC1155MetadataURI.sol", "ERC1155Holder.sol",
                        "ERC1155Receiver.sol", "StorageSlot.sol", "Checkpoints.sol"]),
        "8fff875": (7, ["draft-IERC1822.sol", "IERC1967.sol", "BeaconProxy.sol", "IBeacon.sol", "UpgradeableBeacon.sol", "ERC1967Proxy.sol", "ERC1967Utils.sol", "Proxy.sol",
                        "ProxyAdmin.sol", "TransparentUpgradeableProxy.sol", "UUPSUpgradeable.sol", "ERC2771Context.sol", "ERC2771Forwarder.sol", "VestingWallet.sol",
                        "Address.sol", "Context.sol", "EIP712.sol", "Strings.sol"]),
        "b027c35": (7, ["AccessControl.sol", "AccessControlDefaultAdminRules.sol", "AccessControlEnumerable.sol", "Ownable.sol", "Ownable2Step.sol", "Clones.sol",
                        "Pausable.sol", "ERC2981.sol", "ERC721.sol", "IERC721.sol", "IERC721Receiver.sol", "ERC721Burnable.sol", "ERC721Consecutive.sol",
                        "ERC721Enumerable.sol", "ERC721Pausable.sol", "ERC721Royalty.sol", "ERC721URIStorage.sol", "ERC721Votes.sol", "ERC721Wrapper.sol",
                        "IERC721Enumerable.sol", "IERC721Metadata.sol", "ERC721Holder.sol", "MessageHashUtils.sol"]),
        "b5a3e69": (8, ["AccessManaged.sol", "AccessManager.sol", "IAccessManager.sol", "IAccessManaged.sol", "IAuthority.sol", "Time.sol"]),
        "adbb8c9": (9, ["Initializable.sol", "ReentrancyGuard.sol", "GovernorCountingSimple.sol", "GovernorSettings.sol", "GovernorStorage.sol",
                        "GovernorTimelockAccess.sol", "GovernorTimelockControl.sol", "Governor.sol", "TimelockController.sol", "Votes.sol", "MerkleProof.sol",
                        "DoubleEndedQueue.sol"]),
    }
    entries = [{"documentSha256": s50, "commit": c, "rule": "C3", "page": pg, "only": files,
                "reason": f"the OpenZeppelin Contracts 5.0 Release Audit reviewed only these files in full at {c} (Scope, page {pg}); a file of another phase, "
                          "or one listed under 'only the changes between versions 5.0 and 4.9 were in scope', was not reviewed in full at this commit"}
               for c, (pg, files) in PHASE_FILES.items()]
    el = fullsha("9157a5f9")
    entries += [
        {"documentSha256": el, "commit": "8201164", "rule": "C3", "page": 2, "only": ["PendleUniversalOracle.sol"],
         "reason": "Electisec reviewed 82011641 for PR#78, which adds PendleUniversalOracle (page 2)"},
        {"documentSha256": el, "commit": "37fba8f", "rule": "C3", "page": 2, "only": ["CurveEMAOracle.sol"],
         "reason": "Electisec reviewed 37fba8f7 for PR#79, which adds CurveEMAOracle (page 2)"},
    ]
    sel = fullsha("f4b7d4d6")
    entries += [
        {"documentSha256": sel, "commit": "6c74e21", "rule": "C3", "page": 3, "only": ["SelectorAccessControl.sol", "GovernorAccessControl.sol", "BaseHookTarget.sol",
         "HookTargetAccessControl.sol", "CustomLiquidatorBase.sol", "SBLiquidator.sol"],
         "reason": "yAudit limited the review to 6c74e21 'for the Custom Liquidators and Selector Access Control features' (page 3), with the files of page 4"},
        {"documentSha256": sel, "commit": "ce7b05b", "rule": "C3", "page": 3, "only": ["FactoryGovernor.sol"],
         "reason": "yAudit limited the review to ce7b05b 'for the updated FactoryGovernor.sol contract' (page 3)"},
        {"documentSha256": sel, "commit": "4a4fdfd", "rule": "C3", "page": 3, "only": ["GovernorAccessControl.sol"],
         "reason": "yAudit reviewed 4a4fdfd for the refactoring of GovernorAccessControl.sol (page 3)"},
    ]
    seen = set()
    for x in C4_LOG:
        k = (x["documentSha256"], x["commit"][:7], x["sourcePath"])
        if k in seen:
            continue
        seen.add(k)
        entries.append({"documentSha256": x["documentSha256"], "commit": x["commit"][:7], "rule": "C4", "except": [x["sourcePath"]], "reason": x["reason"]})
    web = os.environ.get("WEB", "/projects/sandbox/veersec")
    with open(os.path.join(web, "docs/evidence/rules-2026-12-21/commit-scope.v1.json"), "w") as fh:
        json.dump({"schemaVersion": "poa-commit-scope-v1", "generatedBy": "poa-evidence-repo docs/reviews/2026-12-21-euler/tools/apply.py",
                   "protocols": ["euler"], "entries": entries}, fh, indent=1)
        fh.write("\n")
    json.dump(LOG, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../changes.json"), "w"), indent=1)
    for l in LOG:
        if "record" in l:
            continue
        print(l["rule"], l["sourcePath"][-60:], l["contractIds"][:3], l["before"], "->", l["after"])
