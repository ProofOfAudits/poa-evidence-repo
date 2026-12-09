"""Rule 1 (owner-approved 2026-12-09): a diff-only review does not make the whole file "Audited, same code".

Applies the rule to arbitrum-bridge (Trail of Bits 2024-10 diff review) and acrossv3 (OpenZeppelin diff reviews) in
the evidence repo at $EV (default ../ev). Idempotent: run on a clean checkout of main.
"""
import hashlib, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from arbcmp import fetch, deployed, fvlib

HERE = os.path.dirname(os.path.abspath(__file__))
EV = os.environ.get("EV", os.path.join(HERE, "..", "ev"))
SUP = os.path.join(EV, "data", "supplements")
RULE = "Rule 1 (diff-only reviews, owner-approved 2026-12-09)"


def qsha(q):
    return hashlib.sha256(q.encode("utf-8")).hexdigest()


def load(p):
    return json.load(open(os.path.join(SUP, p)))


INDENT = {"full-version-acrossv3.v1.json": 2, "full-version-acrossv3-audit-search.v1.json": 2}


def save(p, d):
    with open(os.path.join(SUP, p), "w") as f:
        json.dump(d, f, indent=INDENT.get(p, 1), ensure_ascii=False)
        f.write("\n")


def one_deployed(cid, sp):
    ds = deployed(cid, sp)
    assert ds and all(fvlib.sha(x) == fvlib.sha(ds[0]) for x in ds), (cid, sp, len(ds))
    return ds[0]


def cm_for(cids, sp, repo, commit, rp):
    """codeMatch for every contract id; they must agree."""
    out = None
    for cid in cids:
        rv = fetch(repo, commit, rp)
        assert rv is not None, (repo, commit, rp)
        c = fvlib.code_match(one_deployed(cid, sp), rv, commit, repo, rp)
        assert out is None or out == c, (cids, sp)
        out = c
    return out


def stmt_note(c):
    return f"{c['changedLines']} changed lines, {c['statements']['changed']} changed statements"


# ------------------------------------------------------------------------------------------------ arbitrum-bridge

ARB = "arbitrum-bridge"
TOB10 = "ce67f507cf97051e21bd5d005aebc988d4dfc20a084a3b875096669732334175"
BOLD = ("OffchainLabs/bold", "6b42a38fc28f9b6a7864001fe797b9f07dad6357", "contracts/{p}")
CS22 = ("OffchainLabs/nitro", "ae5c3ba600e6bd41b0e3a5090179f5f63cae6bb0", "contracts/{p}")
TOB22 = ("OffchainLabs/nitro", "cc7bd52a5ba27087a86161073f272d1f79fefa0b", "contracts/{p}")
C4REPO = ("code-423n4/2024-05-arbitrum-foundation", "fa413646bb4776c114234bcde97bab901f3653e0", "{p}")
C4_SHA = "e366c671e0adef57fea2235762ddc74c5969d9440b76886ec77177ca2e2beb49"
C4_URL = "https://docs.arbitrum.io/audit-reports/2024_06_17_code4rena_security_audit_arbos30_nitro_upgrade.pdf"
C4_ID = "fv-arbitrum-bridge-code4rena-2024-05"
C4_QUOTE = "The code under review can be found within the C4 Arbitrum BoLD repository, and is composed of 14 interfaces and 27 logic contracts written in the Solidity programming language and includes 3,603 lines of Solidity code."
C4_CIT = {"documentSha256": C4_SHA, "locator": "page:4;section:Scope", "page": 4, "quote": C4_QUOTE, "quoteSha256": qsha(C4_QUOTE), "section": "Scope"}
C4_README_SHA = None  # filled from the fetched README

# (sourcePath, contractIds, ToB-2024-10 diff touched the code?)
ARB_FILES = [
    ("src/rollup/RollupUserLogic.sol", ["arbitrum-rollup-user-logic"], False),
    ("src/osp/OneStepProofEntry.sol", ["arbitrum-one-step-proof-entry"], False),
    ("src/osp/OneStepProver0.sol", ["arbitrum-one-step-prover-0"], False),
    ("src/osp/OneStepProverMemory.sol", ["arbitrum-one-step-prover-memory"], False),
    ("src/osp/OneStepProverHostIo.sol", ["arbitrum-one-step-prover-host-io"], False),
    ("src/bridge/Bridge.sol", ["arbitrum-bridge-implementation"], False),
    ("src/osp/OneStepProverMath.sol", ["arbitrum-one-step-prover-math"], False),
    ("src/rollup/RollupProxy.sol", ["arbitrum-rollup"], False),
    ("src/libraries/DoubleLogicUUPSUpgradeable.sol", ["arbitrum-rollup-admin-logic"], False),
    ("src/bridge/AbsInbox.sol", ["arbitrum-delayed-inbox-implementation"], True),
    ("src/bridge/AbsOutbox.sol", ["arbitrum-outbox-implementation"], True),
    ("src/bridge/Inbox.sol", ["arbitrum-delayed-inbox-implementation"], True),
    ("src/bridge/SequencerInbox.sol", ["arbitrum-sequencer-inbox-implementation"], True),
    ("src/rollup/AbsRollupEventInbox.sol", ["arbitrum-rollup-event-inbox-implementation"], True),
    ("src/rollup/RollupCore.sol", ["arbitrum-rollup-admin-logic", "arbitrum-rollup-user-logic"], True),
]
# Files whose whole file a full-scope review covers at a normalized-identical version.
ARB_SAME = {"src/osp/OneStepProverMath.sol": "tob22", "src/rollup/RollupProxy.sol": "c4"}
# Full-scope earlier-version bindings to add: ConsenSys 2022-06 (contracts/src of nitro@ae5c3ba) where the file
# exists there, and the C4 BoLD contest where its scope.txt lists the file.
C4_SCOPE = {"src/rollup/RollupUserLogic.sol", "src/rollup/RollupProxy.sol", "src/bridge/SequencerInbox.sol", "src/rollup/RollupCore.sol"}


def arb():
    d = load("full-version-arbitrum-bridge.v1.json")
    reps = {r["id"]: r for r in d["reports"]}
    cs = reps["fv-arbitrum-bridge-consensys-2022-06"]
    tob22 = reps["fv-arbitrum-bridge-trailofbits-2022-10"]
    cs_cit = cs["citedCommits"][0]["citation"]
    tob22_cit = next(b["citation"] for b in d["bindings"] if b["reportId"] == tob22["id"])
    readme = fetch(C4REPO[0], C4REPO[1], "README.md")
    scope_txt = fetch(C4REPO[0], C4REPO[1], "scope.txt")
    assert readme and scope_txt
    readme_sha, scope_sha = fvlib.sha(readme), fvlib.sha(scope_txt)
    scope_list = scope_txt.split("\n")

    # The C4 report (held document: the PDF on docs.arbitrum.io).
    if C4_ID not in reps:
        d["reports"].append({
            "id": C4_ID, "protocolId": ARB, "firm": "Code4rena", "title": "Arbitrum BoLD (Findings & Analysis Report)",
            "dateLabel": "June 17, 2024 · report date (contest May 10 – May 27, 2024)", "url": C4_URL, "sha256": C4_SHA,
            "reviewedCommit": C4REPO[1],
            "gates": {"SCHEMA": "passed", "INVARIANT": "passed", "G0": "blocked", "G1": "passed", "G2": "passed", "G3": "blocked", "G4": "blocked", "G5": "passed", "G6": "blocked", "G7": "not_applicable"},
            "candidatePath": "/evidence/supplements/candidates/arbitrum-bridge-code4rena-2024-05.json",
            "citedCommits": [{"sha": C4REPO[1], "repo": C4REPO[0], "citation": C4_CIT}],
            "textKind": "pdftotext", "textExtractor": "pypdf 7.3.1",
            "note": (f"The report (page 4) puts the code under review in the C4 Arbitrum BoLD repository, code-423n4/2024-05-arbitrum-foundation. "
                     f"Its scope.txt at {C4REPO[1][:8]} (sha256 {scope_sha[:12]}, linked from the README 'Files in scope' section, README sha256 {readme_sha[:12]}) "
                     f"lists {len([x for x in scope_list if x.strip()])} files. {C4REPO[1][:8]} is the last README change before the contest opened on May 10, 2024; "
                     "src/ is unchanged from there to the repository head f6d314dc. The README also says that issues whose root cause exists in "
                     "nitro-contracts@77ee9de are out of scope, and that One Step Proof contracts are out of scope."),
        })
    bindings, rulings = d["bindings"], d["creditRulings"]
    rows = []
    for sp, cids, touched in ARB_FILES:
        bold = cm_for(cids, sp, BOLD[0], BOLD[1], BOLD[2].format(p=sp))
        tob = next(b for b in bindings if b["reportId"] == "fv-arbitrum-bridge-trailofbits-2024-10" and b["sourcePath"] == sp and sorted(b["contractIds"]) == sorted(cids))
        tob_same = tob["codeMatch"]["state"] == "source-identical" or tob["codeMatch"]["statements"]["state"] in ("identical", "imports-only")
        assert tob_same, sp
        scope_kind = {"identical": "identical", "imports-only": "identical except imports"}.get(bold["statements"]["state"])
        same_by = ARB_SAME.get(sp)
        if touched:
            assert bold["statements"]["state"] == "differs", sp
            why = (f"The reviewed changes touched this file ({bold['statements']['changed']} normalized statements differ between bold 6b42a38f "
                   f"contracts/{sp} and acb2fd27), but only the changed lines were reviewed, and no full-scope review covers an identical or "
                   "normalized-identical version of the whole file.")
        else:
            assert scope_kind, sp
            why = (f"This file's code did not change in that range (bold 6b42a38f contracts/{sp} and acb2fd27 are {scope_kind} once comments, "
                   "whitespace and pragma are removed), so the reviewed changes did not touch it.")
        tail = {"tob22": " The same code is credited by Trail of Bits' October 2022 Nitro assessment (nitro/contracts at cc7bd52a), a full-scope review of a normalized-identical version.",
                "c4": " The same code is credited by the Code4rena Arbitrum BoLD contest, whose scope.txt lists the file, at a normalized-identical version."}.get(same_by, " The file's status comes from its full-scope reviews.")
        note = (f"{RULE}: Trail of Bits reviewed only the changes to the BoLD contracts between bold 6b42a38f and nitro-contracts acb2fd27 (page 7). "
                f"{why} A diff-only review does not credit the whole file.{tail}")
        rulings.append({"protocolId": ARB, "documentSha256": TOB10, "sourcePath": sp, "contractIds": sorted(cids), "ruling": "withdrawn", "note": note})
        row = {"sourcePath": sp, "contractIds": cids, "touched": touched, "bold": bold["statements"], "added": []}

        def add(report, file, basis, cit, cm, weak_note=None, note=None):
            b = {"protocolId": ARB, "reportId": report, "sourcePath": sp, "file": file, "pathBasis": "exact-path", "basis": basis, "citation": cit, "contractIds": sorted(cids), "codeMatch": cm}
            if note:
                b["note"] = note
            bindings.append(b)
            same = cm["state"] == "source-identical" or cm["statements"]["state"] in ("identical", "imports-only")
            if not same:
                rulings.append({"protocolId": ARB, "documentSha256": cit["documentSha256"], "sourcePath": sp, "contractIds": sorted(cids), "ruling": "weak", "reason": "earlier-version", "note": weak_note})
            row["added"].append({"report": report, "state": cm["state"], "statements": cm["statements"], "same": same})

        # ConsenSys 2022-06: contracts/src of nitro@ae5c3ba (full scope) where the file exists.
        rv = fetch(CS22[0], CS22[1], CS22[2].format(p=sp))
        if rv is not None and same_by is None:
            cm = cm_for(cids, sp, CS22[0], CS22[1], CS22[2].format(p=sp))
            add(cs["id"], "contracts/src/", "scope-folder", cs_cit, cm,
                weak_note=f"The report reviewed contracts/{sp} at ae5c3ba6 (scope: the files in contracts/src); the deployed file differs ({stmt_note(cm)}).")
        if same_by == "tob22":
            cm = cm_for(cids, sp, TOB22[0], TOB22[1], TOB22[2].format(p=sp))
            add(tob22["id"], "nitro/", "scope-folder", tob22_cit, cm,
                note="The text differs only in comments, whitespace or licence lines; the code statements are identical." if cm["statements"]["state"] == "identical" else None)
        if sp in C4_SCOPE:
            assert sp in scope_list, sp
            cm = cm_for(cids, sp, C4REPO[0], C4REPO[1], C4REPO[2].format(p=sp))
            line = scope_list.index(sp) + 1
            add(C4_ID, os.path.basename(sp), "scope-folder", C4_CIT, cm,
                weak_note=f"The contest reviewed {sp} at code-423n4/2024-05-arbitrum-foundation {C4REPO[1][:8]}; the deployed file differs ({stmt_note(cm)}).",
                note=(f"The report's Scope section puts the code under review in the C4 Arbitrum BoLD repository; its scope.txt at {C4REPO[1][:8]} lists {sp} (line {line}). "
                      + ("The text differs only in comments, whitespace or licence lines; the code statements are identical. " if cm["statements"]["state"] == "identical" else "")
                      + "The README excludes issues whose root cause exists in nitro-contracts@77ee9de."))
        rows.append(row)

    # No full-scope review names these files: audit-search entries.
    s = load("full-version-arbitrum-bridge-audit-search.v1.json")
    base_reports = list(s["searches"][0]["reports"])
    if not any(r["sha256"] == C4_SHA for r in base_reports):
        base_reports.append({"firm": "Code4rena", "title": "Arbitrum BoLD (Findings & Analysis Report)", "url": C4_URL, "sha256": C4_SHA})
    for sp, cids, touched in ARB_FILES:
        row = next(r for r in rows if r["sourcePath"] == sp)
        if row["added"]:
            continue
        name = os.path.basename(sp)
        where = "absent at nitro ae5c3ba (ConsenSys 2022-06) and cc7bd52a (Trail of Bits 2022-10)"
        summary = (f"{name}: Trail of Bits' Nitro Contracts with BoLD assessment (October 2024) names nitro-contracts at acb2fd27, but its scope is only the "
                   "changes between bold 6b42a38f and acb2fd27 (page 7), and a diff-only review does not credit the whole file (rule 1, owner-approved 2026-12-09). "
                   f"No full-scope review names {name}: the file is {where}; the Code4rena Arbitrum BoLD contest repository holds it, but its scope.txt "
                   f"({C4REPO[1][:8]}) does not list it; the Arbitrum reports that target nitro-contracts after 2022 (Trail of Bits custom fee token 2023, BoLD and delay buffer 2024, "
                   "BoLD fixes 2024-12, Nitro Contracts with BoLD 2024-10) review pull requests or changes only. Searched: the Arbitrum security audit reports page (docs.arbitrum.io/audit-reports, "
                   "51 reports, all downloaded and their scope sections read) and the code-423n4/2024-05-arbitrum-foundation scope.txt and README. {n} reports checked.")
        s["searches"].append({"protocolId": ARB, "files": [name], "paths": [sp], "matchPaths": True, "contractIds": sorted(cids), "manual": True,
                              "searchedAt": "2026-12-09", "summary": summary, "reports": base_reports})
    save("full-version-arbitrum-bridge.v1.json", d)
    save("full-version-arbitrum-bridge-audit-search.v1.json", s)

    # Candidate record for the C4 report (same shape as the other Arbitrum candidates).
    cand = json.load(open(os.path.join(SUP, "candidates", "arbitrum-bridge-consensys-2022-06.json")))
    c = cand["candidate"]
    c["ingestionId"] = "full-versions-2026-12-09-" + C4_ID
    c["origin"] = {"url": C4_URL, "publisher": "Offchain Labs (docs.arbitrum.io audit reports)", "fetchedAt": "2026-12-09T00:00:00Z", "contentSha256": C4_SHA,
                   "etag": None, "contentType": "application/pdf", "discoveredVia": "https://docs.arbitrum.io/audit-reports"}
    c["report"] = {"title": "Arbitrum BoLD (Findings & Analysis Report)", "firmName": "Code4rena", "publishedAt": "2024-06-17", "reportUri": C4_URL}
    c["reviewedCode"] = {"repositoryUrl": "https://github.com/code-423n4/2024-05-arbitrum-foundation", "reviewedCommit": C4REPO[1], "recheckCommit": None, "chainId": None, "deploymentAddress": None}
    c["claims"] = [
        {"claimId": "reviewed-revision", "kind": "reviewed_revision", "target": C4REPO[1],
         "statement": "The report puts the code under review in the C4 Arbitrum BoLD contest repository; this is its last README change before the contest opened (src/ unchanged to the head f6d314dc).",
         "sourceLocation": C4_CIT, "evidenceLevel": "ai_extracted", "notes": None},
        {"claimId": "scope-repository", "kind": "scope_statement", "target": "code-423n4/2024-05-arbitrum-foundation",
         "statement": "The report names this repository as the code under review; its scope.txt lists the files in scope.",
         "sourceLocation": C4_CIT, "evidenceLevel": "ai_extracted", "notes": f"scope.txt sha256 {scope_sha}; README.md sha256 {readme_sha} (both at {C4REPO[1]})."},
    ]
    date_q = "Arbitrum BoLD Findings & Analysis Report 2024-06-17"
    cand["dateMeaning"] = "June 17, 2024 · report date (contest May 10 – May 27, 2024)"
    cand["dateCitation"] = {"documentSha256": C4_SHA, "locator": "page:1;section:Cover", "page": 1, "quote": date_q, "quoteSha256": qsha(date_q), "section": "Cover"}
    for bl in c["blockers"] + cand["validation"]["blockers"]:
        if bl["code"] == "publisher_unverified":
            bl["detail"] = "The report was obtained from the Arbitrum documentation audit reports page (docs.arbitrum.io/audit-reports)."
    with open(os.path.join(SUP, "candidates", "arbitrum-bridge-code4rena-2024-05.json"), "w") as f:
        json.dump(cand, f, indent=1, ensure_ascii=False)
        f.write("\n")
    return rows


# ------------------------------------------------------------------------------------------------ acrossv3

ACR = "acrossv3"
V5 = "06867f77941f6d9965f4fe6f9da20807a61333710ad7cf463611b036a7052fa5"
INC1 = "4ab539bf7255642d245590f530a8b91f2a742227e2475fdf937872aee3506453"
INC2 = "0ef57c665f2737653d0b7012a53f9bd9697e1693eec158555cae955412570cce"
OFT = "35335d7e323f0c8b19d918b87cad8c2aae76137ecfd45c1568fa94e641c55456"
OZ56 = "15249a5439c42a2e4805d742bbc462a61ddfe579c6dbf18abb4f543505f8e80b"
OZ50 = "681c82a5473517130c616b5868e42217c05c79f976327153c25d2f72cd4e639e"
UMA23 = "3c1b9dbecb4a0175aaf92b0730be2bc6d75892d4d695843d9fb4b1c57e173d09"

EXTRA_REPORTS = [  # published OpenZeppelin Across reports not on the Across audits page (openzeppelin.com sitemap, read 2026-12-09)
    ("Across V2 Incremental Audit", "https://www.openzeppelin.com/news/across-v2-incremental-audit", "29161b7138ac74e4a3df89acdaa3b43671f3a41fc800aadfa9dd0ff952ae4903"),
    ("Across Protocol Diff Audit -Arbitrum CustomGasToken & ExclusivityPeriod", "https://www.openzeppelin.com/news/across-protocol-diff-audit", "bd6dfbd08e4edce3b129487697ad7b34cd5e4abbf67a69238eeaaba39bea7683"),
    ("Across Linea CCTP Diff Audit", "https://www.openzeppelin.com/news/across-linea-cctp-diff-audit", "3c1321414db557ee39e97f54ad986466e243503dd1ff3144c0d1f02a5ae2e536"),
    ("Across Protocol SVM Solidity Audit", "https://www.openzeppelin.com/news/across-protocol-svm-solidity-audit", "7b3622278941acac860be56ce313f53c1e9428dcbe0e332b3c03e6102c9fbaed"),
    ("Across Audit", "https://www.openzeppelin.com/news/across-audit", "d8dd9f965c0387af6bd60e2c1c0a61dcd841eb4f374f096ed6cf83c233a52fa6"),
    ("Across Protocol OFT Integration Differential Audit", "https://www.openzeppelin.com/news/across-protocol-oft-integration-differential-audit", OFT),
    ("Across Protocol - ERC-3009 and Deterministic DepositIds Audit", "https://www.openzeppelin.com/news/across-protocol-erc-3009-and-deterministic-depositids-audit", "fd4b619cc134e57f14878aa8bacda57d2da91280aa83be3fa158c6ce3be51ead"),
    ("UMA and Across Incremental Audit", "https://www.openzeppelin.com/news/uma-and-across-incremental-audit", "c759e9c0fbb56fc54a64b72f3d202dd79d0861f0800c6dd3c98ba59fef2e6481"),
    ("Across Tron SpokePoolPeriphery Diff Audit", "https://www.openzeppelin.com/news/across-tron-spokepoolperiphery-diff-audit", "ae175358588b321eebb1db8e40879601f78217a53f8231ebb62f617414c97a96"),
    ("Across Protocol V5 Bridging System Audit", "https://www.openzeppelin.com/news/across-protocol-v5-bridging-system-audit", V5),
]

V5_1420 = "PR #1420, reviewed as the diff from eabc737 to 1420bc5"
V5_1481 = "PR #1481, reviewed as the diff from 639d0c9 to 1fb0f54"
OFT_DIFF = "a differential audit of c5d75410 against base c88ac8ad"

# (report sha, sourcePath, contractIds, what the review covered, new in that diff?)
ACR_WITHDRAW = [
    (V5, "contracts/spoke-pools/SpokePool.sol", ["acrossv3-ethereum-spokepool-2b8e84"], f"OpenZeppelin's V5 Bridging System Audit names SpokePool.sol for {V5_1481}", False),
    (INC1, "contracts/spoke-pools/SpokePool.sol", ["acrossv3-ethereum-spokepool-2b8e84"], "OpenZeppelin's Across V3 Incremental Audit names SpokePool.sol for the diff from b41fcee to 8595081 and for pull request #1", False),
    (INC2, "contracts/spoke-pools/SpokePool.sol", ["acrossv3-ethereum-spokepool-2b8e84"], "OpenZeppelin's Across V3 and Oval Incremental Audit names SpokePool.sol for audited pull requests (#514 and others)", False),
    (V5, "contracts/periphery/SpokePoolPeriphery.sol", ["acrossv3-periphery-broadcast"], f"OpenZeppelin's V5 Bridging System Audit names SpokePoolPeriphery.sol for {V5_1420}", False),
    (V5, "contracts/periphery/ERC6492SignatureHandler.sol", ["acrossv3-periphery-broadcast"], f"OpenZeppelin's V5 Bridging System Audit names ERC6492SignatureHandler.sol for {V5_1420}", True),
    (OFT, "contracts/chain-adapters/Arbitrum_Adapter.sol", ["acrossv3-arbitrum-adapter-2379b3", "acrossv3-arbitrum-adapter-35b57c"], f"OpenZeppelin's OFT Integration Differential Audit names Arbitrum_Adapter.sol for {OFT_DIFF}", False),
    (OFT, "contracts/chain-adapters/Universal_Adapter.sol", None, f"OpenZeppelin's OFT Integration Differential Audit names Universal_Adapter.sol for {OFT_DIFF}", False),
    (OFT, "contracts/libraries/OFTTransportAdapterWithStore.sol", None, f"OpenZeppelin's OFT Integration Differential Audit names OFTTransportAdapterWithStore.sol for {OFT_DIFF}", True),
    (OZ56, "node_modules/@openzeppelin/contracts/proxy/Proxy.sol", ["acrossv3-counterfactual-beacon-proxy"], "OpenZeppelin's Contracts v5.6 Audit names Proxy.sol for its diff audit between v5.4.0 (c64a1ed) and v5.6.0-rc.1 (68e4095)", False),
    (OZ56, "node_modules/@openzeppelin/contracts/proxy/utils/UUPSUpgradeable.sol", ["acrossv3-counterfactualbeacon-ea2a49"], "OpenZeppelin's Contracts v5.6 Audit names UUPSUpgradeable.sol for its diff audit between v5.4.0 (c64a1ed) and v5.6.0-rc.1 (68e4095)", False),
]
BASES = {V5_1420: ("across-protocol/contracts", "eabc73753c30bcd03fcb1b0902e0c4940724c09a"), OFT_DIFF: ("across-protocol/contracts", "c88ac8adecdea13284531c0df54f37d74b0aa08c")}

OTHERS = {"SpokePoolPeriphery.sol": ": the other OpenZeppelin reports that name it (ERC-3009 and Deterministic DepositIds at 148d643 against 041fcbf, UMA and Across Incremental scope 3 c4dd51e to d3bc16e, Tron SpokePoolPeriphery Diff fed107d to b5ba27e) are diff reviews too, and none reviewed this deployed version."}

# Full-scope fallbacks: (sourcePath, contractIds, contracts, reportId, file, citation, repo, commit, repoPath, weak-note lead)
UMA23_Q = "SpokePool.sol"
ACR_ADD = [
    ("contracts/spoke-pools/SpokePool.sol", ["acrossv3-ethereum-spokepool-2b8e84"], ["SpokePool"], "acrossv3-held-3c1b9dbecb4a", "SpokePool.sol",
     {"documentSha256": UMA23, "page": 1, "locator": "page:1", "quote": UMA23_Q, "quoteSha256": qsha(UMA23_Q)},
     "across-protocol/contracts-v2", "c01d48cdb2e72812b6b9780fe215d44faced50ba", "contracts/SpokePool.sol",
     "OpenZeppelin's UMA Across V2 audit (2023) lists contracts/SpokePool.sol in its scope at c01d48cd, the latest full-scope review that names the file (the repository later moved it to contracts/spoke-pools/)"),
    ("node_modules/@openzeppelin/contracts/proxy/Proxy.sol", ["acrossv3-counterfactual-beacon-proxy"], None, "acrossv3-held-681c82a54735", "Proxy.sol",
     {"documentSha256": OZ50, "locator": "page:7;section:Scope Phase 2", "page": 7, "quote": "ERC1967Utils.sol │ ├── Proxy.sol", "quoteSha256": "e106f9f1195fa561fae712491487f06a5a9a80a310cd09f396f2ff2c1bec336f"},
     "OpenZeppelin/openzeppelin-contracts", "8fff875589443c607ac4ef2d201a6d8bec5a43c8", "contracts/proxy/Proxy.sol",
     "OpenZeppelin's Contracts 5.0 Release Audit lists contracts/proxy/Proxy.sol in Scope Phase 2 at 8fff875, the latest full-scope release audit that names the file (5.1 to 5.6 are diff audits or do not list it)"),
    ("node_modules/@openzeppelin/contracts/proxy/utils/UUPSUpgradeable.sol", ["acrossv3-counterfactualbeacon-ea2a49"], None, "acrossv3-held-681c82a54735", "UUPSUpgradeable.sol",
     {"documentSha256": OZ50, "locator": "page:7;section:Scope Phase 2", "page": 7, "quote": "└── utils │ └── UUPSUpgradeable.sol", "quoteSha256": "7841b3b30e65e3e8920bfa434f7519cdb569ecde93038ffa3461c674530c294e"},
     "OpenZeppelin/openzeppelin-contracts", "8fff875589443c607ac4ef2d201a6d8bec5a43c8", "contracts/proxy/utils/UUPSUpgradeable.sol",
     "OpenZeppelin's Contracts 5.0 Release Audit lists contracts/proxy/utils/UUPSUpgradeable.sol in Scope Phase 2 at 8fff875, the latest full-scope release audit that names the file (5.1 to 5.6 are diff audits or do not list it)"),
]


def acr():
    d = load("full-version-acrossv3.v1.json")
    s = load("full-version-acrossv3-audit-search.v1.json")
    bindings, rulings = d["bindings"], d["creditRulings"]
    rows = []
    no_report = {}
    for sha, sp, cids, what, new in ACR_WITHDRAW:
        rid = next(r["id"] for r in d["reports"] if r["sha256"] == sha)
        bs = [b for b in bindings if b["reportId"] == rid and b["sourcePath"] == sp and (cids is None or sorted(b["contractIds"]) == sorted(cids))]
        assert bs, (rid, sp)
        ids = sorted({c for b in bs for c in b["contractIds"]})
        extra = ""
        if new:
            base = BASES[V5_1420 if "1420" in what else OFT_DIFF]
            assert fetch(base[0], base[1], sp) is None, sp
            extra = f" The file is absent at the base commit {base[1][:7]}, so the diff holds the whole file; rule 1 as approved still asks for a full-scope review (owner decision open)."
        rulings.append({"protocolId": ACR, "documentSha256": sha, "sourcePath": sp, "contractIds": ids, "ruling": "withdrawn",
                        "note": f"{RULE}: {what}. A diff-only review does not credit the whole file, and no full-scope review covers an identical or normalized-identical version.{extra} The file's status comes from its full-scope reviews."})
        rows.append({"withdrawn": rid, "sourcePath": sp, "contractIds": ids, "newInDiff": new})
        no_report.setdefault(sp, {"ids": set(), "what": [], "new": new})
        no_report[sp]["ids"].update(ids)
        no_report[sp]["what"].append(what)
    added = {}
    for sp, cids, contracts, rid, file, cit, repo, commit, rp, lead in ACR_ADD:
        cm = cm_for(cids, sp, repo, commit, rp)
        b = {"protocolId": ACR, "sourcePath": sp, "file": file, "reportId": rid, "citation": cit, "basis": "scope-list", "pathBasis": "exact-path", "contractIds": cids}
        if contracts:
            b["contracts"] = contracts
        b["codeMatch"] = cm
        b["note"] = f"{lead}. Added under {RULE.split(' (')[0].lower()}: the deployed file's diff-only credits are withdrawn."
        bindings.append(b)
        same = cm["state"] == "source-identical" or cm["statements"]["state"] in ("identical", "imports-only")
        assert not same, sp
        rulings.append({"protocolId": ACR, "documentSha256": cit["documentSha256"], "sourcePath": sp, "contractIds": cids, "ruling": "weak", "reason": "earlier-version",
                        "note": f"{lead}; the deployed file differs from {rp} at {commit[:8]} ({stmt_note(cm)}), and no later full-scope review covers the change."})
        added[sp] = cm
        rows.append({"added": rid, "sourcePath": sp, "contractIds": cids, "codeMatch": {k: cm[k] for k in ("state", "changedLines", "statements")}})
    # Files left with no full-scope review: restate their audit-search entries.
    for sp, info in no_report.items():
        if sp in added or sp.endswith("Arbitrum_Adapter.sol"):
            continue  # SpokePool/OZ files get a full-scope earlier version; Arbitrum_Adapter keeps its UMA 2022/2023 earlier versions
        name = os.path.basename(sp)
        hits = [x for x in s["searches"] if x["protocolId"] == ACR and x.get("matchPaths") and sp in (x.get("paths") or []) and set(x.get("contractIds") or []) & info["ids"]]
        covered = {c for x in hits for c in x["contractIds"]}
        assert covered >= info["ids"], (sp, info["ids"] - covered)
        for x in hits:
            reps = list(x["reports"])
            for title, url, sha in EXTRA_REPORTS:
                if not any(r["sha256"] == sha for r in reps):
                    reps.append({"firm": "OpenZeppelin", "url": url, "sha256": sha, "title": title})
            x["reports"] = reps
            x["searchedAt"] = "2026-12-09"
            x["summary"] = (f"{name}: {'; '.join(info['what'])}. That review covered only the diff, and a diff-only review does not credit the whole file "
                            f"(rule 1, owner-approved 2026-12-09)." + (" The file is new in that diff (absent at its base commit), so the diff holds the whole file; the rule as approved still asks for a full-scope review, which is an open owner decision." if info["new"] else "")
                            + " No full-scope review names this file" + OTHERS.get(name, ".") + " "
                            "Searched: the Across audits page (docs.across.to/resources/audits, 9 reports) and every Across and UMA report on openzeppelin.com (sitemap read 2026-12-09). {n} reports checked.")
            rows.append({"search": sp, "contractIds": x["contractIds"]})
    save("full-version-acrossv3.v1.json", d)
    save("full-version-acrossv3-audit-search.v1.json", s)
    return rows


if __name__ == "__main__":
    out = {"arbitrum-bridge": arb(), "acrossv3": acr()}
    json.dump(out, open(os.path.join(HERE, "apply-result.json"), "w"), indent=1)
    print(json.dumps(out, indent=1)[:6000])
