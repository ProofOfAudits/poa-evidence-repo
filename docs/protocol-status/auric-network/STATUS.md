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

## Official deployment list and pinned routes

Auric's published migration configuration identifies the same AUSC token address. Two Ethereum providers agree on runtime presence and hashes for 32 distinct nonzero addresses from the configuration and the token's pinned routes. The token's `gov()` points to the listed TimeLock. Its `rebaser()` points to a second verified Rebaser address alongside the original listed deployment. Three allocation labels point to matching Escrow runtimes. The configured controller address has no code at the snapshot. The Uniswap pair and the farm input assets are dependencies rather than Auric implementations.

The inventory now distinguishes the token, project contracts, configured input assets, and addresses without runtime. The current catalog candidate includes only the token. The first-party companion contracts and the report bindings still need to be integrated.

[Official migration configuration](https://github.com/auricfinance/auric-finance/blob/06347dd7f7f703c9cdc003a8de200db9a6e81d3f/migrations/config.json) · [Pinned deployment inventory](../../../drafts/auric-network/official-deployment-inventory.json)

## Expanded contract and report comparison

The expanded configuration includes 15 deployed Auric contracts and 288 callable entries at the catalog block. It includes the token, both rebasers, governance, and companion contracts reached through pinned reads. All 15 compiler ABIs match the source registry. The Explorer structural verifier passed with the new configuration. Two archive providers agree on 54 configured contract getter reads. Following the newly identified companions found no further source-verified first-party contract. The configured farm inputs and the Chainlink and wrapped Ether routes are outside the Auric-owned implementation set.

The reviewed checkout matches 25 file fingerprints printed in the Quantstamp report. The compiler comparison matches the Escrow, Rewarder and Rebaser definitions after source normalization, among others. It also records differences in the deployed AUSC, TimeLock and GovernorAlpha definitions and in some dependencies. A matching definition in the report's file inventory is a source comparison. The report scope and version ruling still need to be bound to each defining source for the function-status gates.

[Expanded configuration](../../../drafts/auric-network/expanded-catalog-source.json) · [Compiler verification](../../../drafts/auric-network/expanded-compiler-verification.json) · [Pinned companion routes](../../../drafts/auric-network/companion-contract-routes.json) · [Quantstamp report comparison](../../../drafts/auric-network/quantstamp-expanded-comparison.json)

## Candidate audit bindings

The evidence validator accepts 28 candidate defining-source bindings to 12 files fingerprinted in the Quantstamp report. They correspond to 254 callable entries. Of these, 148 defining-source comparisons match and 106 differ. The remaining 34 entries are defined in OpenZeppelin ERC20 and MinterRole dependencies outside these first-party bindings. The browser's function-status export and all four audit gates still need to be run. The candidate comparisons have no effect on the live Explorer.

[Report candidate](../../../drafts/auric-network/quantstamp-report-candidate.json) · [Candidate function bindings](../../../drafts/auric-network/quantstamp-candidate-bindings.json)

The local status export rendered the 148 matching first-party rows and left 34 OpenZeppelin dependency rows unchecked. The same-code release check rejected the Quantstamp commit classification on all 148 matching rows. The report prints the short revision in its source table, and the checker independently derives an ambiguous role from that text. The reviewed-role ruling and dependency coverage remain release blockers.

The 34 dependency rows now have a source-version comparison. All five OpenZeppelin definitions in both deployed SecondaryEscrowToken bundles match the checksum-pinned `@openzeppelin/contracts` 2.5.0 release after removing comments and whitespace. That package match establishes the dependency version. Matching audit scope for those definitions remains open.

[OpenZeppelin dependency version comparison](../../../drafts/auric-network/openzeppelin-dependency-comparison.json)

The older LevelK OpenZeppelin report names four of the five dependency files and references the 2.0.0 release candidate. This is an earlier-version audit lead. Exact version-specific coverage still requires a comparison to a revision the auditor says it reviewed.

[Historical OpenZeppelin report search](../../../drafts/auric-network/openzeppelin-historical-report-search.json)

## AUSC Ethereum release checks

The Explorer entry covers 15 first-party deployments and 288 callable entries from the official migration configuration and the pinned routes. All four audit-status checks passed with zero unchecked. All 288 show `Audit found, code not confirmed`.

Quantstamp fingerprints the defining files behind 254 rows. Its source table identifies a public revision, and the separate source comparisons are reproducible. The report does not establish that revision's review phase to the release checker's standard. The published scope uses the file citations and leaves deployed-code coverage unconfirmed.

The other 34 rows are defined by OpenZeppelin 2.5.0 contracts flattened into the two SecondaryEscrowToken bundles. Level K states source-wide scope for OpenZeppelin v2.0 at its identified commit. All five reviewed source files differ from the corresponding deployed definitions. The earlier-version check did not accept a direct finding or file-list binding to the flattened deployed file. The package-level scope is therefore recorded as inferred coverage.

The release preserves the previous 172 catalog entries. The public listing, official migration configuration and archive snapshots verify the AUSC deployment. Attribution to the reported December incident remains open.

[Function-status checks](audit-status-checks.json) · [Published scope bindings](../../../data/supplements/full-version-auric-network.v1.json) · [Level K source comparisons](../../../drafts/auric-network/levelk-source-comparisons.json)
