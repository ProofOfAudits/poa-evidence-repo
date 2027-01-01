# #217 dForce Lending on Ethereum

Ethereum block 26,392,435. The [official Ethereum deployment table](https://github.com/dforce-network/LendingContractsV2/blob/55da73310d196849213da2e2357572afdb6d663a/DeployedAddresses.md) and [DefiLlama dForce adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/d519d9368b1af62486988346fe7754835d671149/projects/dforce/index.js) identify the lending controllers, markets and address references.

## Pinned deployments and callables

Tenderly and Alchemy agreed on the named controllers' `getAlliTokens()` results, all 66 listed [implementation routes](proxy-routes.json), and runtime at 136 of 141 addresses in the [inventory](pinned-inventory.json). Both providers returned empty runtime for the other five. The [transparent proxy evidence](transparent-proxy-routing.json) records the caller-dependent routing rules, five admin-only selectors per proxy, and both admin addresses. Four new implementation routes and one additional ProxyAdmin dependency are included. Underlying assets, price feeds and remaining administrator references still need final scope decisions.

The [source groups](source-groups.json) cover 126 addresses with verified ABIs. The [compiler inventory](callable-declarations.json) maps 1,789 named signatures and 24 fallback or receive entries across 62 groups to defining declarations and source spans. All 5,916 candidate named address/function entries from the own and implementation ABI union have a declaration mapping. The published JavaScript build of Solidity `0.5.11+commit.c082d0b4` reproduced the HBTCToken executable bytes after excluding compiler metadata and resolved its 24 declarations.

## Audit scope

The [ConsenSys Diligence report](https://github.com/dforce-network/documents/blob/fff82401800ac116fe644b54b8550a5a2128a77c/audit_report/Lending/dForceLending-Audit-Report-Consensys-Mar-2021.pdf) has SHA-256 `0ac3ecec8481c8a450fc9f6bb871e5dd34fdd794dc819276d206f1848fd9d680`. It prints full reviewed revision `419c2a1e00a74a0590a2e05a959a7c053de4181c`, which GitHub could not resolve in LendingContractsV2. The report expressly excludes the pricing oracle implementation on physical page 1 and lists file checksums in Appendix 1.

The [file comparisons](report-file-comparisons.json) compare deployed source bytes with the checksums printed in the appendix. The [callable evidence](callable-audit-evidence.json) connects 201 signatures across runtime groups to eight defining-file entries whose source bytes produce an exact report checksum match. These SHA-1 matches support file-level provenance. The website's same-code checker requires separate proof of the reviewed source or an accepted report fingerprint.

The [Trail of Bits report](https://github.com/dforce-network/documents/blob/fff82401800ac116fe644b54b8550a5a2128a77c/audit_report/Lending/dForceLending-Audit-Report-TrailofBits-Mar-2021.pdf) identifies version `419c2a1` on physical page 6 and has SHA-256 `54bc62b21f9e96b7be742ab28d75d613d3d05b36e4ccb9c3d2b03bddff08c268`. Independent review reproduced both report hashes and checked the official table addresses.

The [CertiK and Certora scope evidence](additional-audit-scope.json) links 572 and 285 signature records, respectively, to exact listed file paths or named contracts. The two sets can overlap. GitHub's commit API did not resolve the reports' revisions in the original repository, public V2 repository, or seven public candidates. The CertiK finding remediation revision is recorded separately from the initial listed revision.

## Release checks

Independent review reproduced the four new proxy routes, checked the ProxyAdmin and all seven transparent proxy source groups, and reproduced the HBTCToken executable bytes and all 24 declarations. It also checked both additional reports' hashes and scope locators. It withheld release approval pending complete dependency scope, callable audit evidence, and the integrated website export. The 65 checker fixture tests passed. The targeted exporter emitted zero rows for either protocol, so the four status checks established no target coverage. The full exporter hit JavaScript's string-size limit.

The [fixed-rate model website preview](fixed-rate-website-status-preview.json) exports 13 callables from one verified deployment. Nine passed as **Audit found, code not confirmed**, using the ConsenSys appendix file scope and the unavailable GitHub review revision. Four inherited entries remain unchecked. All four checker commands ran on the preview; only the code-unconfirmed checker had applicable dForce rows. Complete catalog coverage remains open.
