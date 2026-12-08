# #64 Superform V1

Ethereum mainnet block 26,392,435.

The current checkpoint has 5,052 evidence-backed callable statuses. Full deployment and callable reconciliation is in progress. The draft remains open until every callable has an evidence-backed status and review is complete.

The callable checkpoint is under `data/drafts/64/`. `checkpoint.json` records the four status counts and evidence-file digests. `callables.ndjson` contains the per-function records. Evidence files with a `.gz` suffix are gzip-compressed JSON. This checkpoint has separate scope and release checks pending.

## Callable scope index

The scope index covers 15,234 classified callable rows. 14,625 rows link to quoted report scope. The other rows link to the underlying source and report-search receipt. See [the scope index](data/drafts/64/scope/README.md) for the callable list, report citations and counts. This section includes callable scope work added after the earlier checkpoint.
