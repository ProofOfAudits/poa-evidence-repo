# #68 0x Exchange Proxy

Ethereum mainnet block 26,392,435.

The current checkpoint has 8 evidence-backed callable statuses. Full deployment and callable reconciliation is in progress. The draft remains open until every callable has an evidence-backed status and review is complete.

The callable checkpoint is under `data/drafts/68/`. `checkpoint.json` records the four status counts and evidence-file digests. `callables.ndjson` contains the per-function records. Evidence files with a `.gz` suffix are gzip-compressed JSON. This checkpoint has separate scope and release checks pending.

## Callable scope index

The scope index covers 115 classified callable rows. 57 rows link to quoted report scope. The other rows link to the underlying source and report-search receipt. See [the scope index](data/drafts/68/scope/README.md) for the callable list, report citations and counts. This section includes callable scope work added after the earlier checkpoint.

## Native ZeroEx source and report scope

The exact runtime rebuild identifies three native entries in `ZeroEx.sol`. They are `fallback()` at line 49, `receive()` at line 64 and `getFunctionImplementation(bytes4)` at line 71. The deployed source equals the file at `548c30d6a036a61f8c455a92e6eb3929088a63ed`.

Consensys Diligence names `ZeroEx.sol` in Appendix 1 and gives the SHA-1 of the file at its December 2020 reviewed commit. Ourovoros names the same path in the governance report's Files In Scope table on pages 5–6, at the pre-audit commit on page 2. Each reviewed revision descends from the deployed source anchor and differs by six normalized statements. The two ABDK reports searched contain no defining-file scope hit. The version-specific ruling for all three native entries is **No report found yet**. See the [source and scope receipt](data/drafts/68/closure/native-source-and-scope.json) for the file hashes, exact quotes and ancestry.
