# 71 LayerZero V2

Snapshot: Ethereum mainnet block 26,392,435.

The inventory records 202 callable definitions across 14 code addresses. The report receipts cover 92 definitions whose deployed defining file or flattened contract body matches a reviewed revision.

The executor implementation at the snapshot has no published matching Ethereum source. Verified executors on five other chains differ from this runtime. Audit scope and release validation remain open.

The official April 2026 Executor package was recompiled with Solidity 0.8.22. The pinned Ethereum runtime differed in every tested configuration. A Zellic report names the defining files for 23 lzRead entries, with the stated reviewed revision unavailable in the public repositories checked.

Two proxy admins and the treasury were verified and added. All four libraries returned by the endpoint registry were already present. The Executor still needs matching source.

[Callable audit scope](callable-audit-scope.csv) lists 202 mapped definitions. 92 match reviewed defining code, 23 match the public lzRead diff-review target, and 87 have scope verification open. The 23 diff-target matches retain the separate unavailable Zellic reviewed revision in the comparison receipts. A comparison with one reviewed revision records a finding for that revision. The protocol release status checks are pending.

Paladin’s Endpoint V2 report lists MessagingComposer in its audited-file table. All four defining callables match the public audited commit. Its lzRead diff report also names ReadLib1002 and ReadLibBase, and both defining files match the public diff target. The receipts record which report reviewed the diff and which reviewed source is unavailable.

Release requirements pending: full audit-status coverage, zero unchecked, all four status checks, and second review.

## Four-status classification

[Status candidates by callable](status-candidates.csv) records the current candidate labels and the evidence for each row. [Report scan findings](status-review-findings.json) records the held document hashes and the pages that name defining files. Candidates still need the published catalog checks and independent review. A blank candidate means the evidence does not yet support a label.

| Candidate status | Callables |
|---|---:|
| Audited, same code | 108 |
| Audited earlier version, code changed | 0 |
| Audit found, code not confirmed | 23 |
| No report found yet | 71 |
| Pending | 0 |

The 23 lzRead candidates have a named scope in Zellic’s report. Both stated private review versions return HTTP 404 in the monorepo and 422 in the public mirror. Paladin’s later public diff target matches the defining files. Its private diff base still needs verification for same-code credit.

## Live contract coverage

The Executor points to an additional PriceFeed proxy. The sampled Arbitrum, Polygon, and Base send and receive default ULN configurations each point to four DVN contracts outside the draft. Each has matching bytecode reads at both blocks. The same four registered message libraries remain in the draft. [On-chain route and event receipts](live-contract-coverage.json).

## Defining-source status checks

The [held-report naming check](no-report-naming-check.json) passed for 53 no-report candidates in the original draft inventory. A separate version-line check covers 18 additional rows.

The [new callable evidence](new-live-callable-status-evidence.json) records 193 definitions with matching pinned runtime and compiler-derived source attribution.

| Status candidate for the new callables | Count |
|---|---:|
| Audited, same code | 116 |
| Audited earlier version, code changed | 23 |
| Audit found, code not confirmed | 25 |
| No report found yet | 29 |
| Pending | 0 |

The isolated [unavailable-reviewed-code check](unavailable-reviewed-code-check.json) passed for the 25 DVN rows whose code remains unconfirmed.

The full explorer export and per-protocol release gates remain open.


[OtterSec and Paladin scope comparisons](layerzero-audit-review-comparisons.json) record all 224 same-code rows that passed the isolated repository gate. OtterSec identifies its reviewed revision in the Scope section. The [PriceFeed earlier-version check](pricefeed-earlier-version-check.json) passed for its 23 defining callables. Exact OpenZeppelin 4.9 source matches support [18 Ownable](ownable-version-line-check.json) and [20 DVN library](dvn-library-version-line-check.json) no-report rows under the version-line rule.

All 395 mapped callables now have one status and a passing isolated check. The [lzRead unavailable-source check](lzread-unavailable-reviewed-code-check.json) passed for the 23 lzRead callables with inaccessible reviewed revisions. The catalog completeness gate remains open because the pinned Executor implementation still lacks a matching verified source bundle.
