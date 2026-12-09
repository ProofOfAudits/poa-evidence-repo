# #62 Across V3 (Ethereum mainnet)

Pinned block **26,392,435**, hash `0xb91f33be3eab6abc885f2ef8adfb404f72a328fb053c4a68180b635415222a54`.

The [draft scope index](scope/README.md) now contains **42,137** classified rows, including 40,632 rows across 5,079 factory instances and 49 rows from the periphery supplement. 5,675 rows link to quoted report scope in that historical draft snapshot. The earlier [checkpoint](checkpoint.json) records the first 1,437 individually classified rows and their evidence-file digests.

## Follow-up audit scope

The [publisher scope receipt](review/publisher-scope-follow-up.json) records 15 OpenZeppelin articles fetched from the [publisher sitemap](https://www.openzeppelin.com/sitemap.xml). Twenty file bindings use five reports with named code and immutable reviewed revisions. A [website export comparison](review/publisher-scope-follow-up.json) covers the same 1,371 callable IDs and the same 104 contract entries.

| Website audit status | Prior build | Follow-up |
| --- | ---: | ---: |
| Audited, same code | 38 | 180 |
| Audited earlier version, code changed | 357 | 473 |
| Audit found, code not confirmed | 102 | 48 |
| No report found yet | 874 | 670 |
| Unchecked | 0 | 0 |

The auditor’s V5 bridging report includes two phases reviewing the Across V3 contracts repository. The Ethereum SpokePool and periphery defining files have identical normalized statements at the respective reviewed heads. The OFT differential report explicitly names the adapter and transport files and identifies the base and reviewed snapshots. The ERC-3009 report adds comparisons for the older periphery sources. The ZkStack and Arbitrum reports add reviewed versions of the named adapter files. These file-level comparisons preserve the report’s diff scope where the review was differential.

The OFT report cites OP_Adapter.sol for a documentation typo outside its defining-file scope list. Its base and reviewed commit have identical normalized statements for that file. The 30 OP Adapter callables retain their previous status. The receipt records the quote and the base-to-reviewed comparison.

The website’s `explorerSummaries()` confirms 0 unchecked. The repository verification passed. The scope replay passed all four groups with the documented reviewed-commit, phase, and documentation-only decisions. The unadjusted no-report checker still flags the 30 OP Adapter rows. This draft preserves that result for independent review.

The remaining 48 unconfirmed callables belong to the older SpokePool defining file and the SpokePoolVerifier. Priority remains establishing all relevant reviewed revisions for those deployments, including the private phases recorded below.

## Full official Ethereum deployment catalog

The [catalog build](../../catalog/acrossv3-29b5a46b9815e3b3.json) contains **104 contract entries and 1,371 callable definitions** at block 26,392,435. It includes every one of the **77 distinct official Ethereum addresses**, the Ethereum SpokePool proxy and its pinned implementation, Safe components, LP token and adapter routes, and the three periphery SwapProxy children. The [address-by-address receipt](review/final-catalog-coverage.json) identifies the matching catalog entry for every official address. The official list is Across contracts commit `d0725ea001ca119a529065c22134298ec353941c`, using its [broadcast list](https://github.com/across-protocol/contracts/blob/d0725ea001ca119a529065c22134298ec353941c/broadcast/deployed-addresses.json), [legacy list](https://github.com/across-protocol/contracts/blob/d0725ea001ca119a529065c22134298ec353941c/deployments/legacy-addresses.json), and [Hardhat mainnet artifacts](https://github.com/across-protocol/contracts/tree/d0725ea001ca119a529065c22134298ec353941c/deployments/mainnet).

The 5,079 counterfactual BeaconProxy deployments are represented by one proxy class and the shared CounterfactualDeposit implementation. The compiler reproduced the proxy from the Sourcify-verified factory bundle. The sample and every class member have identical pinned runtime, the same beacon pointer, and a zero EIP-1967 implementation slot. Blast and MEV Blocker agreed on all 15,556 pinned reads. The class uses the independently reconciled factory-event list. The [factory replay](review/verified-factory-child-replays.json) also proves the Hardhat SwapProxy child byte-for-byte from its verified parent. The screened address `0x4e9ef0a5fe749079dd11e68aad5d75fccfaaf9af` is outside the official registry set and both providers report empty runtime there.

| Website audit status | Callables |
| --- | ---: |
| Audited, same code | 38 |
| Audited earlier version, code changed | 357 |
| Audit found, code not confirmed | 102 |
| No report found yet | 874 |
| Unchecked | 0 |

The [audit scope supplement](../../supplements/full-version-acrossv3.v1.json) records defining-file bindings. The [audit-search supplement](../../supplements/full-version-acrossv3-audit-search.v1.json) records the corpus for the no-report rows. The full branch passed `npm run manifest`, `npm run check`, and `npm run verify`. The website’s `explorerSummaries()` and scoped export agree on the totals. The full export comparison found all 89,322 existing callable rows identical. The [validation receipt](review/final-validation.json) records the four scope-check results.

The four MultiCaller rows use the 2022 auditor-linked UMA dependency as their cited comparison. The audited Across lockfile fixes the dependency to that exact file. One deployed copy equals it, and three periphery copies differ. The [file-specific review decision](review/config-store-multicaller.json) explains why those rows retain the source-supported status and why the default commit-role table rejects the linked revision.

Three current OpenZeppelin HTML reports and the re-fetched 2022 report have new artifact hashes. The [reviewed-role receipt](review/final-reviewed-role-proofs.json) connects each fresh hash to the report-stated reviewed commit or the finding-linked file. The local checker replay loads those records and uses the existing per-file library-phase rule. Published checker data remains on the website revision noted in the validation receipt.

The Ethereum Adapter’s two rows have identical normalized Solidity statements at the 2022 auditor-cited PR #73 revision. GitHub’s changed-file list and comparison to the PR base confirm that the additional review covers the adapter. The [review phase receipt](review/ethereum-adapter-review-phases.json) also records that neither PR #73 nor #119 changes the LP token factory source. Its earlier-version comparison stays tied to the original scope.

The SpokePool audit-found rows cite the report's individually named PR phases. These phase links lack immutable reviewed revisions. The earlier main diff in the same report belongs to a separate audit phase. The defining-file receipts preserve that boundary.

## Historical checkpoint — Configuration Store and SpokePool Periphery

The historical checkpoint covered six Ethereum contracts and 77 callable definitions. It includes the Configuration Store, all three SpokePoolPeriphery addresses listed by the broadcast, legacy, and Hardhat registries, and two SwapProxy children discovered through the pinned `swapProxy()` getter.

| Catalog status | Callables |
| --- | ---: |
| Audited, same code | 1 |
| Audited earlier version, code changed | 6 |
| Audit found, code not confirmed | 0 |
| No report found yet | 70 |
| Unchecked | 0 |

All three peripheries define `eip712Domain()` in copies of the same OpenZeppelin 4.9 file. The [scope supplement](../../supplements/full-version-acrossv3.v1.json) binds the file to page 6 of the Contracts 4.9 Release Audit. Each copy differs from the reviewed revision. The three periphery `multicall(bytes[])` definitions share the same newer UMA file, which differs from the dependency named in the 2022 review. The [file comparisons](review/periphery-source-comparisons.json) record the deployed and reviewed hashes for all six callables.

The website checker passed all 70 no-report rows and the three EIP712 comparisons with its default configuration. The three periphery MultiCaller comparisons and the Configuration Store MultiCaller comparison require the file-specific UMA revision classification documented below. A local replay with that proposed role passed all four MultiCaller comparisons. The full website export matched all 66,657 prior protocol rows byte-for-byte. See the [validation receipt](review/periphery-validation.json).

DRPC and MEV Blocker agreed on all 22 catalog capture reads. The [dependency receipt](review/periphery-fixed-dependencies.json) records both providers' agreement on the three SwapProxy targets, Permit2, and the broadcast deployment’s Multicall3 address. The Hardhat SwapProxy compiles byte-for-byte from its Sourcify-verified parent source with the pinned Permit2 immutable. The later full catalog includes its three callables using the verified parent-source replay.

This checkpoint covered four official addresses. The full catalog above adds the other 73.

## Historical checkpoint — Across V3 Configuration Store only

The build covers all eight callables at [AcrossConfigStore `0x3b03509645713718b78951126e0a6de6f10043f5`](https://github.com/across-protocol/contracts/blob/d0725ea001ca119a529065c22134298ec353941c/deployments/mainnet/AcrossConfigStore.json). The official broadcast list and Hardhat artifact agree on the address and deployment block. The compiled ABI and source spans come from Sourcify’s exact match and checksum-pinned Solidity 0.8.13. DRPC and MEV Blocker agree on the pinned block hash, runtime, and both empty EIP-1967 slots. The local compiler replay reproduced all 3,971 runtime bytes. The verified bundle has no linked libraries or fixed protocol calls to additional deployed contracts. Its inherited multicall can dispatch within the same address.

| Callable group | Status | Count |
| --- | --- | ---: |
| MultiCaller | Audited, same code | 1 |
| AcrossConfigStore and Ownable | No report found yet | 7 |

The source comparison for `multicall(bytes[])` is in the [scope supplement](../../supplements/full-version-acrossv3.v1.json). The 2022 OpenZeppelin finding directly links the function and guard in UMA commit `5b37ea818a28479c01e458389a83c3e736306b17`. At the Across commit named as audited, `bf03255cbd1db3045cd2fbf1580f24081f46b43a`, both reviewed pool contracts import the dependency and the lockfile pins `@uma/core` 2.24.1. The package passes the lockfile integrity hash. Its `MultiCaller.sol`, the report-linked source and the deployed file all have SHA-256 `04357035df4820915cdb16246f38c58505bc9291cd8df0a5174cb6202ad97006`. The historical draft marked this callable as “No report found yet.”

The [search supplement](../../supplements/full-version-acrossv3-audit-search.v1.json) contains nine Across and UMA publisher reports with hashes captured for this build. The [scoped commit-role evidence](review/config-store-multicaller.json) records the package and report-link derivation. The website’s current commit-role classifier calls the UMA revision ambiguous because it treats the source links as code references. Review of the file-specific role is still open.

### Configuration Store validation

- `npm run manifest`, `npm run check` and `npm run verify` pass on the branch. The catalog verifier covers 67 builds and 66,665 callables.
- The website Part 2 export has 8 Configuration Store rows with 0 unchecked. All 66,657 existing rows match the export from evidence main `6235bcb` byte-for-byte, using website revision `c69227a` for both exports.
- The native no-report checker passed all 7 applicable rows. The earlier-version and code-not-confirmed checkers had 0 applicable rows. The default same-code checker still rejects the missing reviewed role for MultiCaller. A local rerun of the native checks passed the source, report-link and role predicates with the proposed file-specific role loaded. The [validation receipt](review/config-store-validation.json) records both outcomes.
- The catalog-level report array is empty because the scope credit is attached through the exact-path supplement. This run used local empty-report handling in the website generator. The generated catalog was checked by the evidence repository’s verifier.

This was the first of 77 official addresses in the [deployment ledger](deployments/official-mainnet.json).

## Official deployment coverage

The [Across contracts README](https://github.com/across-protocol/contracts/blob/d0725ea001ca119a529065c22134298ec353941c/README.md#deployed-contract-versions) identifies the [broadcast deployment list](https://github.com/across-protocol/contracts/blob/d0725ea001ca119a529065c22134298ec353941c/broadcast/deployed-addresses.json). The [coverage receipt](deployments/official-mainnet.json) reconciles all 61 Ethereum broadcast entries, 42 [legacy entries](https://github.com/across-protocol/contracts/blob/d0725ea001ca119a529065c22134298ec353941c/deployments/legacy-addresses.json), and 39 [Hardhat artifacts](https://github.com/across-protocol/contracts/tree/d0725ea001ca119a529065c22134298ec353941c/deployments/mainnet) at commit `d0725ea001ca119a529065c22134298ec353941c`. These lists contain 77 distinct Ethereum addresses, 75 of which already had callable rows when the registries were reconciled.

MEV Blocker and Blast agreed on live pinned runtime for two official SpokePoolPeriphery addresses missing from that draft inventory, broadcast `0x97ccdbea4632140639ad5ea9b944aa034eb15fd4` and legacy `0x767e4c20f521a829de4ffc40c25176676878147f`. Both now have [callable evidence](deployments/periphery-callable-evidence.json) from checksum-pinned compiler replay of Sourcify exact matches. The broadcast deployment has 26 callables with defining-file statuses. The legacy deployment has 23 callables with defining-file statuses. The separate screened periphery `0x4e9ef0a5fe749079dd11e68aad5d75fccfaaf9af` had no pinned runtime and is excluded for that reason. The live Hardhat deployment at `0x89415a82d909a7238d69094c3dd1dcc1acbda85c` is already in the draft.

The receipt also records supplemental routed addresses, including fixed proxy targets and Safe components, 31 cross-checked HubPool adapter routes, 16 cross-checked LP-token routes and the factory instance inventory.

## Historical source registry and report-phase review

The [source verification receipt](review/source-verification.json) ties the factory, beacon proxy, beacon logic, fixed dispatcher and SpokePool implementation to accepted Sourcify sources and pinned runtime hashes. Full Blockscout verification and local compiler replay also resolved direct source for three LP tokens, matching 23 callable definitions per address to their prior identical-runtime witness.

The factory bundle contains the BeaconProxy class. Its reproduced runtime matches the 5,079 pinned instances, and dual-provider implementation-slot coverage is now 5,079 of 5,079. The three sampled proxies had Sourcify misses and Blockscout runtime observations without full verification. A follow-up sampled 24 members spaced across factory creation order and found zero accepted registry sources. The [registry sample](review/factory-proxy-registry-sample.json) preserves the queried responses. The fixed dispatcher source covers the defining source of 35,553 draft rows. The 5,079 fallback rows use the factory-embedded proxy source. All 40,632 historical direct-registry flags remain in the scope index.

The [report-phase receipt](review/report-phase-review.json) records the hashed OpenZeppelin reports, scope quotes and public PR lookups. The 2024 V3 report names private PRs #1 and #29, both with public API 404s. The V3 and Oval report names public PRs #514 and #515, whose current PR heads are recorded as leads. The reports do not tie these four phases to immutable reviewed snapshots. 155 of the 156 phase-linked rows conflict with the current document-wide predicate because it picks up the separately reviewed V3 diff. The 2022 V2 report explicitly names the reviewed snapshots for PRs #73 and #119. Their scoped role records are retained for canonical review.

The full catalog uses the verified parent source and exact runtime replay for the factory class and third SwapProxy child. Direct public registry entries for those child contracts are absent.

## Historical draft validation

The [draft summary](scope/summary.json) records 42,137 classifications before the Configuration Store source comparison. It includes 5,141 same-code, 378 earlier-version, 156 code-not-confirmed, and 36,462 no-report rows. The 40,632 factory-instance rows still carry direct-registry flags. These counts describe draft inventory rows, including individual instances. The canonical catalog uses one entry per verified code class.

At the preceding draft checkpoint, the repository catalog verifier and website Part 2 export covered 55 protocols. Across V3 then had no canonical entry.

- The native `check_not_confirmed.compare_check` predicate was replayed with the held report quotes and verified deployed source for three defining-source groups. Seven phase-specific comparisons returned `not-comparable`. The document-wide comparison returned `comparison-possible` for the two SpokePool source groups covering 155 rows.
- The draft validation checked uniqueness and status totals, preserved all 42,088 earlier scope rows and all 3,643 earlier manifest entries byte-for-byte, and confirmed that this branch adds no changes to published catalog data. The comparison used the prior draft head `bb80f806c7e49e160acd0825352a228a5ba95c64` and branch ancestry against `origin/main` at `f5ce73b3de2d06237dd41c99949612ee11345564`.

Both periphery deployments now have an **Audited earlier version, code changed** status for `eip712Domain()`. The [periphery receipt](deployments/periphery-callable-evidence.json) records OpenZeppelin 4.9 report page 6, the normalized difference in `EIP712.sol`, the same-code comparison in its `ShortStrings.sol` dependency, and the deployed files’ exact match to the later v4.9.0 release.

All remaining 24 periphery entries passed the defining-file report search against the held report corpus. The [periphery receipt](deployments/periphery-callable-evidence.json) records their **No report found yet** status and preserves every downstream dependency gap. The 49 periphery entries now have defining-file statuses.
