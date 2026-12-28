# Sablier Legacy v1.0 on Ethereum

The [pinned deployment registry](https://github.com/sablier-labs/docs/blob/36bde18f80071e307365601c7215c039f4ed3827/docs/guides/09-legacy/02-deployments.md) lists Sablier at `0xA4fc358455Febe425536fd1878bE67FfDBDEC59a` and Payroll at `0xbd6a40Bb904aEa5a49c59050B5395f7484A4203d`. The live Sablier getter adds its CTokenManager at `0x342a6596f50b4db7c3246c0f4efb1f06843d7405`. Payroll points to that Sablier deployment. Two Ethereum providers agreed on all 13 queries, including chain, block, runtime, slot and routing reads at block 26,392,435. The catalog includes the three matched direct deployments and each callable from their compiled ABIs and ASTs. Legacy v1.1 is separately cataloged. The independent GSN RelayHub and user-selected ERC-20 assets lie outside the v1.0 protocol deployment.

The [Quantstamp report](https://raw.githubusercontent.com/sablier-labs/audits/930e5b6051212663031983be64753f24a72fe029/legacy/20191125_quantstamp.pdf) identifies reviewed revision `fc54b0233e186232f6d724fa89d1cf7c1f45c688` on physical page 1 and names scoped file fingerprints on page 15. Its SHA-256 is `a337a159327197bad8510591f0e83c83d8b0bab14e6b72d20bdc4b080d3dfd48`. The deployed Sablier and Payroll defining bodies differ from the reviewed versions. CTokenManager and the named access and pause bodies match after normalization.

The [Level K OpenZeppelin v2.0 report](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/2b7bc6f0a0e919d94291716647d6df32204ed40e/audits/2018-10.pdf) has SHA-256 `77fd9b78c458eba19bde1f4bfa5a2a0437d65596b3365740860ab0071c2a4c03`. Its reviewed [direct library tree](https://github.com/OpenZeppelin/openzeppelin-contracts/tree/dac5bccf803696d9d98d269b8c27c7aac5fa1c5c) lacks the three GSN defining contracts and contains a direct ReentrancyGuard from the Solidity 0.4 line. The deployed ReentrancyGuard derives from Initializable and defines a callable initializer. The four upstream bodies match the published `@openzeppelin/contracts-ethereum-package@2.2.3` archive identified by the reviewed project’s lockfile (SHA-1 `a0bde5361a1c5a87297852c771c778dab2aa16f3`). The version-specific search found no report covering those bodies.

| Status | Callable entries |
| --- | ---: |
| Audited, same code | 19 |
| Audited earlier version, code changed | 28 |
| Audit found, code not confirmed | 0 |
| No report found yet | 7 |

All four checkers passed with zero failures and unavailable results. Every previous callable entry matched its baseline digest. Independent review checked the original reports, defining bodies and release receipts. See [release checks](release-checks.json), [source comparisons](source-comparisons.json) and the [address overlap check](address-overlap-check.json).
