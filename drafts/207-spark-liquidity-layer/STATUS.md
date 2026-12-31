# #207 Spark Liquidity Layer on Ethereum

Draft for Ethereum mainnet block 26,392,435. [DefiLlama](https://defillama.com/protocol/spark-liquidity-layer) tracks the Liquidity Layer separately from SparkLend and Spark Savings.

The [official Ethereum registry](https://github.com/sparkdotfi/spark-address-registry/blob/494f592c4522ec6571164416a1f1828f345b1a58/src/Ethereum.sol) identifies the ALM deployments, the SLL PAU, the segregated SPUSDC and SPUSDT deployments, and shared facets. Historical runtime and selector routing are needed to determine which deployments and facets were active at the pinned block.

The [ALM controller repository](https://github.com/sparkdotfi/spark-alm-controller/tree/9c7dffe3c1171428684bc63cbbfb17e23b8a7bf3/audits) holds versioned public reports. The Diamond PAU components have separate source and scope. Full deployment reconciliation, reviewed revisions, file-level bindings, all four status checks, and independent review are open.
