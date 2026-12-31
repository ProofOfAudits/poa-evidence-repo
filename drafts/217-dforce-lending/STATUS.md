# #217 dForce Lending on Ethereum

Ethereum block 26,392,435. The [official Ethereum deployment table](https://github.com/dforce-network/LendingContractsV2/blob/55da73310d196849213da2e2357572afdb6d663a/DeployedAddresses.md) and [DefiLlama dForce adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/d519d9368b1af62486988346fe7754835d671149/projects/dforce/index.js) identify the lending controllers, markets and address references.

## Pinned deployments and callables

Tenderly and Alchemy agreed on the named controllers' `getAlliTokens()` results, all 62 listed [implementation routes](proxy-routes.json), and runtime at 132 of 137 addresses in the [inventory](pinned-inventory.json). Both providers returned empty runtime for the other five. This includes 14 newly found interest-rate, oracle and rewards addresses with [getter evidence](dependency-getter-reads.json). Underlying assets, price feeds and administrator references still need final scope decisions.

The [source groups](source-groups.json) cover 122 addresses. The [compiler inventory](callable-declarations.json) maps 1,686 named signatures across 57 groups to defining declarations and source spans. Across deployed addresses, the own and implementation ABI union contains 5,687 candidate named entries. Of those, 5,663 have a declaration mapping. The remaining verified group uses compiler build `0.5.11+commit.c082d0b4`, which did not resolve to a digest-pinned Linux compiler. Caller-dependent transparent-proxy routing remains open.

## Audit scope

The [ConsenSys Diligence report](https://github.com/dforce-network/documents/blob/fff82401800ac116fe644b54b8550a5a2128a77c/audit_report/Lending/dForceLending-Audit-Report-Consensys-Mar-2021.pdf) has SHA-256 `0ac3ecec8481c8a450fc9f6bb871e5dd34fdd794dc819276d206f1848fd9d680`. It prints full reviewed revision `419c2a1e00a74a0590a2e05a959a7c053de4181c`, which GitHub could not resolve in LendingContractsV2. The report expressly excludes the pricing oracle implementation on physical page 1 and lists file checksums in Appendix 1.

The [file comparisons](report-file-comparisons.json) compare deployed source bytes with the checksums printed in the appendix. The [callable evidence](callable-audit-evidence.json) connects 184 signatures across runtime groups to seven defining-file entries whose source bytes produce an exact report checksum match. That supports file-level provenance for these entries. Unmatched checksums require separate scope and version work, including the other published audits.

The [Trail of Bits report](https://github.com/dforce-network/documents/blob/fff82401800ac116fe644b54b8550a5a2128a77c/audit_report/Lending/dForceLending-Audit-Report-TrailofBits-Mar-2021.pdf) identifies version `419c2a1` on physical page 6 and has SHA-256 `54bc62b21f9e96b7be742ab28d75d613d3d05b36e4ccb9c3d2b03bddff08c268`. Independent review reproduced both report hashes and checked the official table addresses.

## Release checks

Independent release approval remains withheld. The four status checkers have no integrated target status export. The 65 checker fixture tests passed.
