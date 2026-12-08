# Balancer V3 (#61)

Ethereum mainnet block 26,392,435.

The initial checkpoint had 7,695 evidence-backed callable statuses. Full deployment, instance, and selector reconciliation is in progress. The draft remains open until the zero-unchecked gate, repository verifiers, and independent review are complete.

The callable checkpoint is under `data/drafts/61/`. `checkpoint.json` records the four status counts and evidence-file digests. `callables.ndjson` contains the per-function records. Evidence files with a `.gz` suffix are gzip-compressed JSON. This checkpoint has separate scope and release checks pending.

## Callable scope index

The scope index covers 82,011 classified callable rows. 81,993 rows link to quoted report scope. The other rows link to the underlying source and report-search receipt. See [the scope index](data/drafts/61/scope/README.md) for the callable list, report citations and counts. This section includes callable scope work added after the earlier checkpoint.

Twenty-one callables now have reviewed earlier versions. The recovered WeightedPool class adds 37 callable rows with direct registry verification pending. The scope index preserves the 81,745 previous rows and adds 266 defining-file bindings for newly inventoried official deployments. There are 322 enumerated callables awaiting status decisions and 222 previously discovered factory addresses awaiting inventories.

## Defining-file version order

The 33 open callable keys span WrappedBalancerPoolToken (5), CowSwapFeeBurner (13), and PoolHelperCommon (15). Certora's January 26, 2026 report states on page 4, “All contracts in the balancer-v3-monorepo are considered in scope.” The reviewed commit is `fd1c3712d8681e35caaf8a2691ca36d351c436ea`. Each deployed defining file exactly matches a Git blob at an ancestor of that commit and differs after normalization from the reviewed file. Neither of the two PRs separately cited on page 4 modified those paths.

[The version-order receipt](data/drafts/61/closure/defining-file-version-order.json) records the source URLs, report digest, file hashes, Git blobs, normalized comparisons and callable signatures. The reviewed files are later versions. All 33 callable keys remain unresolved pending Balancer V3 admission to the website checker's owner-scoped later-version rule.

## Official deployment coverage

The source is Balancer's [Ethereum mainnet deployment registry](https://github.com/balancer/balancer-deployments/blob/b55dc2b8a46bce8f27aed5a3b03f719f662f860a/addresses/mainnet.json) at commit `b55dc2b8a46bce8f27aed5a3b03f719f662f860a` (August 12, 2026). The [address-by-address ledger](data/drafts/61/deployment/official-mainnet-coverage.json) accounts for all 283 entries. dRPC and MEV Blocker agreed on nonempty runtime at the pinned block for all 92 V3 entries, including deprecated deployments and the migration script. See the [pinned runtime receipt](data/drafts/61/deployment/official-mainnet-runtime.json).

| Official entries | Count | Draft coverage |
| --- | ---: | --- |
| V3 | 64 | Callable rows in draft scope index with no recorded open status decisions |
| V3 | 24 | Callable rows in draft scope index with open status decisions |
| V3 | 4 | Direct callable inventory with report bindings pending |
| Shared V2 Authorizer | 1 | Pinned V3 Vault dependency, with 13 direct callables newly enumerated and awaiting report binding |
| Other V2 entries | 190 | Outside the V3 deployment list. Any fixed dependency discovered through routing requires separate inclusion. |

The [source and compiler receipt](data/drafts/61/deployment/official-mainnet-source-inventory.json) records 542 newly enumerated V3 direct callables and 13 for the shared Authorizer. The [defining-file binding receipt](data/drafts/61/deployment/official-mainnet-defining-file-bindings.json) binds 266 V3 rows after rechecking the cited report, reviewed role and code comparison. Of those rows, 221 are same code and 45 are changed from an earlier reviewed version. The remaining gaps are 276 V3 direct callables, 13 Authorizer callables and the 33 original version-order decisions. Release integration and dependency closure for the new inventories are open.

The [shared Authorizer report receipt](data/drafts/61/deployment/shared-authorizer-report-scope.json) records the OpenZeppelin, Trail of Bits and Certora V2 comparisons. Certora’s reviewed snapshot matches both defining files, while the report states Vault formal-verification scope. Its fix note and library recommendation require a separate file-scope decision for the shared Authorizer.

The 222 previously discovered factory addresses still lack callable inventories. Deprecation is a registry label and the ledger retains their blockers. The separate WeightedPool child with 37 scope rows still has the direct verification gate open. A fresh Sourcify lookup returned HTTP 404 and Blockscout supplied no full verification. Factory discovery and fixed dependency reconciliation remain open beyond the static registry.
