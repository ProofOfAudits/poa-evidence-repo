# #63 Stargate V2

Ethereum mainnet block 26,392,435.

The deployed Ethereum V2 scope includes 27 contracts and libraries and 633 callable entries. The [scope index](../../../data/drafts/63/scope/README.md) links each callable to its defining Solidity file and audit evidence.

## Callable scope index

The scope index covers 633 classified callable rows. 496 rows link to quoted report scope. The other rows link to the underlying source and report-search receipt. See [the scope index](../../../data/drafts/63/scope/README.md) for the callable list, report citations and counts. This section includes callable scope work added after the earlier checkpoint.

## Deployment completeness and source verification

The [official Ethereum Stargate V2 deployment directory](https://github.com/stargate-protocol/stargate-v2/tree/348621c5430064e8d79445b8c1b8136fe3fbd967/packages/stg-evm-v2/deployments/ethereum-mainnet/) contains 21 deployment artifacts. Nineteen contracts contribute 525 compiled entry points. The two verified linked libraries have zero standalone callable entry points. The six LP tokens created by the pools contribute 108 callable rows, for 633 total at the pinned block. [Deployment reconciliation](../../../data/drafts/63/closure/deployment-completeness.json) lists the address, inclusion reason and artifact digest for every deployment. It also records pinned reads showing the common planner address has no runtime. LayerZero V2 is the external dependency.

Sourcify reports exact creation and runtime matches for the EURC LP token, covering 18 callable rows. The returned runtime matches the retained pinned runtime. The [direct source receipt](../../../data/drafts/63/closure/sourcify-direct-match.json) records the comparison.

## Reviewed CreditMessaging patch

The Zellic patch review lists `CreditMessagingMintableBurnable.sol` on physical page 5 and identifies the reviewed change from `1d37fcc` to `c2c9c7f`. The source file was added in that review diff and matches the deployed defining file byte-for-byte. This separate binding supports the same-code status for `mintCredits` and `burnCredits`. The [reviewed diff receipt](../../../data/drafts/63/closure/stargate-credit-messaging-reviewed-diff.json) and [commit role receipts](../../../data/drafts/63/closure/reviewed-commit-roles.json) preserve the source comparison and report quotes.

## Release verification

The canonical catalog includes all 633 callable entries. The four audit status checks passed with zero failures, unavailable results, or unchecked entries. The website export preserves all 50,790 previously cataloged callable rows. The independent review approved the deployment scope, source verification, and status evidence. The [release check receipt](./release-checks.json) records the baseline, output digests, and results.
