# #207 Spark Liquidity Layer on Ethereum

Draft for Ethereum mainnet block 26,392,435. [DefiLlama](https://defillama.com/protocol/spark-liquidity-layer) tracks the Liquidity Layer separately from SparkLend and Spark Savings.

The [official Ethereum registry](https://github.com/sparkdotfi/spark-address-registry/blob/494f592c4522ec6571164416a1f1828f345b1a58/src/Ethereum.sol) identifies the ALM deployments, the SLL PAU, the segregated SPUSDC and SPUSDT deployments, and shared facets. Historical runtime and selector routing are needed to determine which deployments and facets were active at the pinned block.

The [ALM controller repository](https://github.com/sparkdotfi/spark-alm-controller/tree/9c7dffe3c1171428684bc63cbbfb17e23b8a7bf3/audits) holds versioned public reports. The Diamond PAU components have separate source and scope. Full deployment reconciliation, reviewed revisions, file-level bindings, all four status checks, and independent review are open.

The [pinned address inventory](pinned-address-inventory.json) records 24 candidates from the latest registry, one additional controller from the registry revision at the pinned block, and one controller beacon discovered onchain. Tenderly found deployed bytecode at 18 addresses and empty runtime at eight under the same block hash. Of the 18 deployed addresses, 15 do not appear as a contract or storage address in the indexed builds of `main` at `f3d7fe637e66f02fa3a64b131a43e90c6274ac1b`. Sourcify artifacts matched all 18 pinned runtimes and supplied 410 ABI signature entries.

The [controller reads](controller-route-reads.json) record 19 selector routes across two active SPUSDC PAU integrations. Tenderly's integration list agrees with its dispatch-table reads. A second provider did not confirm those reads. The [registry revision at the pinned block](https://github.com/sparkdotfi/spark-address-registry/blob/a26016637516fd4475cd846800835e30cc1027a2/src/Ethereum.sol) identifies the v1.10.0 controller. Earlier deployments and dynamically discovered dependencies still need reconciliation.

The [ALM source comparison](alm-source-comparison.json) ties the pinned `MainnetController.sol` to the official registry revision using the repository's normalized comparison. It differs from the two earlier revisions cited by the held reports. The [historical controller comparison](historical-alm-source-comparison.json) matches the v1.10.0 source at `984ec546fb2c98ed729ae91d2d73e97dedbf111f`, a revision identified as reviewed by Cantina. That historical address already appears in the indexed catalog. File scope, per-function bindings, and corroborating runtime reads remain open.

## Pinned callable attribution

A two-provider capture found code at 18 of 26 investigated addresses, including targets from the standard proxy slots. The [compiler declaration map](registry-callable-provenance.json) links 416 address-and-signature candidates to defining source. The [report links](callable-report-links.json) join 218 of those candidates to file comparisons and primary report scope by exact deployed source digest.

The deployment scope, custom routes, and audit coverage still require reconciliation. The website catalog and four status gates remain open. [Pinned runtime receipts](registry-runtime.json)

The [pinned PAU facet attribution](pinned-facet-attribution.json) corroborates the complete 19-selector dispatch list for the SpUSDC controller on both RPC providers. Each route links its external call selector and delegated selector to the compiled defining function and source digest. These routes require audit-file scope and status proof before website integration.
