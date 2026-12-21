# Unicly Ethereum deployment evidence

The V1 and V2 NFT factories, UnicSwap factory and router, UNIC token, and staking versions are under review. The deployment inventory starts from 80 Ethereum creation transactions for the deployer named on the verified UNIC token. Sourcify returns verified runtime source for 64 of those addresses. Inclusion in this inventory alone does not confirm production usage. Final checks cover factory-created addresses, staking and rewards proxy histories, and which initially unverified creations belong to Unicly.

[Verified UNIC deployment](https://etherscan.io/address/0x94E0BAb2F6Ab1F19F4750E42d7349f2740513aD5) · [Unicly source](https://github.com/uniclyNFT/unicly-core) · [Creation inventory](../../../drafts/unicly-ethereum-versions/deployer-creations.json)

## Public audit material

Sentnl lists eight file hashes on page 9 of its 2021 report. Seven corresponding source files in the public core repository match the published hashes at revision `801a94ac035703a58e8658c72a8a8cae169e6441`. The UnicFarm revision still needs recovery. Each reproduced file hash still needs a deployed defining-code comparison before it can support a function status.

Quantstamp distinguishes its V2 review revision `5043c1c` from its remediation revision `8d43b00`. The review repository was unavailable at the expected public address. The named scope and checksum table will be verified separately because their paths and coverage differ.

[Sentnl report](https://github.com/uniclyNFT/Resources/blob/d8b818de9b62159ed34f3d802c43cd558478e760/Unicly%20Security%20Audit.pdf) · [Quantstamp report](https://github.com/uniclyNFT/Resources/blob/d8b818de9b62159ed34f3d802c43cd558478e760/Quantstamp%20Unicly%20V2%20-%20Report.pdf) · [Report receipts](../../../drafts/unicly-ethereum-versions/reports.json)

## Reviewed source comparisons

Seven of Sentnl’s eight published SHA-256 values identify files in the original Unicly core revision. The normalized defining contracts match at thirteen direct deployments in the initial inventory, including both UNIC tokens and both GovernorAlpha and Timelock deployments. Inlined declarations in other contract bundles are recorded as source comparisons. Callable scope still depends on whether the declaration supplies a deployed ABI entry.

Four files inside the V2 UnicConverterGovernorAlphaFactory compiler input match both an explicit Quantstamp scope line and a report SHA-256 value. They are Converter, ConverterGovernorAlpha, ConverterGovernorAlphaConfig, and UnicConverterGovernorAlphaFactory. The report spells the configuration name differently in its explicit scope list. The checksum table supplies the full spelling. EmergencyWithdrawable also matches a report checksum at five candidate addresses. Its scope is being reviewed because the explicit list omits it. The initial V2 Factory and AuctionHandler deployed source files did not match the listed whole-file checksums.

[Sentnl defining source comparisons](../../../drafts/unicly-ethereum-versions/sentnl-source-comparisons.json) · [Quantstamp whole-file checksum comparisons](../../../drafts/unicly-ethereum-versions/quantstamp-checksum-comparisons.json)

## Factory registrations and staking routes

At the pinned Ethereum block, two providers returned the same 81 V1 Converter addresses, 69 V2 Converter addresses, and 91 UnicSwap pair addresses. All 81 V1 Converter deployments share one runtime. All 91 UnicSwap pairs share a different runtime. The 69 V2 contracts are canonical EIP-1167 proxies, and each names the same verified Converter implementation.

The staking and staking-reward proxies point to UnicStakingV6 and UnicStakingRewardManagerV2 respectively at the pinned block. The historical proof records six staking implementations and two reward-manager implementations, each with the upgrade transaction and the corresponding historical EIP-1967 storage value from both providers.

[Factory registrations](../../../drafts/unicly-ethereum-versions/factory-registrations.json) · [Runtime hashes](../../../drafts/unicly-ethereum-versions/factory-runtime-hashes.json) · [Current contract routes](../../../drafts/unicly-ethereum-versions/current-routes.json) · [Staking upgrade routes](../../../drafts/unicly-ethereum-versions/staking-upgrade-routes.json)
