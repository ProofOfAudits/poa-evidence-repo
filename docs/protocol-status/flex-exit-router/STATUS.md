# Flex Exit Router on Ethereum

Flex's December 17 disclosure identifies the affected Ethereum router. Its verified Solidity source is `src/periphery/ExitRouter.sol:FlexExitRouter`. Two Ethereum providers match Sourcify's exact-match runtime at both the catalog snapshot and the incident block. This draft is scoped to the exit router.

[Flex disclosure](https://github.com/flexmeow/flex-security/blob/d5ec30e9378e881565eabbdcd22419ae98900a39/disclosures/2026-12-17.md) · [Sourcify source record](https://sourcify.dev/server/v2/contract/1/0xe8a511403B0C83e7b85513e00Ed39996B48c2aeD)

The August Dedaub report describes a review of changes in PR #20. Its named revision has no `ExitRouter.sol`. The August Zero Cool review lists 10 scoped paths and omits `ExitRouter.sol`. The deployed router is still open for report discovery and function-level evidence binding.

[Dedaub report](https://github.com/flexmeow/flex-security/blob/d5ec30e9378e881565eabbdcd22419ae98900a39/audits/Flex-v1.1-August-05-2026-dedaub.pdf) · [Dedaub review revision](https://github.com/flexmeow/flex-contracts/tree/92dfb87b9a5aeec994a78a339b76d70ca811cd30) · [Zero Cool review](https://github.com/flexmeow/flex-security/blob/d5ec30e9378e881565eabbdcd22419ae98900a39/audits/zero-cool-flex-v2-review.pdf)


The verified deployment’s defining file is byte-for-byte identical to the allocator repository’s file at commit `8875dcbc44cd5ab3bc4159ccde262b9bcbd02ea8`. This identifies a source revision for the deployed router. Its reviewed revision remains open.

Yearn’s December risk assessment identifies `ExitRouter.sol` as part of the allocator layer and attributes review of that layer to Zero Cool and Yearn internal security. The assessment does not provide the underlying allocator review or pin its revision. The six reports published in the Flex security repository cover core scopes. None establishes coverage for the deployed allocator router. The draft preserves both the public review reference and the exact deployed source match while function-level release checks remain open.

[Matching source revision](https://github.com/flexmeow/flex-allocator/blob/8875dcbc44cd5ab3bc4159ccde262b9bcbd02ea8/src/periphery/ExitRouter.sol) · [Yearn risk assessment](https://github.com/yearn/risk-score/blob/007b9a53f0d7c218fa85a3e67cfe8bf197f54172/reports/report/flex.md#L60) · [Report and source verification](../../../drafts/flex-exit-router/review-discovery.json)
