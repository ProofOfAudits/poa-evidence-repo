# #67 Alchemix V2

Ethereum mainnet block 26,392,435.

## Callable evidence

The [scope index](data/drafts/67/scope/README.md) covers 751 classified callable rows. Of these, 593 cite quoted report scope and 158 cite source and report-search receipts. The earlier 342-row checkpoint remains in `data/drafts/67/checkpoint.json`.

The two AMO instances of `multicall(bytes[])` have the status **Audit found, code not confirmed**. Their verified source bodies and custom error declaration match the ancestor included by the Code4rena contest scope annex. The complete contract comparison records the interface and declaration differences. The linked archive does not establish a reviewed revision for this file. See the [lineage receipt](data/drafts/67/closure/multicall-lineage.json).

Official address reconciliation and independent review are pending.

Three alETH whitelists and WETHGateway were added after reconciling the official deployment list. The four addresses have Sourcify exact matches and compiler-reproduced runtime at the pinned block. Their 37 callable rows are in the [official deployment source receipt](data/drafts/67/closure/official-verified-callables.json).

The four disabled Static Aave strategy adapters were rebuilt exactly from public Foundry revision `5c6c1c7999ac9c0cd1762f16173ed29232942c66`. The build matches full runtime at the pinned block and all four original creation inputs with constructor arguments. The [rebuild receipt](data/drafts/67/closure/legacy-aave-source.json) records 28 callables and their report-search results. The explorer source-verification gate remains open for these addresses.
