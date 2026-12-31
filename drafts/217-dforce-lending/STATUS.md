# #217 dForce Lending on Ethereum

Ethereum block 26,392,435. The [DefiLlama dForce adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/d519d9368b1af62486988346fe7754835d671149/projects/dforce/index.js) identifies the Ethereum controllers for the lending product. The [official audit repository](https://github.com/dforce-network/documents/tree/master/audit_report/Lending) lists the public lending reports.

Open checks include official deployment and market reconciliation, dependencies, source provenance, report scope, all four status checks, and independent review.

## Pinned inventory

The [official mainnet deployment table](https://github.com/dforce-network/LendingContractsV2/blob/55da73310d196849213da2e2357572afdb6d663a/DeployedAddresses.md) and both DefiLlama adapter controllers were checked, including the official general and stock controllers and historical table references. Tenderly and Alchemy agreed on the `getAlliTokens()` results and on runtime code at 118 of the 123 addresses listed in the [inventory](pinned-inventory.json). The remaining five had empty code at the pin. The inventory includes underlying assets, price feeds and administration addresses referenced by the deployment table. Final release inclusion requires classifying these references.

The [Sourcify groups](source-groups.json) provide ABI provenance for 109 addresses. The [proxy slot reads](proxy-routes.json) record 52 implementation routes confirmed by both providers and 10 with only one matching result so far. The union of ABI signatures per address contains 4,945 named function entries where runtime or confirmed delegate artifacts are available. Transparent-proxy administration and selector routing still require reconciliation.

## Report evidence

ConsenSys Diligence and Trail of Bits both cite the 2021 lending review at `419c2a1`. The ConsenSys Diligence report prints full revision `419c2a1e00a74a0590a2e05a959a7c053de4181c`, which the public LendingContractsV2 GitHub repository could not resolve. The report excludes the pricing oracle implementation on page 1 and gives file checksums in Appendix 1. The [original report](https://github.com/dforce-network/documents/blob/fff82401800ac116fe644b54b8550a5a2128a77c/audit_report/Lending/dForceLending-Audit-Report-Consensys-Mar-2021.pdf) has SHA-256 `0ac3ecec8481c8a450fc9f6bb871e5dd34fdd794dc819276d206f1848fd9d680`.

The [file comparisons](report-file-comparisons.json) contain 196 deployed bundle file occurrences compared with the checksums printed in the appendix. Ninety-three match exactly. The matches provide file-level evidence and still need binding to the functions they define. A file mismatch alone does not establish a status against the other held reports. The [Trail of Bits report](https://github.com/dforce-network/documents/blob/fff82401800ac116fe644b54b8550a5a2128a77c/audit_report/Lending/dForceLending-Audit-Report-TrailofBits-Mar-2021.pdf) identifies version `419c2a1` on page 6 and has SHA-256 `54bc62b21f9e96b7be742ab28d75d613d3d05b36e4ccb9c3d2b03bddff08c268`.

The draft has no release status assignments. The four website checks and independent review require a complete integrated catalog export.
