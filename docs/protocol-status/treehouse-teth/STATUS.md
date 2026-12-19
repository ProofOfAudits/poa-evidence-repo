# Treehouse tETH on Ethereum

This release carries the Treehouse build from [PR #58](https://github.com/ProofOfAudits/poa-evidence-repo/pull/58) as a standalone catalog entry. It uses the [Treehouse address registry](https://docs.treehouse.finance/protocol/tasset/key-addresses) and dependency getters for the mainnet token, router, vault, strategy contracts, redemption, timelock and tETH CCIP pool.

The original paired capture at block 26,392,435 covers 18 source-verified deployments and 318 callable entries. A fresh capture at block 26666262 confirmed all 18 runtime hashes, the token proxy's implementation and all 13 dependency reads. The third-party Curve Vyper pool, other chains and independently operated vaults remain outside this release.

| Audit status | Rows passing |
| --- | ---: |
| Same code | 154 |
| Earlier version | 36 |
| Code not confirmed | 50 |
| No report found | 78 |

All four checkers reported zero failures and zero unavailable rows. The status checks use the existing OpenZeppelin version-line rules for this protocol and the attached checker patch identifies that selection.

Trail of Bits explicitly names TAsset in its manual review. The compared public snapshot contains the reviewed fixes and a separate NavHelper change, which receives no credit from that snapshot. Sigma Prime names a distinct private primary revision, so StrategyExecutor stays code not confirmed. WatchPug names TreehouseRedemptionV3 and PathPausable in its findings, and their cited private revision remains unavailable for comparison. Independent Codex review checked these corrections, the report digests and the source comparisons.
