# #66 Superfluid

Ethereum mainnet block 26,392,435.

The current checkpoint has 7,469 evidence-backed callable statuses. Full deployment and callable reconciliation is in progress. The draft remains open until every callable has an evidence-backed status and review is complete.

The callable checkpoint is under `data/drafts/66/`. `checkpoint.json` records the four status counts and evidence-file digests. `callables.ndjson` contains the per-function records. Evidence files with a `.gz` suffix are gzip-compressed JSON. This checkpoint has separate scope and release checks pending.

## Callable scope index

The scope index covers 7,548 classified callable rows. 7,288 rows link to quoted report scope. The other rows link to the underlying source and report-search receipt. See [the scope index](data/drafts/66/scope/README.md) for the callable list, report citations and counts. This section includes callable scope work added after the earlier checkpoint.

## Pool proxy source qualification

Both pool proxy runtime classes have a fully verified Blockscout source witness.
Checksum-pinned Solidity 0.8.30 rebuilt both complete runtimes using the compiler-declared beacon immutable.
The complete bytes match both pinned RPC reads for each of the 128 enumerated pools.
The [source witness ledger](data/drafts/66/provenance/pool-source-witnesses.json) lists the witnesses, their source and compiler digests, and every covered instance.
