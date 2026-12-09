# #63 Stargate V2

Ethereum mainnet block 26,392,435.

The current checkpoint has 512 evidence-backed callable statuses. Full deployment and callable reconciliation is in progress. The draft remains open until every callable has an evidence-backed status and review is complete.

The callable checkpoint is under `data/drafts/63/`. `checkpoint.json` records the four status counts and evidence-file digests. `callables.ndjson` contains the per-function records. Evidence files with a `.gz` suffix are gzip-compressed JSON. This checkpoint has separate scope and release checks pending.

## Callable scope index

The scope index covers 633 classified callable rows. 496 rows link to quoted report scope. The other rows link to the underlying source and report-search receipt. See [the scope index](data/drafts/63/scope/README.md) for the callable list, report citations and counts. This section includes callable scope work added after the earlier checkpoint.

## Deployment completeness and source verification

The [official Ethereum Stargate V2 deployment directory](https://github.com/stargate-protocol/stargate-v2/tree/348621c5430064e8d79445b8c1b8136fe3fbd967/packages/stg-evm-v2/deployments/ethereum-mainnet/) contains 21 deployment artifacts. Nineteen contracts contribute 525 compiled entry points. The two verified linked libraries have zero standalone callable entry points. The six LP tokens created by the pools contribute 108 callable rows, for 633 total at the pinned block. [Deployment reconciliation](data/drafts/63/closure/deployment-completeness.json) lists the address, inclusion reason and artifact digest for every deployment. It also records pinned reads showing the common planner address has no runtime. LayerZero V2 is the external dependency.

The EURC LP token's 18 callable rows use factory-source and runtime proof. The direct registry recheck returned no Sourcify match and only partial Blockscout verification. This direct source gate and the protocol-specific release and review checks remain open.

## Direct source verification closed

Sourcify now reports exact creation and runtime matches for all 1 previously outstanding addresses, covering 18 callable rows. Each returned runtime was hashed and checked against the retained pinned runtime. The [direct source receipts](data/drafts/63/closure/sourcify-direct-match.json) supersede the negative registry probes above. The callable audit statuses are unchanged. Canonical catalog integration, status gates and independent review are still pending.

## Reviewed CreditMessaging patch

The Zellic patch review lists `CreditMessagingMintableBurnable.sol` on physical page 5 and identifies the reviewed change from `1d37fcc` to `c2c9c7f`. The source file was added in that review diff and matches the deployed defining file byte-for-byte. This separate binding supports the same-code status for `mintCredits` and `burnCredits`. The [reviewed diff receipt](data/drafts/63/closure/stargate-credit-messaging-reviewed-diff.json) and [commit role receipts](data/drafts/63/closure/reviewed-commit-roles.json) preserve the source comparison and report quotes.
