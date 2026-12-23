# Ammalgam DLEX on Ethereum

Ammalgam's mainnet deployment list names the factory and peripheral lending contract. Both addresses have verified Solidity source records. Their runtimes agree with two Ethereum providers at catalog block 26,392,435. This intake covers the documented addresses and leaves the factory's market inventory and the affected market's deployment and review linkage open.

[Official deployment list](https://github.com/Ammalgam-Protocol/docs/blob/e251801facb7f130454134b5d6edd4b4dcccf882/docs/developer-guide/deployed-contracts.md) · [Verified source records](../../../drafts/ammalgam-dlex/source-records.json) · [Two-provider runtime evidence](../../../drafts/ammalgam-dlex/ammalgam-runtime-verification.json)

The project's published security review history separates manual reviews, competitions, formal verification, and automated scans. A project-level review record establishes that a review took place. Function status requires the reviewed revision and defining-file match for each deployment.

[Security review history](https://github.com/Ammalgam-Protocol/docs/blob/e251801facb7f130454134b5d6edd4b4dcccf882/docs/security.mdx) · [Published Cantina competition](https://cantina.xyz/competitions/02c29467-cb27-4beb-b2ef-500ad95e1a51)

## Pinned factory inventory

Two Ethereum providers agree on the factory’s nine market addresses at catalog block 26,392,435, as well as its beacon, hook registry, and saturation and geometric TWAP state references. They also agree on the beacon and state proxy implementation addresses. Sourcify has verification records for 11 of the 12 enumerated addresses. The remaining market returned no Sourcify record, and the Blockscout fallback returned HTTP 403. The affected market’s reviewed-code link remains open.

[Factory inventory](../../../drafts/ammalgam-dlex/factory-inventory.json) · [Source records](../../../drafts/ammalgam-dlex/factory-source-records.json) · [Pinned implementation routes](../../../drafts/ammalgam-dlex/factory-routes.json)


## Published competition scope

Cantina’s competition scope names the `Ammalgam-Protocol/core-v1` repository at commit `634bb3f4a3a400fb3123cd23db788640e367c2da` and all contracts within the `contracts` directory. The public repository and commit endpoints both return HTTP 404. The competition scope establishes a reviewed-source lead for core definitions. The deployed implementation linkage and the separately deployed peripheral scope require additional evidence. No function status is assigned from this announcement alone.

[Cantina scope announcement](https://cantina.xyz/competitions/02c29467-cb27-4beb-b2ef-500ad95e1a51) · [Scope and revision record](../../../drafts/ammalgam-dlex/competition-scope.json)


## Runtime match for the ninth market

The market without its own source registry record has byte-for-byte matching deployed runtime at the pinned block in two Ethereum archive reads. Its runtime matches all eight source-verified `PairBeaconProxy` deployment records. The runtime match identifies the proxy shell. The market’s implementation route and function-level review status are tracked separately.

[Runtime comparison evidence](../../../drafts/ammalgam-dlex/unlisted-runtime-match.json)

All nine factory markets have identical runtime bytes at the catalog block. The market without an individual source record therefore shares the verified runtime of a market that does have a source record. Both providers also agree on each market’s underlying token addresses and symbols. These reads establish the factory inventory at the catalog block. Identifying the reported incident market still requires an incident-era deployment match.

[Market runtime comparison](../../../drafts/ammalgam-dlex/market-runtime-inventory.json) · [Market asset inventory](../../../drafts/ammalgam-dlex/market-asset-inventory.json)


The pinned `underlyingTokens` call returns two token addresses for each of the nine factory markets. Both archive providers return identical values for every market. These reads cover token identity for the pinned market census. Function review attribution is tracked separately.

[Two-provider underlying token inventory](../../../drafts/ammalgam-dlex/market-underlying-tokens.json)


## Position token inventory

The official token controller interface defines six position types. Both Ethereum archive providers agree on all 54 distinct position token addresses returned by those six getters across the nine markets. Sourcify has individual source records for 48 tokens. The remaining six are the positions of the ninth market, and each returned HTTP 404 in the source registry. Their independent runtime and compiler mapping remains open.

[Official token controller interface](https://github.com/Ammalgam-Protocol/deployments/blob/677102870206be7bf1da3d50cd74f7c202c5e6fc/interfaces/tokens/ITokenController.sol) · [Pinned position tokens](../../../drafts/ammalgam-dlex/market-position-tokens.json) · [Position token source registry](../../../drafts/ammalgam-dlex/position-token-source-index.json)

## Wrapped Pendle siUSD market identity

Both archive providers resolve the wrapper `0x6D3732801144aa45306e696a1452984223188a42` to the market token named `PLP Staked infiniFi USD 7JAN2027`. The Pendle market also reports SY, PT, and YT tokens named for Staked infiniFi USD. This identifies Ammalgam market `0xaDD04b093a713DfE292Db95333F9cDAb1FF92c42` as the wrapped Pendle siUSD/USDC market at the catalog block. The incident-block implementation and function review attribution remain open.

[Two-provider Pendle market identity](../../../drafts/ammalgam-dlex/pendle-market-identity.json) · [Market asset inventory](../../../drafts/ammalgam-dlex/market-asset-inventory.json)

## December 16 implementation history

Two Ethereum archive providers agree that the same siUSD/USDC market and beacon were present at both ends of the reported incident date, December 16 UTC. The beacon pointed to a verified `AmmalgamPair` implementation at the start of that day. Two beacon upgrades then installed the verified `PairFrozen` and `PairBlockedAllBorrow` implementations. The original December 16 implementation differs from the one pinned in the November catalog snapshot. The date and upgrade history narrow the incident-era code candidates. A primary incident timestamp and an exact reviewed-source match remain open.

[Two-provider implementation history](../../../drafts/ammalgam-dlex/december-16-implementation-history.json)


## Position-token compiler checks

Two archive providers agree on all 54 pinned position-token runtimes. Forty-eight match their individual Sourcify runtime records. The 48 source records group into four compiler input source sets. Checksum-pinned Solidity 0.8.34 builds of those four sets reproduce the ABI recorded for every member.

Routescan provides verified compiler input for the other six contracts. Recompiling each of them reproduces its reported ABI and the executable runtime outside Solidity’s compiler-declared immutable slots. The separate metadata trailers differ by 32 bytes for each contract. Those six are recorded with that comparison and their exact pinned runtime digests.

The position-token ABI inventory covers 2,349 callable entries across the 54 addresses. These counts describe the ABI inventory. The defining-source report bindings and Explorer release checks are still open.

[Two-provider runtime evidence](../../../drafts/ammalgam-dlex/position-token-runtime-evidence.json) · [Compiler checks for 48 Sourcify records](../../../drafts/ammalgam-dlex/position-abi-compiler-checks.json) · [Compiler checks for six Routescan records](../../../drafts/ammalgam-dlex/fallback-compiler-checks.json)

## Compiler and monitor administration verification

The checksum-pinned compilers reproduce 65 callable ABI entries across seven core route and administration addresses. These include a representative of the nine byte-identical market proxy runtimes, the pair beacon, the hook registry, both pinned implementations, the monitor proxy and its dedicated ProxyAdmin. Two Ethereum archive providers return the same pinned runtimes. The monitor’s EIP-1967 admin slot identifies the exact ProxyAdmin address, and its runtime matches the source registry.

The compiler receipts complement the existing factory, peripheral and 54 position-token receipts. Function-level audit checks remain open. The published Cantina announcement defines core scope, but the reviewed repository and identified revision are unavailable publicly.

[Core route compiler verification](../../../drafts/ammalgam-dlex/core-route-compiler-verification.json) · [Pinned monitor admin](../../../drafts/ammalgam-dlex/monitor-admin-route.json) · [Published review scope](../../../drafts/ammalgam-dlex/competition-scope.json)

## OpenZeppelin deployment-source comparison

The published OpenZeppelin v5.0 audit names UpgradeableBeacon, ProxyAdmin and TransparentUpgradeableProxy in scope at commit `8fff875589443c607ac4ef2d201a6d8bec5a43c8`. Each deployed defining file differs from the named reviewed file after comments and whitespace are removed. Separate upstream release comparisons match the deployed beacon and admin files to v5.0.0 and the deployed transparent proxy file to v5.1.0. One exact source may occur in multiple releases. The comparisons cover the three named dependency definitions.

[Deployed package comparisons](../../../drafts/ammalgam-dlex/proxy-package-versions.json) · [Report scope and reviewed-source comparisons](../../../drafts/ammalgam-dlex/proxy-reviewed-source-comparisons.json)
