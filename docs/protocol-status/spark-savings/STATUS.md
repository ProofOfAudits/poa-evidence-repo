# Spark Savings on Ethereum

[DefiLlama](https://defillama.com/protocol/spark-savings) reported 1,130,268,906 USD of Ethereum TVL in the ranking retrieved on 2026-12-27. The next higher Ethereum entries included centralized exchanges, already cataloged products or CCIP, which has an open review. DefiLlama's five Ethereum vaults match the [official Spark address registry](https://github.com/sparkdotfi/spark-address-registry/blob/494f592c4522ec6571164416a1f1828f345b1a58/src/Ethereum.sol). The registry also lists the two implementations and Savings Intents.

| Official registry entry | Address |
| --- | --- |
| `SPARK_VAULT_V2_IMPL` | `0x1b992302652A92611DCd5090D1Cb388C6377f455` |
| `SPARK_VAULT_V2_SPETH` | `0xfE6eb3b609a7C8352A241f7F3A21CEA4e9209B8f` |
| `SPARK_VAULT_V2_SPPYUSD` | `0x80128DbB9f07b93DDE62A6daeadb69ED14a7D354` |
| `SPARK_VAULT_V2_SPUSDC` | `0x28B3a8fb53B741A8Fd78c0fb9A6B2393d896a43d` |
| `SPARK_VAULT_V2_SPUSDT` | `0xe2e7a17dFf93280dec073C995595155283e3C372` |
| `SPARK_SAVINGS_INTENTS` | `0x592B7DB9906E6f8924C4D74c2A0aB86CE44fDDDf` |
| `SUSDC` | `0xBc65ad17c5C0a2A4D159fa5a503f4992c7B545FE` |
| `SUSDC_IMPL` | `0xf943Cb8D5f06f2bBF352878ebEF3Ec5C537A20bA` |

The catalog snapshot is Ethereum block 26,392,435.

## Deployment scope

The five vault entry addresses are ERC-1967 proxies. The four V2 vaults route to SparkVault v1.0.1. The V1 sUSDC proxy routes to UsdcVault. SavingsVaultIntents is a direct deployment. The two RPC providers agreed on the 26 pinned runtime and storage reads, and the results match the Solidity source preserved by Sourcify. Each listed address is represented in the catalog.

The Spark Diamond PAU facets and SPUSDC segregated PAU belong to separately registered allocator and agent deployments. SparkLend and Spark Liquidity Layer have their own catalog scope. The USDS PSM wrapper and Savings USDS are covered in the Sky catalog. The two providers independently confirmed the three V1 dependency getters in the [pinned dependency receipt](dependency-reads.json). The underlying assets are external dependencies.

## Report scope and code comparisons

| Defining source | Review evidence |
| --- | --- |
| `UsdcVault.sol` | ChainSecurity Spark Vaults report, PDF page 5, `490f4d5d3a99116e8f22dc1b3037b10b6cf6f782`. The deployed file is byte-identical. |
| `SparkVault.sol` | ChainSecurity Spark Vaults V2 v1.0.1 report, PDF page 5, `0a686ba2fcf874bc1542171a323779ba73ac2dc5`. The deployed file is byte-identical. |
| `SavingsVaultIntents.sol` | ChainSecurity Spark Savings Intents report, PDF page 5, `d9045fcaabfe162be5c7d7e4b062765b09a7f45a`. The deployed file is byte-identical. |
| `AccessControlEnumerable.sol` | OpenZeppelin Contracts 5.1 phase 1, PDF page 5, `aba9ff61ac6d610eab12b1528c6f22f98dbb4dd3`. The reviewed diff changes this file. The deployed file matches after normalization and removal of import differences. |
| `Proxy.sol`, `AccessControl.sol`, `UUPSUpgradeable.sol` | OpenZeppelin Contracts 5.0, PDF page 7. The deployed files differ from the cited reviewed versions. For UUPS, the report names the canonical source and the deployed source is the upgradeable-package adaptation. |
| `AccessControlUpgradeable.sol`, `AccessControlEnumerableUpgradeable.sol` | The checked Spark and OpenZeppelin reports do not identify these upgradeable definitions in scope. The record lists the checked reports and does not make a claim about uncollected reports. |

The scope supplement preserves report URLs, SHA-256 hashes, physical page numbers, quotes and source comparisons. The [reviewed revisions](reviewed-commits.json) record the three Spark commit roles.

## Catalog verification

| Catalog status | Callable entries |
| --- | ---: |
| Audited, same code | 116 |
| Audited earlier version, code changed | 17 |
| Audit found, code not confirmed | 0 |
| No report found yet | 10 |

All four status checks passed with zero unchecked entries. The site’s evidence exporter returned identical records for all 144,455 prior callables, including EntryPoint v0.9. The [verification receipt](release-checks.json) records the counts and export hashes. The [address overlap check](address-overlap-check.json) found no matching deployment addresses in the existing catalog or the checked open protocol PRs.

This release retains the report cover dates as report dates and leaves the publication dates unset where they were unverified. This also corrects the EntryPoint v0.9 candidate metadata. EntryPoint’s audit statuses are identical in the two exports.
