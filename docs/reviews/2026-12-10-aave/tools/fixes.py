"""Per-protocol corrections for the 2026-12-10 rules review (one function per protocol id)."""
import copy, os, json
import apply as A
from apply import RULE, doc, cit, check_quote, recite, withdraw, rule5_fallback, log, add_search, search_reports
from g4lib import *


def by_sha(d, pre):
    return next(r for r in d["reports"] if r["sha256"].startswith(pre))


def bindings_of(pid, pre):
    """(file, doc, binding) for every binding of pid citing the report with sha prefix pre."""
    for f in A.supp_files(pid):
        d = doc(f)
        for b in d["bindings"]:
            if b.get("protocolId") == pid and b.get("sourcePath") and b["citation"]["documentSha256"].startswith(pre):
                yield f, d, b


def generic_rule5(pid):
    """Rule 5 on every same-code binding bound at a later commit than the earliest commit the report cites."""
    done = set()
    for f in A.supp_files(pid):
        if f.startswith("library-"):
            continue
        d = doc(f)
        reps = {r["id"]: r for r in d.get("reports", [])}
        for b in d["bindings"]:
            m = b.get("codeMatch") or {}
            r = reps.get(b.get("reportId"), {})
            if b.get("protocolId") != pid or not same(m) or len(r.get("citedCommits") or []) < 2:
                continue
            R, B, rp = m["repo"], m["reviewedCommit"], m["repoPath"]
            cited = {x["sha"] for x in r["citedCommits"] if x.get("repo", R) == R}
            anc = [s for s in cited if s != B and compare_status(R, s, B) == "ahead"]
            if not anc:
                continue
            first = next(s for s in anc if all(s == t or compare_status(R, s, t) == "ahead" for t in anc))
            key = (b["citation"]["documentSha256"], b["sourcePath"], tuple(b.get("contractIds") or []))
            if key in done:
                continue
            o = ghapi(f"repos/{R}/compare/{first}...{B}?per_page=250")
            rng = {c["sha"] for c in o.get("commits", [])}
            touching = [c for c in path_commits(R, rp, B, 3) if c in rng]
            other = [c for c in touching if c not in cited]
            if not other:
                continue
            a = fetch(R, first, rp)
            if a is not None and fvlib.compare(a, fetch(R, B, rp))["state"] in ("identical", "imports-only"):
                continue
            done.add(key)
            msgs = "; ".join(f"{c[:8]} '{ghapi(f'repos/{R}/commits/{c}')['commit']['message'].splitlines()[0][:70]}'" for c in other)
            why = (f"the report names {', '.join(sorted(s[:8] for s in cited))} as its reviewed and fix commits; between its first reviewed commit {first[:8]} and {B[:8]} "
                   f"this file also changed in {msgs}, which the report does not name as the fix of any of its findings,")
            if a is None:
                b["note"] = (f"{RULE[5]}: {why} and the file does not exist at {first[:8]}, so the report reviewed it only as a later change: Audit found, code not confirmed.")
                b["codeMatch"] = dict(m, state="not-established", statements=None, reviewedSha256=None)
                d.setdefault("creditRulings", []).append(A.ruling(pid, r["sha256"], b["sourcePath"], "weak", b["note"], "commit-not-public", b.get("contractIds")))
                st = "code not confirmed"
            else:
                st = rule5_fallback(d, pid, b, r, first, why)
            log(pid, b["sourcePath"], b.get("contractIds"), 5, f"same code at {B[:8]} -> {st} (compared with {first[:8]}, {r['firm']} {r['title'][:30]})")


def aave():
    pid = "aave"
    # Rule 1: ChainSecurity and Tomer V3.8 are change reviews; Certora's V3.8 assessment lists the whole files.
    for pre, why in (("5fafcfce", "ChainSecurity's Aave V3.8 assessment reviewed 'the change between v3.7 release and Version 1 commit' and Version 2 'as the delta on top of Version 1' (Scope, page 4)"),
                     ("3d8f1e3f", "Tomer Security First 'reviewed the implementation of the recommended change in the referenced commit' (page 2); its review summary says 'The reviewed change is limited to the guard addition'")):
        seen = set()
        for f, d, b in list(bindings_of(pid, pre)):
            k = (b.get("sourcePath"), tuple(b.get("contractIds") or []))
            if k in seen or not same(b.get("codeMatch")):
                continue
            seen.add(k)
            withdraw(d, pid, b["citation"]["documentSha256"], b["sourcePath"], b.get("contractIds"),
                     f"{RULE[1]}: {why}. A diff-only review does not credit the whole file as same code; Certora's Aave V3.8 assessment, whose scope lists the file, remains.",
                     1, "diff-only V3.8 same-code credit withdrawn")
    # Rule 3: DefaultReserveInterestRateStrategyV2 is named only in findings of the two v3.3 reports.
    for pre, where in (("fd4d5727", "Certora's Pool v3.3 report names it only in a finding (page 10); its scope list (page 3) does not list it"),
                       ("93cb27ce", "Sherlock's v3.3 contest report names it only in finding L-1 (page 4); its scope file list (page 2) does not list it")):
        seen = set()
        for f, d, b in list(bindings_of(pid, pre)):
            if not (b.get("sourcePath") or "").endswith("DefaultReserveInterestRateStrategyV2.sol"):
                continue
            k = (b.get("sourcePath"), tuple(b.get("contractIds") or []))
            if k in seen:
                continue
            seen.add(k)
            withdraw(d, pid, b["citation"]["documentSha256"], b["sourcePath"], b.get("contractIds"), f"{RULE[3]}: {where}, so the file is not in scope.", 3,
                     "credit withdrawn (named only in a finding)")
    # Rule 3 re-citations to a scope statement that covers the file (status unchanged).
    gho = cit(by_sha(doc("full-version-aave.v1.json"), "a9802056")["sha256"], 4,
              "This review was conducted on the ﬁles hosted on the aave/gho and were assessed at the following commits.", "Security Assessment Summary")
    try:
        check_quote(gho)
    except AssertionError:
        gho["quote"] = "This review was conducted on the files hosted on the aave/gho and were assessed at the following commits."
        gho["quoteSha256"] = qsha(gho["quote"])
    for f, d, b in list(bindings_of(pid, "a9802056")):
        if "GHO-" in (b["citation"].get("section") or b["citation"].get("locator") or ""):
            recite(pid, b, copy.deepcopy(gho), "aave/gho repository/", "the report's Security Assessment Summary (page 4) states the review covered the files hosted on aave/gho at the listed commits.")
    generic_rule5(pid)
    # Rule 5: Savant (v3.6) lists VariableDebtToken.sol; between its reviewed commit e34aaaa8 and 4df386b1 the file changed only in 0e4bedf6,
    # which the report gives as the fix of its Issue 6 ('Status Fixed at 0e4bedf6', page 14), so 4df386b1 counts as reviewed for this file.
    R, F = "aave-dao/aave-v3-origin", ghapi("repos/aave-dao/aave-v3-origin/commits/4df386b1")["sha"]
    for f, d, b in list(bindings_of(pid, "47894430")):
        if b["sourcePath"].endswith("protocol/tokenization/VariableDebtToken.sol") and (b.get("codeMatch") or {}).get("state") == "source-differs":
            m = cm(one_deployed(cids_of(pid, b)[0], b["sourcePath"]), R, F, b["codeMatch"]["repoPath"])
            assert same(m)
            b["codeMatch"] = m
            b["note"] = ((b.get("note") or "") + " " + f"{RULE[5]}: the report audited e34aaaa8 (Scope, page 1); between e34aaaa8 and 4df386b1 the file changed only in 0e4bedf6, the fix of "
                         "the report's Issue 6 ('Status Fixed at 0e4bedf6', page 14), so 4df386b1 counts as reviewed. The deployed file has the same code as 4df386b1.").strip()
            A.drop_rulings(d, b["citation"]["documentSha256"], b["sourcePath"], b.get("contractIds"), kinds=("weak",), reasons=("earlier-version",), pid=pid)
            log(pid, b["sourcePath"], b.get("contractIds"), 5, "earlier version -> same code (Savant, reviewed at 4df386b1 by rule 5)")
    for x in json.load(open(os.path.join(HERE, "rule2-manual-aave.first.json"))) if os.path.exists(os.path.join(HERE, "rule2-manual-aave.first.json")) else []:
        if x["verdicts"] == ["version-not-found"]:
            A.vnf(pid, x["sourcePath"], [x["reviewedCommit"]],
                  f"no commit of {x['repoPath']} in {x['repo']} (default branch) or in aave-dao/aave-v3-origin holds the deployed code, so the deployed version is not in public "
                  f"history and cannot be shown to descend from the reviewed commit {x['reviewedCommit'][:8]}.")


def shadow_no_descent(pid):
    """After rule2_pass: a no-descent credit on a file where another report still gives a descending earlier version would hide that
    status (the site ranks 'code not confirmed' above 'earlier version'). Withdraw it, with a note naming the other report."""
    RUL = A.all_rulings(pid)
    ev = {}
    for f in A.supp_files(pid):
        for b in doc(f)["bindings"]:
            if b.get("protocolId") != pid or (b.get("codeMatch") or {}).get("state") != "source-differs" or "Rule 2" in (b.get("note") or ""):
                continue
            sha = b["citation"]["documentSha256"]
            if any(r["documentSha256"] == sha and r["sourcePath"] == b["sourcePath"] and r["ruling"] == "weak" and r.get("reason") == "earlier-version" for _, r in RUL):
                ev.setdefault(b["sourcePath"], []).append((set(cids_of(pid, b)), b))
    for f in A.supp_files(pid):
        d = doc(f)
        for b in d["bindings"]:
            if b.get("protocolId") != pid or "no descent" not in (b.get("note") or "") and "does not descend" not in (b.get("note") or ""):
                continue
            cs = set(cids_of(pid, b))
            other = [o for oc, o in ev.get(b["sourcePath"], []) if oc & cs]
            if not other:
                continue
            o = other[0]
            withdraw(d, pid, b["citation"]["documentSha256"], b["sourcePath"], b.get("contractIds"),
                     f"{RULE[2]}: this report reviewed a version of the file that the deployed code does not descend from (see the binding note), so it does not credit "
                     f"the deployed code; the file's status comes from {o['reportId']} at {o['codeMatch']['reviewedCommit'][:8]}, which the deployed version descends from.",
                     2, "no-descent credit withdrawn: another report gives a descending earlier version")


PER = {"aave": aave}
POST = {"aave": [shadow_no_descent]}
