# Unicly Ethereum deployment evidence

The V1 and V2 NFT factories, UnicSwap factory and router, UNIC token, and staking versions are under review. The deployment inventory starts from 80 Ethereum creation transactions for the deployer named on the verified UNIC token. Sourcify returns verified runtime source for 64 of those addresses. Inclusion in this inventory alone does not confirm production usage. Final checks cover factory-created addresses, staking and rewards proxy histories, and which initially unverified creations belong to Unicly.

[Verified UNIC deployment](https://etherscan.io/address/0x94E0BAb2F6Ab1F19F4750E42d7349f2740513aD5) · [Unicly source](https://github.com/uniclyNFT/unicly-core) · [Creation inventory](../../../drafts/unicly-ethereum-versions/deployer-creations.json)

## Public audit material

Sentnl lists eight file hashes on page 9 of its 2021 report. Seven corresponding source files in the public core repository match the published hashes at revision `801a94ac035703a58e8658c72a8a8cae169e6441`. The UnicFarm revision still needs recovery. Each reproduced file hash still needs a deployed defining-code comparison before it can support a function status.

Quantstamp distinguishes its V2 review revision `5043c1c` from its remediation revision `8d43b00`. The review repository was unavailable at the expected public address. The named scope and checksum table will be verified separately because their paths and coverage differ.

[Sentnl report](https://github.com/uniclyNFT/Resources/blob/d8b818de9b62159ed34f3d802c43cd558478e760/Unicly%20Security%20Audit.pdf) · [Quantstamp report](https://github.com/uniclyNFT/Resources/blob/d8b818de9b62159ed34f3d802c43cd558478e760/Quantstamp%20Unicly%20V2%20-%20Report.pdf) · [Report receipts](../../../drafts/unicly-ethereum-versions/reports.json)
