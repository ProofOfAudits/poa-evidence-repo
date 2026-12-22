# Review 2026-12-21: Euler V2 status corrections

Euler (`euler`, 1,234 functions) is corrected under the consolidated rule set of 2026-12-21 (veersec
`docs/evidence/rules-2026-12-21/README.md`, rules P, R, S, C, K). The owner asked for Euler first; the other protocols
are rerun only after the owner approves it (rule P4). The rule set restates the 2026-12-09 rules 1 to 6, the 2026-11-30
commit-roles rule and the owner rules quoted in the protocol results files. Base: main d8a2fa30. Website and checker
code: veersec branch `kiro/evidence-rules-2026-12-21`.

## Result (site code: `buildStatusMap` / `explorerSummaries`)

| | functions | same code | earlier version | code not confirmed | no report | not checked |
|---|---|---|---|---|---|---|
| euler before | 1234 | 243 | 635 | 80 | 276 | 0 |
| euler after | 1234 | 224 | 661 | 87 | 262 | 0 |

"Code not confirmed" counts the site groups not-compared (69) and inferred (18). 209 functions change status
(`function-diff.csv`). The other 171 protocols have a byte-identical `buildStatusMap` (sha256 compared with main).
`npm run manifest`, `check` and `verify` pass.

## Status checkers: FAIL 0

The four checkers of veersec `docs/evidence` run on the Part 2 export of this branch (`status-checks.json` has the
totals and every row that did not pass, before and after):

| Checker | main | this branch |
|---|---|---|
| check_same_code | PASS 243, FAIL 0 | PASS 224, FAIL 0 |
| check_code_changed | PASS 458, FAIL 177 | PASS 661, FAIL 0 |
| check_not_confirmed | PASS 18, FAIL 62 | PASS 87, FAIL 0 |
| check_no_report | PASS 262, FAIL 14 | PASS 262, FAIL 0 |

The checkers now encode the rules they did not cover before (rule P3): `rules1221.py` with `commit-scope.v1.json`
(C3 one phase, one commit; C4 fix-check commits per file), descent (K2) and the blocking report (K3).

## Changes, by rule

| Rule | Files (functions) | Before -> after |
|---|---|---|
| C1 commit roles: the comparison shown used a fix or ambiguous commit | 69 sources on 52 files | compared again at the reviewed commits |
| | BaseFactory.sol (45), ERC4626EVCCollateralCapped.sol (16) | code not confirmed -> same code (yAudit 090cbba2, 101860e5) |
| | OFTAdapterUpgradeable.sol (1) | code not confirmed -> earlier version (Paladin 70b26235) |
| C3: OpenZeppelin 5.0 lists each file in one Scope phase (pages 6-9) | AccessControl (24), ERC1155Holder (6), ERC20Wrapper (2), Proxy (1), ProxyAdmin (2) | same code -> earlier version (the phase commit; each descends) |
| | ERC20.sol (14), ERC4626.sol (10) | earlier version, same code or no report -> code not confirmed (Phase 1 99a4cfc: no descent, K2) |
| S5 / rule 6: OpenZeppelin 5.1 Phase 1 and 5.3 are diff audits | AccessControlEnumerable.sol (4) | same code -> earlier version (5.0 Phase 3) |
| C4: ChainSecurity EVK Version 2 is "first round of fixes"; Vault.sol and Dispatch.sol changed in it by other reviews' fixes (Cantina candidate #204, OpenZeppelin #201, Certora I-02 #226) that ChainSecurity does not name | Vault.sol (20), Dispatch.sol (9) | same code -> earlier version |
| C4: Spearbit's Euler Earn "Fix commit" 617f3aa also holds #127 (smearing period) and #130 (skim()) | legacy EulerEarn.sol (77) | unchanged (earlier version), now compared with the reviewed 642d8796 |
| S2: Spearbit's summary names repository euler-earn at 642d87, which holds the legacy factory | legacy EulerEarnFactory.sol (6) | no report -> earlier version |
| S1: ChainSecurity's EulerSwap scope lists five files and says "Any files not explicilty mentioned in the Scope are not part of this review" | EulerSwapFactory.sol V1 and V2 | ChainSecurity credit withdrawn; status unchanged (Fuzzland, Cyfrin, Cantina) |
| S1 / rule 3: credits that cited a finding's file reference | Spearbit EVC, EVK, Price Oracle, Euler Earn; Cantina EulerSwap (March, April, September 2025) | re-cited to the summary's repository and commit |
| | Cantina Euler v2 Competition: no scope section ("Cantina hosted a competition based on Euler-v2", page 6) | finding-only credits on 14 files withdrawn; no status change |
| S4: Enigma Dark's diff reviews created MigrationHelper.sol (absent at ad5325fe) and GovernorAccessControlEmergencyFactoryV2.sol (absent at 475b0514) | 6, 3 | same code, unchanged (full review of the created file) |
| | SwapVerifier.sol existed at the diff's base | Enigma Dark credit withdrawn; same code -> earlier version (4) |
| K3: Certora's EVC formal verification names the file and states no reviewed commit | EthereumVaultConnector.sol (45) | earlier version -> code not confirmed |
| R2: three reports say DRAFT | Spearbit Price Oracle, Cantina EulerSwap March and April 2025 | `draft: true` on the records |

Report records whose `reviewedCommit` was a fix commit now name the reviewed commit (24 records, `changes.json`).
Twenty commits of thirteen held reports that the text states as reviewed but no commit-roles rule read are overrides
with page and quote in veersec `build_commit_roles.py` and in `commit-roles.v1.json` (C2, checked by
`test_commit_roles.py OverridesInRolesFile`).

## EthereumVaultConnector.sol and the fix review (C5)

yAudit's Code Competition Fixes review checks every EVC fix pull request. Rule C5 lets such a review extend a full
review when the fix review starts from the full review's code. For EVC it does not: between ChainSecurity's Version 3
(f791f94e, the Cantina competition version) and the fix review's base (1601566c), commit 6b28b1ad ("make an internal
function virtual for testing", 2024-06-14) added `virtual` to `checkVaultStatusInternal`. No held report reviewed that
change. For EVK, the fix review's base equals ChainSecurity's Version 2 file by file, but Version 2 does not count for
those files under C4. So C5 changes no Euler status (the numbers are in the rule set's "Why these changes").

## Open points for the owner

1. C4 on ChainSecurity version rows noted "fixes". If such a row counts as a full re-review, Vault.sol (20) and
   Dispatch.sol (9) are same code, and with C5 Token, IRMLinearKink, Initialize, SequenceRegistry, GenericFactory,
   Borrowing and Governance would follow (103 functions in total).
2. K3: Certora's EVC report (no stated commit) keeps 45 functions at "code not confirmed" although eight other reports
   reviewed earlier versions. This follows the owner rule; a date test was considered and not proposed.
3. S2: a summary "Repository X Commit Y" counts as a repository scope. Confirm that this is a scope section under rule 3.
4. The other protocols: the C3 check found 38 OpenZeppelin 5.0 credits at another phase's commit and 14 on diff-only
   files in other protocols. They are not changed here (P4 needs the owner's approval of the rerun).

## Reproduce

`tools/apply.py` (`EV=<repo> WEB=<veersec> python3 tools/apply.py <part2 export of main>`) restores the touched
supplements from origin/main, applies every correction and writes veersec `docs/evidence/rules-2026-12-21/
commit-scope.v1.json`. `tools/eulib.py` holds the helpers; the descent check is veersec `rules1221.descent` (all branches
of the clone). `tools/part2-export-only.vitest.ts.txt` is the Part 2 export of one protocol (`PART2_ONLY=euler`) and
`tools/siteexport.sh` the site export. `tools/c4.py` and `tools/c5.py` print the per-file evidence for C4 and C5.
