# Review 2026-12-21: Euler V2 status corrections

The owner-approved rules of 2026-12-09 (rule 1 diff-only reviews, rule 2 descent, rule 3 scope section only, rule 5
fix-review commits, rule 6 library diff audits) and the commit-roles rule of 2026-11-30 applied to `euler`. The Euler
evidence dates from 2026-11-21 and had not been reviewed under them. Base: main d8a2fa30. Website code: veersec main 70d13023 plus the commit-roles overrides of veersec branch
`kiro/euler-review-2026-12-21` (checkers only; the site does not read commit roles).

## Result (site code: `buildStatusMap` / `explorerSummaries`)

| | functions | same code | earlier version | code not confirmed | no report | not checked |
|---|---|---|---|---|---|---|
| euler before | 1234 | 243 | 635 | 80 | 276 | 0 |
| euler after | 1234 | 215 | 659 | 89 | 271 | 0 |

"Code not confirmed" counts the site groups not-compared (71), inferred (18) and commit-not-public (0).
218 functions change group (`function-diff.csv`). The other 171 protocols have a byte-identical `buildStatusMap`
(sha256 compared with main). `npm run manifest`, `check` and `verify` pass.

## Corrections

| Rule | Files (functions) | Before -> after |
|---|---|---|
| Rule 1: Enigma Dark MigrationHelper review (PR #423) and Enigma Dark EVC #209 / EVK Periphery #445 / Euler Earn #46 review say "The review was limited to the changes between the above commits" (page 3) | MigrationHelper.sol (6), GovernorAccessControlEmergencyFactoryV2.sol (3) | same code -> no report (audit-search entries) |
| | SwapVerifier.sol (4) | same code -> earlier version (Pashov 3d70bf28/06c0817d, yAudit 090cbba2, 101860e5, bf0185f5, BailSec eae25d38) |
| Rule 5: ChainSecurity EVK Version 2 (55d1a1fd, "first round of fixes") holds changes from other reviews' fixes that ChainSecurity names neither as its fixes nor in "Changes in Version 2" | Vault.sol (20), Dispatch.sol (9) | same code -> earlier version (compared with Version 1 ae7795f7 and the other reviews) |
| | BalanceForwarder.sol | ChainSecurity source now earlier version; the row stays same code through Certora d674d750 |
| Rule 5: Spearbit Euler Earn "Fix commit" 617f3aa | legacy EulerEarn.sol (77), legacy EulerEarnFactory.sol (6) | compared with the reviewed commit 642d8796: changes by PRs #123, #127, #130, #133 are not Spearbit fixes |
| Rule 3: credits that cited a finding's file reference | Spearbit EVC, EVK, Price Oracle, Euler Earn; Cantina EulerSwap (March, April, September 2025) | re-cited to the summary's repository and commit ("Repository euler-vault-kit Commit 2bcd7e", "conducted a review of euler-swap on commit hash ...") |
| | Cantina Euler v2 Competition: no scope section ("Cantina hosted a competition based on Euler-v2", page 6) | its finding-only credits on 14 files withdrawn (no status changes: every file has other reports) |
| Rule 3, missed credit | legacy EulerEarnFactory.sol (6) | no report -> earlier version: Spearbit's repository scope (euler-earn-legacy at 642d8796) holds the file (14 statements differ) |
| Reviewed commit of each OpenZeppelin 5.0 phase: the 5.0 release audit lists each file in one Scope phase at one commit (pages 6-9); a credit at another phase's commit is not a review of the file | AccessControl.sol (24), ERC1155Holder.sol (6), ERC20Wrapper.sol (2), Proxy.sol (1) | same code -> earlier version (phase commit, descends) |
| | ProxyAdmin.sol (2) | same code -> code not confirmed (Phase 2 8fff875: no descent, rule 2) |
| | Ownable2Step, ERC721Holder, TimelockController | same code at their own phase commit: unchanged |
| Rule 6: OpenZeppelin 5.1 Phase 1 ("limited to the changes introduced", page 5) and 5.3 ("Diff Audit") | AccessControlEnumerable.sol (4) | same code -> earlier version (5.0 Phase 3) |
| | ERC4626.sol (8 euler-earn-vault, 2 euler-securitize-vault) | same code / no report -> code not confirmed (5.0 Phase 1 99a4cfc: no descent) |
| Rule 2 and the 5.0 Phase 1 scope | ERC20.sol (14) | earlier version / no report -> code not confirmed (99a4cfc: no descent) |
| Commit roles: the comparison shown used a fix or ambiguous commit | 69 sources on 52 files | compared again at the reviewed commits (rule 2 descent on each) |
| | BaseFactory.sol (45, yAudit 090cbba2), ERC4626EVCCollateralCapped.sol (16, yAudit 101860e5) | inferred -> same code |
| | OFTAdapterUpgradeable.sol (1, Paladin 70b26235) | inferred -> earlier version |
| A report that states no reviewed commit gives "not compared" (skill poa-add-protocol, lessons) | EthereumVaultConnector.sol (45): Certora's EVC formal verification (work 22.11.2023 to 14.12.2023) names no commit | earlier version -> code not confirmed |

Twenty commits of thirteen held Euler reports are stated as reviewed in the text but were not read by any commit-roles
rule (for example yAudit's "the review was limited to the latest commit at the start of the review. This was commit
090cbba..."). They are `OVERRIDES` with page and quote in veersec `build_commit_roles.py` (branch
`kiro/euler-review-2026-12-21`), and `commit-roles.v1.json` carries the same entries. Report records whose
`reviewedCommit` was a fix commit now name the reviewed commit (24 records, `changes.json`).

## Status checkers (veersec, `docs/evidence/true-negatives-2026-12-03`)

`status-checks.json` has the totals and every FAIL group before and after.

| Checker | main | this branch |
|---|---|---|
| check_same_code | PASS 243, FAIL 0 | PASS 215, FAIL 0 |
| check_code_changed | PASS 458, FAIL 177 | PASS 514, FAIL 145 |
| check_not_confirmed | PASS 18, FAIL 62 | PASS 63, FAIL 26 |
| check_no_report | PASS 262, FAIL 14 | PASS 268, FAIL 3 |

Every FAIL left comes from a rule of 2026-12-09 that the checkers (2026-12-03) do not encode:
- check_code_changed `same-code` 145: rule 5 (legacy EulerEarn.sol 77, legacy EulerEarnFactory.sol 6, Vault.sol 20,
  Dispatch.sol 9) and the OpenZeppelin phase commit (AccessControl 24, ERC1155Holder 6, ERC20Wrapper 2, Proxy 1). The
  checker accepts any reviewed commit of the document for any file.
- check_not_confirmed `comparison-possible` 26: rule 2 (ERC20.sol 14, ERC4626.sol 10, ProxyAdmin.sol 2): the file
  differs at its phase commit and its version does not descend from it.
- check_no_report `named-by-basename` 3: GovernorAccessControlEmergencyFactoryV2.sol is named only by a diff-only review
  (rule 1).

## Open points for the owner

1. Rule 5 on ChainSecurity's Version 2: section 2.2.15 "Changes in Version 2" lists the feature changes ChainSecurity
   assessed. If the owner treats a ChainSecurity version-log row as a full re-review, Vault.sol (20) and Dispatch.sol (9)
   go back to same code.
2. Rule 1 for a diff that adds the whole file (open point 1 of docs/reviews/2026-12-diff-review-rule):
   MigrationHelper.sol (6) and GovernorAccessControlEmergencyFactoryV2.sol (3) are identical to the reviewed diff heads.
3. Euler's own deployed-code reports (euler-interfaces `verify/1.md`, `baselines.json`) compare the deployed code with
   the state after yAudit's Cantina-competition fixes review (July 2024). That review checks the fix pull requests only
   (rule 1), so it does not make EVC or EVK files "same code" here.
4. EthereumVaultConnector.sol: one report without a stated commit (Certora FV) now blocks "code changed". The other eight
   reports all reviewed earlier versions.
5. Other protocols' OpenZeppelin 5.0 library credits may use a phase commit that did not review the file (as Euler's
   did); that check was not run outside Euler.

## Reproduce

`tools/apply.py` (run on main: `EV=<repo> python3 tools/apply.py <part2 export of main>`) restores the touched
supplements from origin/main and applies every correction; `tools/eulib.py` holds the helpers (cached GitHub reads,
`fvlib.py` from veersec). `tools/part2-export-only.vitest.ts.txt` is the Part 2 export restricted to one protocol
(`PART2_ONLY=euler`), `tools/siteexport.sh` the site export (throwaway vitest, deleted after).
