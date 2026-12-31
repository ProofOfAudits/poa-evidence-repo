# Set Protocol on Ethereum

The [DefiLlama and GitHub references](registry-references.json) identify the Set V1 custody anchor and Set V2 Controller. At block 26,392,435, the [two-provider registry reads](deployment-discovery.json) enumerate 773 Set V2 tokens, 18 enabled modules, one factory and four resources. The reads also inspect each returned SetToken's enabled modules. The [deduplicated inventory](inventory-addresses.json) contains 799 addresses. Full V1, historical controller-registration and dependency coverage remain open.

The [runtime screen](runtime-screen.json) confirms deployed code at all 799 addresses. [Verified source-bundle ABIs](callables.json) supply 23,376 callable entries across 475 deployments. The [identical-runtime family receipts](runtime-families.json) support 15,500 additional direct entries at 310 addresses, for **38,876 total**. The other 14 deployed addresses lack a matched source-backed ABI.

The [OpenZeppelin audit receipt](report-source-comparisons.json) records the auditor's stated scope and its replacement reviewed commit. The report warns that its cited GitHub repository was private at the time, and the reviewed tree could not be retrieved. Comparisons against the public repository snapshot are separate. Full audit classification and the release checks remain open.
