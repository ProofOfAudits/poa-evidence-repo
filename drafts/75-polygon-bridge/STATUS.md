# 75 Polygon PoS Bridge

Snapshot: Ethereum mainnet block 26,392,435.

The inventory records 288 callable definitions across 21 code addresses. The report receipts cover 91 definitions whose deployed defining file or flattened contract body matches a reviewed revision.

Complete scope bindings for predicate implementations, inherited libraries, and the state sender and checkpoint routes. The older Solidity ABI and flattened source attribution are recorded.

The isolated catalog verifier passed on 288 entries after the StateSender and live checkpoint manager routes were added. All 77 snapshot reads agreed between two providers.

[Callable audit scope](callable-audit-scope.csv) lists 288 mapped definitions. 91 match reviewed defining code, 84 differ from a cited revision selected for comparison, 0 have a cited scope with unavailable reviewed code, and 113 have scope verification open. A comparison with one reviewed revision records a finding for that revision. The protocol release status checks are pending.

The comparison receipts include Halborn’s listed files at `d062711` and ChainSecurity’s second PoS Portal version at `ece4e54`. CertiK names the StateSender module on PDF page 8 and the reviewed commit `c810a2400e54f61014943544719246f0c8b66401` on page 7. That tree contains only the interface and a dummy StateSender in the scoped module. The deployed StateSender defining file still needs a report binding.

Release requirements pending: full audit-status coverage, zero unchecked, all four status checks, and second review.

## Four-status classification

[Status candidates by callable](status-candidates.csv) records the current candidate labels and the evidence for each row. [Report scan findings](status-review-findings.json) records the held document hashes and the pages that name defining files. Candidates still need the published catalog checks and independent review. A blank candidate means the evidence does not yet support a label.

| Candidate status | Callables |
|---|---:|
| Audited, same code | 91 |
| Audited earlier version, code changed | 0 |
| Audit found, code not confirmed | 0 |
| No report found yet | 109 |
| Pending | 88 |

## Live contract coverage

All 12 historical PredicateRegistered keys remain mapped at both blocks. Four registered targets are outside the draft inventory, including an Aavegotchi diamond with five additional live facets. The checkpoint manager also points to an existing Ethereum Timelock outside the inventory. [On-chain route and event receipts](live-contract-coverage.json).

## Defining-source status checks

The [held-report naming check](no-report-naming-check.json) passed for 43 no-report candidates in the original draft inventory.

The [new callable evidence](new-live-callable-status-evidence.json) records 44 definitions with matching pinned runtime and compiler-derived source attribution.

| Status candidate for the new callables | Count |
|---|---:|
| Audited, same code | 0 |
| Audited earlier version, code changed | 0 |
| Audit found, code not confirmed | 0 |
| No report found yet | 44 |
| Pending | 0 |

The two Aavegotchi addresses that lack a registry source match now have [exact source rebuilds](verified-aavegotchi-source-rebuilds.json). The official deployment-era source reproduces both complete runtimes, including metadata, and both creation bytecode prefixes. Two providers agree on the pinned runtime and all six BridgeFacet selectors routed by the Diamond. The seven additional callable definitions still need audit status checks.

The isolated [true-positive scope gate](same-code-scope-gate.json) passed for 91 callable rows.

The full explorer export and per-protocol release gates remain open.

The [OpenZeppelin version-line check](openzeppelin-v3-version-line-check.json) passed for 66 original callables. The defining AccessControl and ERC165 sources match immutable OpenZeppelin 3.x releases byte-for-byte. The held library reports that name them cover other major versions.
