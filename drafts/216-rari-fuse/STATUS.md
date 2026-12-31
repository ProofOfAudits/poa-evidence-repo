# #216 Rari Fuse on Ethereum

Ethereum block 26,392,435. The [official deployment list](https://github.com/Rari-Capital/fuse-contracts/blob/3513b139568a1f406486eece9731f21108097c32/DEPLOYED.md) identifies Fuse's directory, core and oracle contracts. The [DefiLlama adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/d519d9368b1af62486988346fe7754835d671149/projects/rari/index.js) lists Fuse alongside separate Rari products. This draft covers the Fuse product.

## Pinned deployments and callables

Tenderly and Alchemy agreed on all 205 directory records and the corresponding market lists for 796 distinct markets. The [inventory](pinned-inventory.json) records 1,246 addresses with corroborated bytecode. That includes 11 implementation targets first identified through pool and market getters, 186 additional dependency targets found through [rate-model and oracle reads](dependency-getter-reads.json), and two more oracle implementations. External references in the official deployment document still need scope reconciliation.

Both providers corroborated the runtime bytes for [161 oracle clones](proxy-routes.json). The exact EIP-1167 runtime pattern identifies their two targets. The [source groups](source-groups.json) record verified artifacts for both targets. An independent reviewer reproduced representative bytecode reads for both clone runtime patterns and both target contracts.

The [compiler inventory](callable-declarations.json) maps 944 named signatures across 42 verified runtime groups to defining files and source spans. The ABI union across deployed addresses contains 65,747 candidate named entries. The [proxy route evidence](proxy-routes.json) includes 1,162 confirmed targets, 1,144 with verified target ABI evidence. The [getter review](direct-getter-routes.json) identifies 1,852 overlapping proxy and implementation signatures that the proxy handles through direct public-storage getters.

The remaining 18 confirmed routes point to the same unverified [Comptroller implementation](unresolved-comptroller-comparisons.json). Etherscan and Sourcify provided no verified source for that implementation. Its runtime differs from both checked Comptroller templates even after excluding their recognized compiler metadata. Other dependency paths and source groups still need reconciliation.

## Audit scope

Rari's [official security documentation](https://github.com/Rari-Capital/docs-info/blob/8f54e87b2cb02f41633b1a063da8f0394d15b00c/src/security/README.md) links the [Quantstamp Fuse audit](https://certificate.quantstamp.com/full/fuse-contracts.pdf). The June 1, 2021 report has SHA-256 `5d07bf33cdd306d8f31b0de0c3a0886ffb540ddffe2354c0be09ba402952266a`. All six initial and final GitHub revisions cited on physical page 1 resolve. Physical page 2 limits the re-audit to changes directly related to findings in the initial report.

The [callable audit evidence](callable-audit-evidence.json) compares defining declarations to the available reviewed revisions and records explicit file locators. Ten report-named declaration groups differ from an initial revision, covering 314 signatures across runtime groups. Final status assignment still requires the applicable fix re-audit scope and all relevant reports.

## Release checks

The independent re-review confirmed the additional 186 dependencies and the oracle clone routes. Release approval remains withheld pending complete source and scope evidence, an integrated website status export and four successful target checks. The 65 checker fixture tests passed. The production export currently has no Fuse or dForce Lending rows to submit to the four protocol checks.
