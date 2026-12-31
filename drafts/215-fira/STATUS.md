# Fira on Ethereum

The [official mainnet deployment registry](https://docs.fira.money/developers/deployment.md) and the [DefiLlama adapter and registry helper](https://github.com/DefiLlama/DefiLlama-Adapters/tree/master/projects/fira) identify 62 candidate addresses after the external-token table is excluded. The [address inventory](inventory-addresses.json) records the deployment and adapter roles.

At Ethereum block 26,392,435, two providers returned code for 60 addresses and empty code for two. The [runtime receipt](runtime-screen.json) contains 55 source-bundle byte matches and 900 direct ABI entries across them, including five proxy surfaces. The complete router facet routes, token-factory child inventories and delegated ABI entries require further binding.

Fira lists six reviews in its [audit index](https://docs.fira.money/security-and-risk/audits.md). The linked report attachments returned page-not-found responses in this check. A report original with a verifiable reviewed revision is required before file-level audit statuses can be assigned.

The [direct callable receipt](callables.json) records every callable ABI entry returned by source bundles that matched the pinned runtime across 55 addresses, for 900 address and callable pairs. Delegated and additional factory-created contract routes require separate proof.
