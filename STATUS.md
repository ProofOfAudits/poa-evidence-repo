# Balancer V3 (#61)

Ethereum mainnet block 26,392,435.

The current checkpoint has 7,695 evidence-backed callable statuses. Full deployment, instance, and selector reconciliation is in progress. The draft remains open until the zero-unchecked gate, repository verifiers, and independent review are complete.

The callable checkpoint is under `data/drafts/61/`. `checkpoint.json` records the four status counts and evidence-file digests. `callables.ndjson` contains the per-function records. Evidence files with a `.gz` suffix are gzip-compressed JSON. This checkpoint has separate scope and release checks pending.

## Callable scope index

The scope index covers 81,745 classified callable rows. 81,727 rows link to quoted report scope. The other rows link to the underlying source and report-search receipt. See [the scope index](data/drafts/61/scope/README.md) for the callable list, report citations and counts. This section includes callable scope work added after the earlier checkpoint.

Twenty-one callables now have reviewed earlier versions. The recovered WeightedPool class adds 37 callable rows with direct registry verification pending. Thirty-three enumerated callables still need scope decisions and 222 discovered addresses still need callable inventories.

## Defining-file version order

The 33 open callable keys span WrappedBalancerPoolToken (5), CowSwapFeeBurner (13), and PoolHelperCommon (15). Certora's January 26, 2026 report states on page 4, “All contracts in the balancer-v3-monorepo are considered in scope.” The reviewed commit is `fd1c3712d8681e35caaf8a2691ca36d351c436ea`. Each deployed defining file exactly matches a Git blob at an ancestor of that commit and differs after normalization from the reviewed file. Neither of the two PRs separately cited on page 4 modified those paths.

[The version-order receipt](data/drafts/61/closure/defining-file-version-order.json) records the source URLs, report digest, file hashes, Git blobs, normalized comparisons and callable signatures. The reviewed files are later versions. All 33 callable keys remain unresolved pending Balancer V3 admission to the website checker's owner-scoped later-version rule.
