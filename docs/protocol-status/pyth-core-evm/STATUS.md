# Pyth Core Ethereum EVM

Slot #80. Ethereum mainnet only. Verification block 26,392,435.

- Official starting registry: https://docs.pyth.network/price-feeds/core/contract-addresses/evm
- Review in progress. Catalog publication requires a complete address and function inventory, pinned source, audit evidence, all four gates, and zero unchecked rows.

## Pinned deployment inventory

Official registry: https://github.com/pyth-network/pyth-crosschain/blob/e75a2ec6291a656db0b1bfc30a8cc0257a33c8a0/contract_manager/src/store/contracts/EvmPriceFeedContracts.json

- The official Ethereum registry has two distinct addresses marked `pro-compatible-production`; both were read. Each EIP-1967 implementation is recorded, with 51 explorer ABI functions per implementation. Proxy and implementation versions are tracked below.
- Product boundary and dependencies need to be established from source and the official Core, Pro, and Core Compatible definitions. Governance, verification routes and any linked libraries are still open. The published Trail of Bits Pyth Entropy report applies to a different product; version-specific price-feed audit scope remains to be established.
- Registry artifact SHA-256: `00557711d6a67b49a511b9e936a981b93c2d6d004b25fc12663298a98a47fbf2`.
- Product definitions: https://docs.pyth.network/pro/contract-addresses

The two RPC providers returned identical runtime for every address in this table. [The receipt](./pinned-deployments.json) records SHA-256 of the decoded runtime, route reads, and signatures obtained where the explorer provided an ABI. ABI counts are for each listed address and can include overlapping or delegated surfaces. They are not catalog totals.

| Contract or observed route | Address | Runtime bytes | Explorer ABI functions |
| --- | --- | ---: | ---: |
| Pyth Ethereum registry entry A | `0x4305FB66699C3B2702D4d05CF36551390A4c69C6` | 680 | 0 |
| Pyth Ethereum registry entry B | `0x14b9932cc9AC8Ee03301665a8644A753f46D8552` | 177 | 0 |
| Pyth Ethereum registry entry A eip1967Implementation | `0x3f38404a2e3cb949bcdfa19a5c3bdf3fe375feb0` | 24067 | 51 |
| Pyth Ethereum registry entry B eip1967Implementation | `0xe15357fb7ab31e091583b9c4b4135bb2f176f38e` | 24498 | 51 |

The function catalog and active release are unchanged. No four-status classification or independent sign-off is claimed for this draft.

Both Pyth price-feed deployments resolve to the same protocol-owned WormholeReceiver proxy through `wormhole()`. The proxy and its EIP-1967 implementation were pinned. Both main price-feed proxy shells matched Solidity rebuilds exactly, and both price-feed implementations matched executable bytes. Receiver implementation source, routing and audit scopes remain to be closed.

## Audit scope for publication

The Zellic Pyth Governance, Pyth Oracle Client and Pyth2Wormhole reports were checked. PDF page 5 of each names its repository as pyth-governance, pyth-client or pyth2wormhole, respectively. The reviewed source paths must be tied to the deployed Solidity files before any of these reports can establish scope for the two price-feed routes and shared receiver.

[Source for the reports](https://github.com/Zellic/publications/tree/0211799c7fd97cb96c2227da784922359d443419)

[Callable audit scope by contract, signature and selector](./CALLABLE-AUDIT-SCOPE.md).

The checksum-pinned compiler reproduced the shared receiver implementation runtime byte for byte. The [receiver rebuild](./receiver-implementation-rebuild.json) maps all 16 callable entries on that implementation to defining Solidity files. The search for a report that names and reviews those deployed files continues.

## Historical EVM audit comparisons

Pyth's historical security index identifies the Zellic 2022 EVM assessment, the CertiK Ethereum assessment, and the Zellic 2023 accumulators patch review. The [source comparison receipt](./historical-report-source-comparisons.json) records the PDF hashes, quoted scope files, stated source pins, and defining-file comparisons for 98 callable entries. The named CertiK scope-table SHA-256 values were checked against the source bytes at the listed revisions.

Some deployed files match a later listed revision whose file checksum does not occur in the scope table. Provisional file matches do not assign audit credit. The remaining work is to establish the role and exact scope of each reviewed revision, review the exact patch scope and inherited dependency citations before the four status gates.

The [CertiK scope checksum reconciliation](./certik-scope-checksum-reconciliation.json) independently re-fetched the three publisher-hosted reports and verified their SHA-256 digests. For 76 callable entries, a historical defining file at a stated commit has the checksum printed in the CertiK scope table. Three deployed entries match a checksum-backed historical file after normalization, and 73 differ from those checksum-backed versions. Another 22 entries have other historical file comparisons. These are source comparison results. Final callable statuses still require review of the later patch, inherited dependency files, and the four release gates.

## Patch and inherited sources

The [Zellic patch comparison](./zellic-patch-scope-comparison.json) records the report's scope citation to PR #929, its single visible commit, and the files named as changed. The pinned deployed defining files differ from that source for all 56 callable entries mapped to those files. The report describes a patch review. Its PR link does not establish that unchanged statements received review.

The [dependency provenance receipt](./inherited-source-provenance.json) identifies the defining sources for all 26 inherited callables. The deployed AbstractPyth.sol bytes match the integrity-verified npm packages 4.2.0 and 4.3.1. The OpenZeppelin files match specific 4.x source releases. Neither source identity nor a package version establishes audit coverage. Exact file scope for the inherited dependencies and the status gates remain open.

## Draft catalog build

The generated catalog contains six deployed contracts and 124 callable entries at Ethereum block 26,392,435. All 22 pinned reads agreed on two independent RPC providers. These reads tie both official registry entries to their live implementations and to the shared receiver.

The scope supplement compares 98 entries to report-scoped historical source using reviewed file pins. CertiK evidence uses the listed revision whose exact file bytes match the published scope checksum. Twenty-six inherited entries still require file-specific audit status verification. The draft catalog is pending final status checkers and independent review.

The inherited-file audit search checked the three Pyth EVM reports and relevant OpenZeppelin 4.x reports. All 26 rows passed the no-report checker. The targeted explorer export shows zero unchecked. The [reviewed-commit receipt](./reviewed-commit-roles.json) records the exact source quote and roles used in the two historical bindings. The remaining gates and independent review are pending.

## Release verification

The full explorer export preserves all 50,666 earlier rows exactly. Pyth has three same-code, 95 earlier-version, and 26 no-report entries, with zero unchecked. All four status checkers and independent review passed. The [release receipt](./release-checks.json) includes the April 2022 Pyth2Wormhole exclusion. Its early Ethereum scope does not contain the inherited files at issue.
