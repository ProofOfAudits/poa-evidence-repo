# #62 Across V3 (Ethereum mainnet)

Pinned block **26,392,435**, hash `0xb91f33be3eab6abc885f2ef8adfb404f72a328fb053c4a68180b635415222a54`.

The [draft scope index](data/drafts/62/scope/README.md) preserves 42,088 classified rows, including 40,632 rows across 5,079 factory instances. 5,673 rows link to quoted report scope. The earlier [checkpoint](data/drafts/62/checkpoint.json) records the first 1,437 individually classified rows and their evidence-file digests.

## Official deployment coverage

The [Across contracts README](https://github.com/across-protocol/contracts/blob/d0725ea001ca119a529065c22134298ec353941c/README.md#deployed-contract-versions) identifies the [broadcast deployment list](https://github.com/across-protocol/contracts/blob/d0725ea001ca119a529065c22134298ec353941c/broadcast/deployed-addresses.json). The [coverage receipt](data/drafts/62/deployments/official-mainnet.json) reconciles all 61 Ethereum broadcast entries, 42 [legacy entries](https://github.com/across-protocol/contracts/blob/d0725ea001ca119a529065c22134298ec353941c/deployments/legacy-addresses.json), and 39 [Hardhat artifacts](https://github.com/across-protocol/contracts/tree/d0725ea001ca119a529065c22134298ec353941c/deployments/mainnet) at commit `d0725ea001ca119a529065c22134298ec353941c`. These lists contain 77 distinct Ethereum addresses, 75 of which have callable rows in the existing draft.

MEV Blocker and Blast agreed on live pinned runtime for two official SpokePoolPeriphery addresses missing from that draft inventory, broadcast `0x97ccdbea4632140639ad5ea9b944aa034eb15fd4` and legacy `0x767e4c20f521a829de4ffc40c25176676878147f`. Both are listed as open coverage in the receipt. The separate screened periphery `0x4e9ef0a5fe749079dd11e68aad5d75fccfaaf9af` had no pinned runtime and is excluded for that reason. The live Hardhat deployment at `0x89415a82d909a7238d69094c3dd1dcc1acbda85c` is already in the draft.

The receipt also records supplemental routed addresses, including fixed proxy targets and Safe components, 31 cross-checked HubPool adapter routes, 16 cross-checked LP-token routes and the factory instance inventory. Deployment coverage, direct source verification for the factory proxy class, phase-specific review and independent approval remain release gates.
