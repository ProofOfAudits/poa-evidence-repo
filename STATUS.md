# #68 0x Exchange Proxy

Ethereum mainnet block 26,392,435.

The Exchange Proxy surface has 118 classified callables at this pin. The 115 routed rows are byte-for-byte identical to the prior checkpoint. Three native entries were appended. The draft remains open for deployment completeness, canonical catalog checks and independent review.

| Status | Callables |
| --- | ---: |
| Audited, same code | 0 |
| Audited earlier version, code changed | 15 |
| Audit found, code not confirmed | 42 |
| No report found yet | 61 |

The [callable inventory](data/drafts/68/callables.ndjson) and [checkpoint](data/drafts/68/checkpoint.json) contain all 118 rows. The [routed scope index](data/drafts/68/scope/README.md) links 57 routed rows to quoted scope and 58 to their source and report-search receipts.

## Native ZeroEx source and report scope

The exact runtime rebuild identifies three native entries in `ZeroEx.sol`. They are `fallback()` at line 49, `receive()` at line 64 and `getFunctionImplementation(bytes4)` at line 71. The deployed source equals the file at `548c30d6a036a61f8c455a92e6eb3929088a63ed`.

Consensys Diligence names `ZeroEx.sol` in Appendix 1 and gives the SHA-1 of the file at its December 2020 reviewed commit. Ourovoros names the same path in the governance report's Files In Scope table on pages 5–6, at the pre-audit commit on page 2. Each reviewed revision descends from the deployed source anchor and differs by six normalized statements. The two ABDK reports searched contain no defining-file scope hit. The version-specific ruling for all three native entries is **No report found yet**. See the [source and scope receipt](data/drafts/68/closure/native-source-and-scope.json) for the file hashes, exact quotes and ancestry.

## Pinned replay

MEV Blocker and Tenderly agreed on 176 queries per provider, including the block hash, 39 runtimes, 129 selector getter reads and six dispatch observations. The 320 registry update events reconcile to 116 nonzero selector entries. Of those, 115 reach callable bodies. The remaining ERC-165 registration routes to a facet with no matching selector or fallback. The [replay verification](data/drafts/68/closure/replay-verification.json) links the raw receipts and the [exclusion proof](data/drafts/68/closure/exclusions.json) records the exact compiled method identifiers.
