"""Review 2026-12-21 Euler: apply the owner-approved rules of 2026-12-09 (and the true-positive / true-negative rules
they rest on) to the Euler V2 evidence.

Idempotent: every touched supplement is first restored from origin/main, then all corrections are applied.
Corrections are credit rulings (explorer rule R5) in full-version-euler.v1.json, which loads before the Part 2 files,
plus audit-search entries for files that end with no credited report. Euler rulings of recompare-2026-11-28.v1.json
that a correction replaces are removed there (only protocolId "euler" entries).

Run from this folder:  EV=<evidence repo> python3 apply.py <part2 export of main>
"""
import copy, json, os, subprocess, sys
from eulib import (EV, SUP, SUPP, SEARCH, fetch, cm, same, stmt, deployed, one_deployed, descent_verdict, descends, fvlib,
                   load, save, qsha, quote_on_page, pages, role, range_commits, commit_prs, ghapi)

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
    cat = json.load(open(os.path.join(EV, "data/catalog/euler-b700c1cfc1a5791c.json")))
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


# ============================================================================== reviewed commits, rule 5
# Rule 5 exclusions: (document prefix, commit prefix, source path) -> why the final / fix-review commit does not count.
R5_EXCLUDE = {
    ("c90719f0", "55d1a1f", "lib/euler-vault-kit/src/EVault/modules/Vault.sol"):
        "ChainSecurity's Version 2 (55d1a1fd, 'first round of fixes', page 5) holds changes to Vault.sol made between Version 1 and Version 2 to fix other "
        "reviews' findings (yAudit #137, OpenZeppelin #201, the Cantina candidate #204, #211, #220 and Certora I-02 #226: maxDeposit/maxMint rework, skim order), "
        "which ChainSecurity names neither as its fixes nor in its Changes in Version 2 (section 2.2.15)",
    ("c90719f0", "55d1a1f", "lib/euler-vault-kit/src/EVault/Dispatch.sol"):
        "ChainSecurity's Version 2 (55d1a1fd, 'first round of fixes', page 5) holds changes to Dispatch.sol made between Version 1 and Version 2 for other "
        "reviews (OpenZeppelin #201, the Cantina candidate #204, Spearbit-121 #232 'pack data efficiently in delegateToModuleView', Certora I-02 #226), "
        "which ChainSecurity does not name as its fixes",
    ("c90719f0", "55d1a1f", "lib/euler-vault-kit/src/EVault/modules/BalanceForwarder.sol"):
        "ChainSecurity's Version 2 (55d1a1fd, 'first round of fixes', page 5) holds changes to BalanceForwarder.sol made between Version 1 and Version 2 "
        "outside ChainSecurity's findings (#170 'remove E_BalanceForwarderUnsupported error', the Cantina candidate #204, OpenZeppelin #201)",
    ("d62a6db0", "617f3aa", "src/EulerEarn.sol"):
        "Spearbit's summary (page 4) names 642d87...a1e6 as the reviewed commit and 617f3a...7f2a as the 'Fix commit'. Between them EulerEarn.sol also "
        "changed in pull requests #127 (configurable smearing period) and #130 (skim()), which the report does not name as fixes of its findings",
}


# Rule 5, per file: a fix-review commit counts only when every pull request that changed the file after the initial reviewed
# commit is one the report names as a fix (PR numbers from the report text).
R5_FIX = {
    ("d62a6db0", "617f3aa"): {"initial": "642d8796feb939b2c29e54ed253042d7d143a1e6",
                              "prs": {94, 102, 105, 106, 107, 109, 110, 111, 112, 113, 114, 116, 117, 118, 119, 131, 132, 155},
                              "label": "Spearbit's summary (page 4) names 642d87...a1e6 as the reviewed commit and 617f3a...7f2a as the 'Fix commit'"},
}


def r5_ok(sha, commit, repo, path):
    k = (sha[:8], commit[:7])
    if k not in R5_FIX:
        return True, None
    spec = R5_FIX[k]
    bad = []
    for c in range_commits(repo, spec["initial"], commit, path):
        prs = commit_prs(repo, c)
        if not prs or not any(n in spec["prs"] for n, _ in prs):
            bad.append((c[:8], prs[0] if prs else None))
    if not bad:
        return True, None
    names = sorted({f"#{p[0]} ({p[1]})" for _, p in bad if p})
    return False, (f"{spec['label']}. Between them {path} also changed in " + (", ".join(names) if names else "commits outside pull requests")
                   + ", which the report does not name as fixes of its findings")


def reviewed_commits(sha, sp):
    """[(full commit, repos)] of a held document's reviewed commits (commit roles), minus the rule-5 exclusions for sp."""
    e = role.__globals__["roles"]().get(sha)
    out = []
    for c in (e or {}).get("commits", []):
        if c.get("role") != "reviewed" or not c.get("full"):
            continue
        if (sha[:8], c["commit"], sp) in R5_EXCLUDE:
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


def recheck(sha, sp, cids, repo, rp, why, rule, before, citation=None, file=None, basis=None, shown_cms=()):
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
        ok, why5 = r5_ok(sha, c, repo, rp)
        if not ok:
            why = f"{why} {RULE[5]}: {why5}, so {c[:8]} does not count as reviewed for this file."
            continue
        commits.append((c, r))
    excl = [k for k in R5_EXCLUDE if k[0] == sha[:8] and k[2] == sp]
    if excl:
        why = f"{why} {RULE[5]}: {R5_EXCLUDE[excl[0]]}, so {excl[0][1]} does not count as reviewed for this file."
    rel = repo_rel(sp, repo)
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
    for r in doc(SUPP)["reports"]:
        rc = r.get("reviewedCommit")
        if r["id"] in fixed:
            r["reviewedCommit"] = fixed[r["id"]]
        elif rc and (role(r["sha256"], rc) or {}).get("role") != "reviewed":
            rev = [c for c, _ in reviewed_commits(r["sha256"], None) if len(c) == 40]
            r["reviewedCommit"] = rev[0] if rev else None
        if r.get("reviewedCommit") != rc:
            LOG.append({"record": r["id"], "reviewedCommit": [rc, r.get("reviewedCommit")]})


def rule3_and_1():
    for (sha, sp), e in sources_of_export().items():
        cids = sorted(e["cids"])
        p = sha[:8]
        if p in DIFF_ONLY:
            pg, q, why = DIFF_ONLY[p]
            assert quote_on_page(sha, pg, q)
            withdraw(sha, sp, cids, f"{RULE[1]}: {why}. A diff-only review does not credit the whole file.", 1, "/".join(sorted(e["groups"])), "withdrawn")
        elif e["basis"] in ("finding", "finding-target") and p in NO_SCOPE:
            withdraw(sha, sp, cids, f"{RULE[3]}: {NO_SCOPE[p]}, so the report does not put the file in scope.", 3, "/".join(sorted(e["groups"])), "withdrawn")


def searches():
    """Audit-search entries for the files that end with no credited report."""
    allshas = {r["sha256"] for r in doc(SUPP)["reports"]}
    add_search("src/Swaps/MigrationHelper.sol", contracts_at("src/Swaps/MigrationHelper.sol"),
               "MigrationHelper.sol: the only report that names it is Enigma Dark's MigrationHelper review (July 2026, PR #423), whose Scope (page 3) says "
               "'The review was limited to the changes between the above commits' (evk-periphery diff ad5325fe...469d9cfe). A diff-only review does not credit the "
               "whole file (rule 1, owner-approved 2026-12-09), also when the diff adds the file. The deployed file is identical to the file at 469d9cfe. "
               f"Searched {DATE}: the held Euler reports ({len(allshas)}) and the audit index of docs.euler.finance/security/audits; no full-scope review names the file.",
               allshas)
    add_search("src/GovernorFactory/GovernorAccessControlEmergencyFactoryV2.sol", contracts_at("src/GovernorFactory/GovernorAccessControlEmergencyFactoryV2.sol"),
               "GovernorAccessControlEmergencyFactoryV2.sol: the only report that names it is Enigma Dark's review of EVC #209, EVK Periphery #445 and Euler Earn #46 "
               "(October 2026), whose Scope (page 3) says 'The review was limited to the changes between the above commits' (evk-periphery diff 475b0514...7c5b7249). "
               "A diff-only review does not credit the whole file (rule 1, owner-approved 2026-12-09), also when the diff adds the file. The deployed file is "
               f"identical to the file at 7c5b7249. Searched {DATE}: the held Euler reports ({len(allshas)}) and docs.euler.finance/security/audits.", allshas)


RECITE_REPO = {"6b6f9a64": "euler-xyz/ethereum-vault-connector", "5e969ea3": "euler-xyz/euler-vault-kit", "1a80d7e4": "euler-xyz/euler-price-oracle",
               "d62a6db0": "euler-legacy-xyz/euler-earn-legacy", "3d66ed06": "euler-xyz/euler-swap", "44ccb014": "euler-xyz/euler-swap",
               "8d3553b9": "euler-xyz/euler-swap"}
REPO_PREFIX = {"euler-xyz/ethereum-vault-connector": ["lib/ethereum-vault-connector/"], "euler-xyz/euler-vault-kit": ["lib/euler-vault-kit/"],
               "euler-xyz/euler-price-oracle": ["lib/euler-price-oracle/"], "euler-xyz/euler-swap": ["lib/euler-swap/"]}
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
            for p in REPO_PREFIX.get(repo, []):
                if sp.startswith(p):
                    rel = sp[len(p):]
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
            recheck(sha, sp, sorted(cids), repo, rel, f"Added in review {DATE}: the repository scope ('{q}', page {pg}) covers {rel}.", "3", "no-report")


def recite_of(sha, basis):
    if basis in ("finding", "finding-target") and sha[:8] in RECITE:
        pg, q, label = RECITE[sha[:8]]
        return cit(sha, pg, q, "Executive Summary" if "Repository" in q else "Security Review Summary"), label, "scope-folder"
    return None, None, None


def sweep():
    """Every included Euler source with a code comparison (repository and path known), except the OpenZeppelin release
    audits (oz()): compare again at the reviewed commits of its report (commit roles, rule-5 exclusions, rule 2)."""
    for (sha, sp), e in sources_of_export().items():
        if sha[:8] in (OZ50, OZ51, OZ53) or sha[:8] in DIFF_ONLY or (sha[:8] in NO_SCOPE and e["basis"] in ("finding", "finding-target")):
            continue
        repo, rp = repo_of(e)
        if not repo:
            continue
        if "/" not in sp:
            continue  # flattened file (compared by the node contract's declaration in Part 2): left as it is
        shown = [m.get("reviewedCommit") for m in e["cm"] if m.get("reviewedCommit")]
        bad = [c for c in shown if (role(sha, c) or {}).get("role") != "reviewed"]
        r5 = any(k[0] == sha[:8] and k[2] == sp for k in R5_EXCLUDE) or any(k[0] == sha[:8] and any(c.startswith(k[1]) for c in shown) for k in R5_FIX)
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
    searches()
    flush()
    json.dump(LOG, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../changes.json"), "w"), indent=1)
    for l in LOG:
        if "record" in l:
            continue
        print(l["rule"], l["sourcePath"][-60:], l["contractIds"][:3], l["before"], "->", l["after"])
