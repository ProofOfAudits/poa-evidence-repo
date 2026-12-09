# 74 Base Bridge

Snapshot: Ethereum mainnet block 26,392,435.

The inventory records 1,304 callable definitions across 50 code addresses. The report receipts cover 12 definitions whose deployed defining file or flattened contract body matches a reviewed revision.

The seven formerly partial source bundles recompile against both pinned Ethereum runtime reads. OP Stack and Base-specific scope bindings remain open.

The reconciliation adds SuperchainConfig and its implementation. The current anchor game matches the factory clone template and delegates to the recorded AggregateVerifier. Factory logs supply all 26,219 distinct game addresses at the pinned block. MEV Blocker independently matched 26,151 events and dRPC transaction receipts matched the other 68. All 45 representative games matched their factory index and runtime delegate target. All 15 implementation templates have mapped defining sources, including one that matches executable bytecode after masking embedded metadata and immutables. Per-instance runtime verification beyond the representatives and audit-status verification are still pending.

The factory game audit receipts match 156 callable definitions across three implementations to their reviewed defining files. The other file comparisons record differences or unavailable reviewed code.

[Callable audit scope](callable-audit-scope.csv) lists 1,304 mapped definitions. 168 match reviewed defining code, 917 differ from a cited revision selected for comparison, 0 have a cited scope with unavailable reviewed code, and 219 have scope verification open. A comparison with one reviewed revision records a finding for that revision. The protocol release status checks are pending.

The OpenZeppelin Bedrock and Periphery audit explicitly lists the upstream proxy, proxy admin, bridge and messenger defining files at `93d3bd4`. The newly cited 109 callable rows differ at that revision. Release status depends on comparing every applicable review.

Release requirements pending: full audit-status coverage, zero unchecked, all four status checks, and second review.

## Four-status classification

[Status candidates by callable](status-candidates.csv) records the current candidate labels and the evidence for each row. [Report scan findings](status-review-findings.json) records the held document hashes and the pages that name defining files. Candidates still need the published catalog checks and independent review. A blank candidate means the evidence does not yet support a label.

| Candidate status | Callables |
|---|---:|
| Audited, same code | 168 |
| Audited earlier version, code changed | 118 |
| Audit found, code not confirmed | 329 |
| No report found yet | 145 |
| Pending | 544 |

The [AggregateVerifier review check](aggregateverifier-unavailable-review-check.json) passed for 329 callables. Cantina explicitly scoped the file at `530f49a5`, and the full revision could not be retrieved from the public repository. Three other scoped revisions differ from the deployed defining code. Another 62 callables have a matching comparison at `26902ae0` in `base/contracts`; the report links that revision to `base/base`, so those callables remain pending while the scope is resolved.

## Live contract coverage

The ZkVerifier routes to the SP1VerifierGateway and the game factory routes to its Gnosis Safe owner. Both have Ethereum runtime code and are outside the draft inventory. The factory count rises from 26,219 to 28,093. The 1,874 additional DisputeGameCreated events after the pin are all type 621 and have distinct addresses. [On-chain route and event receipts](live-contract-coverage.json).

## Defining-source status checks

The [held-report naming check](no-report-naming-check.json) passed for 145 no-report candidates in the original draft inventory.

The [new callable evidence](new-live-callable-status-evidence.json) records 41 definitions with matching pinned runtime and compiler-derived source attribution.

| Status candidate for the new callables | Count |
|---|---:|
| Audited, same code | 37 |
| Audited earlier version, code changed | 0 |
| Audit found, code not confirmed | 0 |
| No report found yet | 0 |
| Pending | 4 |

The isolated [true-positive scope gate](same-code-scope-gate.json) passed for 37 callable rows.

The full explorer export and per-protocol release gates remain open.

The [isolated Bedrock earlier-version check](base-bedrock-earlier-version-check.json) passed for 109 callable rows. It compared the defining files against the OpenZeppelin Bedrock review revision and checked held reports for other scope leads.
