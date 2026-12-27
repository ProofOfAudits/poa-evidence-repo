# Sablier Legacy v1.1 on Ethereum

The [official Legacy v1.1 deployment list](https://docs.sablier.com/guides/legacy/deployments#legacy-v11) identifies one Ethereum mainnet contract, `Sablier.sol` at `0xCD18eAa163733Da39c232722cBC4E8940b1D8888`. Two Ethereum providers agreed on its Sourcify-matched runtime and empty EIP-1967 implementation and beacon slots at block 26,392,435. The separately listed v1.0 contracts and non-Ethereum deployments lie outside this version and chain scope.

The [Quantstamp report](https://raw.githubusercontent.com/sablier-labs/audits/930e5b6051212663031983be64753f24a72fe029/legacy/20191125_quantstamp.pdf) identifies reviewed revision `fc54b0233e186232f6d724fa89d1cf7c1f45c688` on page 1. Its page 15 fingerprint matches the raw reviewed `Sablier.sol` file. The deployed source differs from the reviewed file after normalization. Report SHA-256 is `a337a159327197bad8510591f0e83c83d8b0bab14e6b72d20bdc4b080d3dfd48`.

| Group | Callable entries |
| --- | ---: |
| Same code as reviewed | 0 |
| Audited earlier version, code changed | 7 |
| Audit found, code not confirmed | 0 |
| No report found yet | 0 |

The four status checkers recorded zero failures and zero unavailable results for this deployment. Comparison against the previous release preserved all 144,598 existing function rows. Independent review verified the report evidence, all seven classifications, and the released file digests. Exact receipts are in [release-checks.json](release-checks.json).
