# Callable audit scope

Read `summary.json` for counts at Ethereum block 26,392,435. Decompress `callable-audit-scope.ndjson.gz` to inspect one row per callable address and ABI signature. Join `scopeId` to `audit-scope-proofs.json` to read the report URL, report digest, page, verbatim scope quote and reviewed revision where confirmed. `scopeLevel` records whether the audit explicitly names the function or includes its defining source. An evidence pointer is relative to the slot directory, using an index or preserved index key in the receipt. Receipt files ending in `.gz` are gzip-compressed JSON.

`No report found yet` rows reference the defining-source and report-search evidence. The index counts classified callables in the supplied evidence. Deployment completeness and the release gate are tracked in the protocol review.

The normalized index has 118 rows, including the three native ZeroEx entries. Their `evidence` pointers resolve to the compiler-derived entrypoints in [the native receipt](../closure/native-source-and-scope.json). Their shared `report-search` record points to the reviewed source comparisons for the later Consensys and Ourovoros revisions.
