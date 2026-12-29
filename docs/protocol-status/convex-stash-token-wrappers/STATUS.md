# Convex Ethereum stash token wrappers

This review extends the published Convex Booster inventory to the per-token wrappers created by its reward stashes. It starts from the 585 stash addresses already verified at Ethereum block 26,392,435 and follows each verified wrapper-enabled stash's on-chain token registry.

The [official Convex platform registry](https://github.com/convex-eth/platform/blob/4f22038387ca4ce014dec3d7f5781a8e28051c13/contracts/contracts.json) identifies the Booster, the clone factory, and the stash token wrapper implementation. The [wrapper-enabled stash source](https://github.com/convex-eth/platform/blob/4f22038387ca4ce014dec3d7f5781a8e28051c13/contracts/contracts/ExtraRewardStashV3.sol#L144-L170) records each reward token in an append-only list. The Booster's append-only pool list also includes pools marked shut down.

At block 26,392,435, the two wrapper-enabled stash templates account for 446 Booster stashes. Two Ethereum providers agreed on all 528 token records reached using `tokenCount()`, `tokenList(i)`, and `tokenInfo(token)`. Twenty CRV records have a zero wrapper address. The other 508 records point to 508 distinct ERC-1167 deployments. Both providers returned the same runtime and confirmed each wrapper's `token()` and `rewardPool()` against its stash record. The canonical clone runtime explicitly delegates to `0xc19cf0eaa43ee080c3cb8fb7db388091d3a13eb7`.

Every new address inherits the same 12 callable implementation entries when the implementation runs. All 12 currently display **No report found yet** under the same previously verified defining-source search. The four held public Convex platform audits have no matching reviewed scope for that defining file. The 647 Convex callable row IDs and statuses have the same meaning, with the cloned addresses registered separately in the implementation's address membership list.

The reward-pool address in each token record describes a separate deployment. The `rewardAddress` references are retained as route evidence. A complete inventory of the VirtualBalanceRewardPool family also requires the older stash classes and any other parents that use RewardFactory.

The wrapper list covers 82 shut-down stashes. The 508 new addresses have no overlap in the previously published catalog or the catalog changes in 22 other open pull requests. An independent reviewer decoded both providers' captures and re-queried the pinned chain, template, and samples from both wrapper-enabled families.

All four audit-status gates passed. The production evaluator matched all 145,623 previous callable-row digests. The only data addition is the wrapper deployment census and address membership.
