# Diff-only reviews do not credit whole files (arbitrum-bridge, acrossv3), 2026-12-09

Fixes from the independent reviews:
- Arbitrum: `review/four-new` docs/reviews/2026-12-four-new.md (arbitrum-bridge section) and PR #19 comment 7563211763.
- Across: PR #36 comment 7553247905, point 3.

## Rule applied (owner-approved rule 1)

A review whose scope is only a diff or change range does not make the whole file "Audited, same code". Such a review
can give "same code" only when the deployed file equals the reviewed head and a full-scope review of an identical or
normalized-identical version also covers the whole file. Otherwise the file falls back to its best full-scope
evidence: "Audited earlier version, code changed" against the latest full-scope review that names it, or "No report
found yet".

Scope of this change: every function that was "Audited, same code" because of a diff-only review. On those files,
the diff-only credits that would otherwise set the status are withdrawn. Diff-only credits elsewhere already show
"earlier version" or "code not confirmed" and are left unchanged (see Open points).

## Mechanism used

The website's status code has no diff or changed-only scope flag that changes a status:
- `CHANGE_REVIEW_REPORTS` in `src/lib/site/evidence/callEvidence.ts` is a hard-coded set of two report ids (EigenLayer
  Certora v1.13.0, Lido Certora V3). It sets basis `finding-change-review` and only changes the note text.
- The documented diff rule (`part2lib.diff_changed`, docs/evidence/part2-2026-11-28) lives in the Python pipeline. It
  decides whether a binding is written and is not read by the site.

So this change uses the existing explorer rule R5 credit rulings (`supplements.ts` `CreditRuling`), with no new schema:
- `withdrawn` on the diff-only report's credit at the file's source path and contracts. The same mechanism is already
  used in full-version-lido.
- New full-scope bindings with a recorded `codeMatch`, plus `weak`/`earlier-version` rulings where the code differs.
- `full-version-*-audit-search.v1.json` entries for files that no full-scope review names.

## Results (site `explorerSummaries()` / `buildStatusMap`, veersec main 724497b8)

| Protocol | same code | earlier version | code not confirmed | no report | not checked |
|---|---|---|---|---|---|
| arbitrum-bridge before | 304 | 62 | 86 | 158 | 0 |
| arbitrum-bridge after | 94 | 230 | 86 | 200 | 0 |
| acrossv3 before | 180 | 473 | 48 | 670 | 0 |
| acrossv3 after | 34 | 555 | 48 | 734 | 0 |

The other 78 protocols have a byte-identical `buildStatusMap` JSON (sha256 compared with main da6140c).
The per-function diffs are in `arbitrum-bridge.function-diff.csv` and `acrossv3.function-diff.csv`, and the per-file
summary is in `summary.json`.

### arbitrum-bridge (Trail of Bits 2024-10, diff 6b42a38f..acb2fd27, page 7)

The comparisons are in `arbcmp.json`: each deployed file against bold@6b42a38f, nitro@ae5c3ba, nitro@cc7bd52a, the C4
repository at fa413646 and nitro-contracts@77ee9de.

| File | fns | diff touched code? | After |
|---|---|---|---|
| RollupUserLogic | 17 | no (imports only) | earlier version: ConsenSys 2022-06 (359 stmts), C4 BoLD (57 stmts) |
| OneStepProofEntry | 7 | no | earlier version: ConsenSys 2022-06 |
| OneStepProver0 / Memory / HostIo | 3 | no | earlier version: ConsenSys 2022-06 |
| Bridge.sol | 2 | no (imports only) | earlier version: ConsenSys 2022-06 |
| OneStepProverMath | 1 | no | same code, re-bound to ToB 2022-10 (nitro/contracts @cc7bd52a, normalized identical) |
| RollupProxy | 1 | no | same code, re-bound to Code4rena Arbitrum BoLD (normalized identical to the C4 repo @fa413646) |
| DoubleLogicUUPSUpgradeable | 3 | no | no report (audit-search entry) |
| Inbox | 13 | yes | earlier version: ConsenSys 2022-06 |
| SequencerInbox | 44 | yes | earlier version: ConsenSys 2022-06, C4 BoLD |
| RollupCore | 82 | yes | earlier version: ConsenSys 2022-06, C4 BoLD |
| AbsInbox / AbsOutbox / AbsRollupEventInbox | 39 | yes | no report: absent at ae5c3ba and cc7bd52a, and not on the C4 scope.txt |

The new report is Code4rena Arbitrum BoLD, docs.arbitrum.io/audit-reports/2024_06_17_code4rena_security_audit_arbos30_nitro_upgrade.pdf,
sha256 `e366c671e0adef57fea2235762ddc74c5969d9440b76886ec77177ca2e2beb49`. Page 4 says the code under review is in the C4
Arbitrum BoLD repository. code-423n4/2024-05-arbitrum-foundation `scope.txt` at fa413646 lists src/rollup/RollupProxy.sol,
RollupUserLogic.sol, RollupCore.sol and src/bridge/SequencerInbox.sol. fa413646 is the last README change before the
contest opened, and src/ is unchanged from there to the head f6d314dc.
The candidate record is `data/supplements/candidates/arbitrum-bridge-code4rena-2024-05.json`.

### acrossv3

| File | fns | Diff-only review (withdrawn) | After |
|---|---|---|---|
| spoke-pools/SpokePool.sol (ethereum-spokepool-2b8e84) | 54 | V5 PR #1481 (639d0c9..1fb0f54); V3 Incremental and V3+Oval Incremental | earlier version: UMA Across V2 2023 @c01d48cd (647 stmts) |
| periphery/SpokePoolPeriphery.sol (periphery-broadcast) | 23 | V5 PR #1420 (eabc737..1420bc5) | no report |
| periphery/ERC6492SignatureHandler.sol (periphery-broadcast) | 1 | V5 PR #1420 (file new in the diff) | no report |
| chain-adapters/Arbitrum_Adapter.sol | 24 | OFT differential (c88ac8ad..c5d75410) | earlier version: UMA Across V2 2022/2023 and V3 Incremental (unchanged) |
| chain-adapters/Universal_Adapter.sol | 27 | OFT differential | no report |
| libraries/OFTTransportAdapterWithStore.sol | 13 | OFT differential (file new in the diff) | no report |
| node_modules/@openzeppelin/contracts/proxy/Proxy.sol | 1 | OZ v5.6 diff audit (c64a1ed..68e4095) | earlier version: OZ 5.0 Scope Phase 2 @8fff875 |
| node_modules/@openzeppelin/contracts/proxy/utils/UUPSUpgradeable.sol | 3 | OZ v5.6 diff audit | earlier version: OZ 5.0 Scope Phase 2 @8fff875 |

The other same-code credits in full-version-acrossv3 come from full-scope reviews and are kept: Ackee Safe 1.4.0
("with all imports"), Certora Safe 1.5.0 ("a manual audit of all the Solidity contracts"), UMA Across V2 2022, and UMA
Across V2 2023. The 2023 report is titled "Diff Audit" in the held record, but its stated scope is "We audited the
across-protocol/contracts-v2 repository at the c01d48cd commit. In scope were the following contracts", which is not a
diff range.

For the no-report claims, the audit search covered the Across audits page (9 reports) and every Across and UMA report
on openzeppelin.com (sitemap read 2026-12-09). Five reports were read for the first time: Across V2 Incremental,
Linea CCTP Diff, SVM Solidity, UMA and Across Incremental, and Tron SpokePoolPeriphery Diff. Every one that names
these files is a diff or pull-request review.

## Open points for the owner

1. Files that are new in the reviewed diff, so the diff holds the whole file: ERC6492SignatureHandler.sol (1 fn) and
   OFTTransportAdapterWithStore.sol (13 fns). Rule 1 as written still asks for a full-scope review, so both are now
   "No report found yet". If a diff that adds the whole file should count as a whole-file review, these 14 rows go
   back to "Audited, same code".
2. The C4 BoLD README puts out of scope any issue whose root cause exists in nitro-contracts@77ee9de, and says the
   One Step Proof contracts are out of scope. RollupProxy.sol differs from 77ee9de by 2 normalized statements.
   RollupProxy was re-bound to C4 as instructed.
3. The OneStepProverMath credit rests on the ToB 2022-10 repository target (nitro/contracts). The report's coverage
   list does not name the file. The ValidatorWallet credits follow the same precedent.
4. Diff-only credits that do not give "same code" were not changed: for example ERC-3009 on the legacy periphery
   contracts, the incremental audits on other spoke pools, and ToB 2024-05/2024-08/2024-12 on Arbitrum. Applying the
   fallback to them is a separate decision.

## Reproduce

`tools/apply.py` (run on main: `EV=<repo> python3 tools/apply.py`) uses `tools/arbcmp.py` (fetch/compare helpers) and
`fvlib.py` from veersec docs/evidence/full-versions-2026-11-21. `tools/status-export.vitest.ts.txt` is the throwaway
vitest used for the site check (`npx vitest run <file> --maxWorkers=1 --testTimeout=1700000`).
