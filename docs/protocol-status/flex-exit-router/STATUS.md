# Flex Exit Router on Ethereum

Flex's December 17 disclosure identifies the affected Ethereum router. Its verified Solidity source is `src/periphery/ExitRouter.sol:FlexExitRouter`. Two Ethereum providers match Sourcify's exact-match runtime at both the catalog snapshot and the incident block. This draft is scoped to the exit router.

[Flex disclosure](https://github.com/flexmeow/flex-security/blob/d5ec30e9378e881565eabbdcd22419ae98900a39/disclosures/2026-12-17.md) · [Sourcify source record](https://sourcify.dev/server/v2/contract/1/0xe8a511403B0C83e7b85513e00Ed39996B48c2aeD)

The August Dedaub report describes a review of changes in PR #20. Its named revision has no `ExitRouter.sol`. The August Zero Cool review lists 10 scoped paths and omits `ExitRouter.sol`. The deployed router is still open for report discovery and function-level evidence binding.

[Dedaub report](https://github.com/flexmeow/flex-security/blob/d5ec30e9378e881565eabbdcd22419ae98900a39/audits/Flex-v1.1-August-05-2026-dedaub.pdf) · [Dedaub review revision](https://github.com/flexmeow/flex-contracts/tree/92dfb87b9a5aeec994a78a339b76d70ca811cd30) · [Zero Cool review](https://github.com/flexmeow/flex-security/blob/d5ec30e9378e881565eabbdcd22419ae98900a39/audits/zero-cool-flex-v2-review.pdf)
