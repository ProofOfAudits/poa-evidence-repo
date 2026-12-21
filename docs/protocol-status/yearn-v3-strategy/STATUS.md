# Yearn V3 shared TokenizedStrategy on Ethereum

Yearn’s current registry identifies six shared implementations. The original v3.0.0 release tag identifies the seventh. Two Ethereum providers agreed on each pinned runtime, implementation and beacon slot, and the result of `apiVersion()`. Sourcify supplied verified source for each implementation.

| Version | Address | Callable rows | Strongest audit status |
|---|---|---:|---|
| 3.0.0 | `0xAE69a93945133c00B9985D9361A1cd882d107622` | 61 | Audited earlier version, code changed |
| 3.0.1 | `0xDFC8cD9F2f2d306b7C0d109F005DF661E14f4ff2` | 66 | Audited earlier version, code changed |
| 3.0.2 | `0xBB51273D6c746910C7C06fe718f30c936170feD0` | 61 | Audited, same code |
| 3.0.3 | `0x254A93feff3BEeF9cA004E913bB5443754e8aB19` | 64 | Audited, same code |
| 3.0.4 | `0xD377919FA87120584B21279a491F82D5265A139c` | 64 | Audited earlier version, code changed |
| 3.1.0 | `0x310f5Db015E9d6E542fd41bd4542640790791e76` | 68 | Audited earlier version, code changed |
| 3.1.1 | `0x3110D1Eec90f0651C18e75AD37711A8777342504` | 68 | Audited earlier version, code changed |

[Current Yearn registry](https://docs.yearn.fi/developers/addresses/v3-contracts/) · [Historical v3.0.0 address](https://github.com/yearn/tokenized-strategy/blob/0bd2a0a81805719bf0c1d4f3574d1b2753f8b0e7/src/BaseTokenizedStrategy.sol#L86) · [Pinned Ethereum reads](../../../data/catalog/pinned-state-yearn-v3-strategy-2026-12-20.json)

## Audit scope

Statemind’s final reviewed strategy revision `b2ad48b34ef762778e4a49c8942a9910612c9cf9` matches the v3.0.2 defining contract. Cecuro’s reviewed Yearn Vaults tree at `104a2b233bc6d43ba40720d68355b04d2dc31795` explicitly scopes `lib/tokenized-strategy/src/TokenizedStrategy.sol`. Its Git submodule points to child `6e12ce08584b49c7560227e94810d2f0e3dec8b2`, which matches defining code at v3.0.3.

ChainSecurity’s initial reviewed version and yAudit’s 2023 beta review establish earlier defining-file scope for the releases. The separate June 2026 yAudit report scopes `src/TokenizedStrategy.sol` at `5de1a435899a83bec1502da513c908c75abc95b2`, an ancestor of v3.1.0 with changed deployed defining source. Its report leaves the final commit field blank. Individual strategies built on the shared implementation have their own deployment and source scope.

[Versioned source comparisons and audit citations](../../../data/supplements/full-version-yearn-v3-strategy.v1.json)
