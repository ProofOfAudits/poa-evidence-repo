# Auric Network AUSC on Ethereum

The public AUSC listing links the Ethereum token. Sourcify's verified target is `AUSC.sol:AUSC`. Two Ethereum providers agree on the listed token's runtime at catalog block 26,392,435, and the runtime matches the verified source record.

[AUSC token listing](https://coinmarketcap.com/currencies/auric-network/) · [Pinned runtime evidence](../../../drafts/auric-network/runtime-verification.json)

The token runtime is verified. The official deployment record, incident-to-address linkage, audit search, and function-status checks remain open.

## December 18 deployment snapshot

Two Ethereum archive providers agree that the listed AUSC contract has the same runtime hash at the first and last Ethereum blocks of December 18 UTC, the date attributed to the AUSC incident. This hash matches the catalog snapshot and its verified `AUSC` source record. The project has yet to provide a deployment reference that ties the listed address to the incident. A primary audit scope remains open.

[December 18 deployment receipt](../../../drafts/auric-network/december-18-deployment.json) · [DefiLlama incident list](https://api.llama.fi/hacks)


## Quantstamp report and deployed token

Quantstamp’s published Auric Network report prints review revision `177b244` and links the full commit `177b24492cea8f76d07c374700abe4bf5c67f37a` in the project’s public source repository. The report names `AUSC.sol`. The deployed AUSC contract’s defining body differs after normalization from the reviewed file and from the four available commits that changed the project’s defining file. This establishes the named review scope and records the remaining deployed-version lineage gap.

The checksum-pinned Solidity 0.5.16 compiler reproduces all 37 callable ABI entries reported by Sourcify. Function-level scope assignment and the related deployment inventory are still open.

[Quantstamp audit](https://certificate.quantstamp.com/full/auric-network.pdf) · [Reviewed AUSC source](https://github.com/auricfinance/auric-finance/blob/177b24492cea8f76d07c374700abe4bf5c67f37a/contracts/AUSC.sol) · [Source comparison](../../../drafts/auric-network/quantstamp-source-comparison.json) · [Compiler check](../../../drafts/auric-network/abi-compiler-check.json)
