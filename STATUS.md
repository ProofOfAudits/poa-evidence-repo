# #67 Alchemix V2

Ethereum mainnet block 26,392,435.

## Callable evidence

The [scope index](data/drafts/67/scope/README.md) covers 686 classified callable rows. Of these, 568 cite quoted report scope and 118 cite source and report-search receipts. The earlier 342-row checkpoint remains in `data/drafts/67/checkpoint.json`.

The two AMO instances of `multicall(bytes[])` have the status **Audit found, code not confirmed**. Their verified source bodies and custom error declaration match the ancestor included by the Code4rena contest scope annex. The complete contract comparison records the interface and declaration differences. The linked archive does not establish a reviewed revision for this file. See the [lineage receipt](data/drafts/67/closure/multicall-lineage.json).

Four strategy adapter addresses still need verified source. Official address reconciliation and independent review are pending.

Three alETH whitelists and WETHGateway were added after reconciling the official deployment list. The four addresses have Sourcify exact matches and compiler-reproduced runtime at the pinned block. Their 37 callable rows are in the [official deployment source receipt](data/drafts/67/closure/official-verified-callables.json). The scope index now contains 723 rows.
