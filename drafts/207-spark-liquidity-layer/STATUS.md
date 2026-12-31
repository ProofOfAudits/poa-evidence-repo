# #207 Spark Liquidity Layer on Ethereum

Draft for Ethereum mainnet block 26,392,435. [DefiLlama](https://defillama.com/protocol/spark-liquidity-layer) tracks the Liquidity Layer separately from SparkLend and Spark Savings.

The [official Ethereum registry](https://github.com/sparkdotfi/spark-address-registry/blob/494f592c4522ec6571164416a1f1828f345b1a58/src/Ethereum.sol) identifies the ALM deployments, the SLL PAU, the segregated SPUSDC and SPUSDT deployments, and shared facets. Historical runtime and selector routing are needed to determine which deployments and facets were active at the pinned block.

The [ALM controller repository](https://github.com/sparkdotfi/spark-alm-controller/tree/9c7dffe3c1171428684bc63cbbfb17e23b8a7bf3/audits) holds versioned public reports. The Diamond PAU components have separate source and scope. Full deployment reconciliation, reviewed revisions, file-level bindings, all four status checks, and independent review are open.

The [pinned address inventory](pinned-address-inventory.json) records 24 registry candidates and one controller beacon discovered onchain. Tenderly found deployed bytecode at 17 addresses and empty runtime at eight under the same block hash. Of the 17 live addresses, 15 do not appear as a contract or storage address in the indexed builds of `main` at `f3d7fe637e66f02fa3a64b131a43e90c6274ac1b`. Sourcify artifacts matched all 17 pinned runtimes and supplied 293 ABI signature entries.

The [controller reads](controller-route-reads.json) record 19 selector routes across two active SPUSDC PAU integrations. Tenderly's integration list agrees with its dispatch-table reads. A second provider did not confirm those reads. A historical deployment inventory is still needed to account for predecessors of registry addresses that have no code at the pin.

The [ALM source comparison](alm-source-comparison.json) ties the pinned `MainnetController.sol` to the official registry revision using the repository's normalized comparison. It differs from the two earlier revisions cited by the held reports. The report labels and differential scope matter when binding individual functions, and the comparison leaves that binding open.
