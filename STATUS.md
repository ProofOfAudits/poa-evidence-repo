# #62 Across V3 (Ethereum mainnet)

Pinned block **26,392,435**, hash `0xb91f33be3eab6abc885f2ef8adfb404f72a328fb053c4a68180b635415222a54`.

The [draft scope index](data/drafts/62/scope/README.md) now contains **42,137** classified rows, including 40,632 rows across 5,079 factory instances and 49 rows from the periphery supplement. 5,675 rows link to quoted report scope. The earlier [checkpoint](data/drafts/62/checkpoint.json) records the first 1,437 individually classified rows and their evidence-file digests.

## Official deployment coverage

The [Across contracts README](https://github.com/across-protocol/contracts/blob/d0725ea001ca119a529065c22134298ec353941c/README.md#deployed-contract-versions) identifies the [broadcast deployment list](https://github.com/across-protocol/contracts/blob/d0725ea001ca119a529065c22134298ec353941c/broadcast/deployed-addresses.json). The [coverage receipt](data/drafts/62/deployments/official-mainnet.json) reconciles all 61 Ethereum broadcast entries, 42 [legacy entries](https://github.com/across-protocol/contracts/blob/d0725ea001ca119a529065c22134298ec353941c/deployments/legacy-addresses.json), and 39 [Hardhat artifacts](https://github.com/across-protocol/contracts/tree/d0725ea001ca119a529065c22134298ec353941c/deployments/mainnet) at commit `d0725ea001ca119a529065c22134298ec353941c`. These lists contain 77 distinct Ethereum addresses, 75 of which already had callable rows when the registries were reconciled.

MEV Blocker and Blast agreed on live pinned runtime for two official SpokePoolPeriphery addresses missing from that draft inventory, broadcast `0x97ccdbea4632140639ad5ea9b944aa034eb15fd4` and legacy `0x767e4c20f521a829de4ffc40c25176676878147f`. Both now have [callable evidence](data/drafts/62/deployments/periphery-callable-evidence.json) from checksum-pinned compiler replay of Sourcify exact matches. The broadcast deployment has 26 callables with defining-file statuses. The legacy deployment has 23 callables with defining-file statuses. The separate screened periphery `0x4e9ef0a5fe749079dd11e68aad5d75fccfaaf9af` had no pinned runtime and is excluded for that reason. The live Hardhat deployment at `0x89415a82d909a7238d69094c3dd1dcc1acbda85c` is already in the draft.

The receipt also records supplemental routed addresses, including fixed proxy targets and Safe components, 31 cross-checked HubPool adapter routes, 16 cross-checked LP-token routes and the factory instance inventory.

## Direct source and report-phase review

The [source verification receipt](data/drafts/62/review/source-verification.json) ties the factory, beacon proxy, beacon logic, fixed dispatcher and SpokePool implementation to accepted Sourcify sources and pinned runtime hashes. Full Blockscout verification and local compiler replay also resolved direct source for three LP tokens, matching 23 callable definitions per address to their prior identical-runtime witness.

The factory bundle contains the BeaconProxy class. Its reproduced runtime matches the 5,079 pinned instances, and dual-provider implementation-slot coverage is now 5,079 of 5,079. The standalone source gate remains open. The three sampled proxies have Sourcify misses and Blockscout runtime observations without full verification. The fixed dispatcher source covers the defining source of 35,553 draft rows. The 5,079 fallback rows use the factory-embedded proxy source. All 40,632 historical direct-registry flags remain in the scope index.

The [report-phase receipt](data/drafts/62/review/report-phase-review.json) records the hashed OpenZeppelin reports, scope quotes and public PR lookups. The 2024 V3 report names private PRs #1 and #29, both with public API 404s. The V3 and Oval report names public PRs #514 and #515, whose current PR heads are recorded as leads. The reports do not tie these four phases to immutable reviewed snapshots. 155 of the 156 phase-linked rows conflict with the current document-wide predicate because it picks up the separately reviewed V3 diff. The 2022 V2 report explicitly names the reviewed snapshots for PRs #73 and #119. Their scoped role records are retained for canonical review.

The draft remains open for runtime-selected dependency coverage, standalone proxy verification, phase-aware canonical checks and independent review.

## Validation

| Classified status | Draft rows |
| --- | ---: |
| Audited, same code | 5,141 |
| Audited earlier version, code changed | 376 |
| Audit found, code not confirmed | 156 |
| No report found yet | 36,438 |
| **Total** | **42,111** |

- `npm run manifest` and `npm run check` passed for release `952f73df992824f89ff8ec8f57bccc32a45fded6a19d6a94be54e11f54a7da0d` with 3,647 files.
- `npm run verify` passed for the 55 canonical protocol builds, covering 49,891 callables, 117,520 source nodes and 871 scope references.
- The website's native Part 2 export at veersec `17a30ca9472641eb07ea43019aa4cf32b6c994da` passed with 55 protocols and 49,891 rows. Export SHA-256 is `7e2344d19c210b221424d38f19a14361202c31546d1344eaf0304d6a9ab559c3`. Across V3 is present as draft evidence only, so the four production status checkers have no canonical Across rows to validate.
- The native `check_not_confirmed.compare_check` predicate was replayed with the held report quotes and verified deployed source for three defining-source groups. Seven phase-specific comparisons returned `not-comparable`. The document-wide comparison returned `comparison-possible` for the two SpokePool source groups covering 155 rows.
- The draft validation checked uniqueness and status totals, preserved all 42,088 earlier scope rows and all 3,643 earlier manifest entries byte-for-byte, and confirmed that this branch adds no changes to published catalog data. The comparison used the prior draft head `bb80f806c7e49e160acd0825352a228a5ba95c64` and branch ancestry against `origin/main` at `f5ce73b3de2d06237dd41c99949612ee11345564`.

Both periphery deployments now have an **Audited earlier version, code changed** status for `eip712Domain()`. The [periphery receipt](data/drafts/62/deployments/periphery-callable-evidence.json) records OpenZeppelin 4.9 report page 6, the normalized difference in `EIP712.sol`, the same-code comparison in its `ShortStrings.sol` dependency, and the deployed files’ exact match to the later v4.9.0 release.

All remaining 24 periphery entries passed the defining-file report search against the held report corpus. The [periphery receipt](data/drafts/62/deployments/periphery-callable-evidence.json) records their **No report found yet** status and preserves every downstream dependency gap. The 49 periphery entries now have defining-file statuses.
