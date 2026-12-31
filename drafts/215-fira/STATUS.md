# Fira on Ethereum

The [official mainnet deployment registry](https://docs.fira.money/developers/deployment.md) and the [DefiLlama adapter and registry helper](https://github.com/DefiLlama/DefiLlama-Adapters/tree/master/projects/fira) identify 62 candidate addresses after the external-token table is excluded. The [address inventory](inventory-addresses.json) records the deployment and adapter roles.

At Ethereum block 26,392,435, two providers returned code for 60 addresses and empty code for two. The [runtime receipt](runtime-screen.json) contains 55 source-bundle byte matches and 900 direct ABI entries across them, including five proxy surfaces. The complete router facet routes, token-factory child inventories and delegated ABI entries require further binding.

Fira lists six reviews in its [audit index](https://docs.fira.money/security-and-risk/audits.md). The linked report attachments returned page-not-found responses in this check. A report original with a verifiable reviewed revision is required before file-level audit statuses can be assigned.

The [direct callable receipt](callables.json) records every callable ABI entry returned by source bundles that matched the pinned runtime across 55 addresses, for 900 address and callable pairs. Delegated and additional factory-created contract routes require separate proof.

Two providers agreed on [five proxy routes](fira-proxy-routes.json), including third-party component routes in the registry, and the resolved implementations match the verified runtime bundles. Those routes add **210 delegated callable pairs** in the inventory. For the Fira router, both providers returned the exact documented facet for [all 56 tested selectors](fira-selector-routes.json) across the eight verified facet ABIs. That adds 56 pairs at the router address. The captured inventory now records **1,166 direct and delegated callable pairs**. Factory children still require completeness checks.

The [router registration replay](fira-router-history.json) corroborates 54 historical selector registrations with two-provider receipts and reproduces their address mappings at the pin. The other two current selectors are the administrator routes initialized in the verified router constructor. No registered selector was outside the eight-facet selector inventory in the indexed history.
