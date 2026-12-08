# Callable audit scope

Read `summary.json` for counts at Ethereum block 26,392,435. Decompress `callable-audit-scope.ndjson.gz` to inspect one row per callable address and ABI signature. Join `scopeId` to `audit-scope-proofs.json` to read the report URL, report digest, page, verbatim scope quote and reviewed revision where confirmed. `scopeLevel` records whether the audit explicitly names the function or includes its defining source. An evidence pointer is relative to the slot directory, using an index or preserved index key in the receipt. Receipt files ending in `.gz` are gzip-compressed JSON.

`No report found yet` rows reference the defining-source and report-search evidence. The index counts classified callables in the supplied evidence. Deployment completeness and the release gate are tracked in the protocol review.

The new WeightedPool instance shares verified sibling runtime outside compiler-defined immutable slots. Its factory event and pinned runtime were corroborated through two providers. Its source registry gate remains open.

The official deployment follow-up appends direct callable rows with rechecked defining-file bindings. Their evidence links the pinned source and compiler inventory to the original report binding. Dependency closure and release integration for the new inventories remain open.
