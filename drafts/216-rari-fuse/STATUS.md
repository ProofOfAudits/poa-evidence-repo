# #216 Rari Fuse on Ethereum

Ethereum block 26,392,435. The [official deployment list](https://github.com/Rari-Capital/fuse-contracts/blob/3513b139568a1f406486eece9731f21108097c32/DEPLOYED.md) identifies Fuse's directory, core and oracle contracts. The [DefiLlama adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/d519d9368b1af62486988346fe7754835d671149/projects/rari/index.js) lists Fuse alongside separate Rari products. This draft covers the Fuse product.

## Pinned deployments and callables

Tenderly and Alchemy agreed on all 205 directory records and the corresponding market lists for 796 distinct markets. The [inventory](pinned-inventory.json) records 1,246 addresses with corroborated bytecode. That includes 11 implementation targets first identified through pool and market getters, 186 additional dependency targets found through [rate-model and oracle reads](dependency-getter-reads.json), and two more oracle implementations. External references in the official deployment document still need scope reconciliation.

Both providers corroborated the runtime bytes for [161 oracle clones](proxy-routes.json). The exact EIP-1167 runtime pattern identifies their two targets. The [source groups](source-groups.json) record verified artifacts for both targets. An independent reviewer reproduced representative bytecode reads for both clone runtime patterns and both target contracts.

The [compiler inventory](callable-declarations.json) maps 932 named signatures and 12 fallback or receive entries across 42 verified runtime groups to defining files and source spans. The ABI union across deployed addresses contains 65,747 candidate named entries. The [proxy route evidence](proxy-routes.json) includes 1,162 confirmed targets, 1,144 with verified target ABI evidence. The [getter review](direct-getter-routes.json) identifies 1,852 overlapping proxy and implementation signatures that the proxy handles through direct public-storage getters.

The remaining 18 confirmed routes point to [Comptroller `0xd13457c3532d00b1e581596c191c2b5e215e3b9b`](comptroller-source-recovery.json). Tenderly and Alchemy corroborated its creation on December 10, 2025, the 24,209-byte runtime, and two transactions that upgraded all 18 pools from verified Comptroller `0xe16db319d9da7ce40b666dd2e365a4b8b3c18217`. The runtime metadata identifies Solidity 0.5.16. Public verification services and Swarm gateways yielded no source or compiler inputs. The 52 successful builds of GitHub candidates and verified source templates yielded no runtime match after removing compiler metadata. Other dependency paths and source groups still need reconciliation.

## Audit scope

Rari's [official security documentation](https://github.com/Rari-Capital/docs-info/blob/8f54e87b2cb02f41633b1a063da8f0394d15b00c/src/security/README.md) links the [Quantstamp Fuse audit](https://certificate.quantstamp.com/full/fuse-contracts.pdf). The June 1, 2021 report has SHA-256 `5d07bf33cdd306d8f31b0de0c3a0886ffb540ddffe2354c0be09ba402952266a`. All six initial and final GitHub revisions cited on physical page 1 resolve. Physical page 2 limits the re-audit to changes directly related to findings in the initial report.

The [callable audit evidence](callable-audit-evidence.json) compares defining declarations to the available reviewed revisions and records explicit file locators. Ten report-named declaration groups differ from an initial revision, covering 314 signatures across runtime groups. Final status assignment still requires the applicable fix re-audit scope and all relevant reports.

## Release checks

Independent review corroborated the 18 upgrades and the replacement contract's deployment. It withheld release approval pending verified source for that implementation, final evidence for each callable, and four successful website checks. The 65 checker fixture tests passed. A targeted run of the website exporter produced zero Fuse and dForce Lending rows. The four checkers evaluated zero target functions. The same-code checker also lacked the baseline reports for its expected-role checks. The full exporter hit JavaScript's string-size limit.

The [replacement Comptroller registry recheck](comptroller-registry-recheck.json) corroborates its creation transaction and deployer. Sourcify and Routescan did not provide verified source, and the Blockscout endpoint returned HTTP 403. The replacement deployment still lacks exact source attribution.
