# #68 0x Exchange Proxy

Ethereum mainnet block 26,392,435.

The Exchange Proxy surface has 118 classified callables at this pin. The 115 routed rows are byte-for-byte identical to the prior checkpoint. Three native entries were appended. The draft remains open for deployment completeness, canonical catalog checks and independent review.

| Status | Callables |
| --- | ---: |
| Audited, same code | 0 |
| Audited earlier version, code changed | 15 |
| Audit found, code not confirmed | 42 |
| No report found yet | 61 |

The [callable inventory](data/drafts/68/callables.ndjson) and [checkpoint](data/drafts/68/checkpoint.json) contain all 118 rows. The [normalized scope index](data/drafts/68/scope/README.md) covers all 118 rows. It links 57 to quoted scope and 61 to report-search evidence, including the three native version-specific receipts.

## Native ZeroEx source and report scope

The exact runtime rebuild identifies three native entries in `ZeroEx.sol`. They are `fallback()` at line 49, `receive()` at line 64 and `getFunctionImplementation(bytes4)` at line 71. The deployed source equals the file at `548c30d6a036a61f8c455a92e6eb3929088a63ed`.

Consensys Diligence names `ZeroEx.sol` in Appendix 1 and gives the SHA-1 of the file at its December 2020 reviewed commit. Ourovoros names the same path in the governance report's Files In Scope table on pages 5–6, at the pre-audit commit on page 2. Each reviewed revision descends from the deployed source anchor and differs by six normalized statements. The two ABDK reports searched contain no defining-file scope hit. The version-specific ruling for all three native entries is **No report found yet**. See the [source and scope receipt](data/drafts/68/closure/native-source-and-scope.json) for the file hashes, exact quotes and ancestry.

## Pinned replay

MEV Blocker and Tenderly agreed on 176 queries per provider, including the block hash, 39 runtimes, 129 selector getter reads and six dispatch observations. The 320 registry update events reconcile to 116 nonzero selector entries. Of those, 115 reach callable bodies. The remaining ERC-165 registration routes to a facet with no matching selector or fallback. The [replay verification](data/drafts/68/closure/replay-verification.json) links the raw receipts and the [exclusion proof](data/drafts/68/closure/exclusions.json) records the exact compiled method identifiers.

## Official deployment coverage

The [0x Ethereum deployment registry](https://github.com/0xProject/protocol/blob/652d4226229c97895ae9350bbf276370ebb38c5e/packages/contract-addresses/addresses.json) is pinned to `652d4226229c97895ae9350bbf276370ebb38c5e` (November 15, 2023). MEV Blocker and Tenderly returned matching nonempty runtime at all 19 listed Ethereum addresses. Sourcify returned matching runtime for each. The [deployment coverage receipt](data/drafts/68/closure/official-deployment-coverage.json) records the source verification and status of each address. “Pending” means the address still needs inclusion and callable status evidence.

| Registry entry | Address | Inventory disposition |
| --- | --- | --- |
| `zrxToken` | `0xe41d2489571d322189246dafa5ebde1f4699f498` | ZRX token product. This registry entry is distinct from the Exchange Proxy surface and its fixed in-protocol call targets identified here. |
| `etherToken` | `0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2` | External WETH9 deployment used by the protocol. Recorded as a dependency boundary. |
| `zeroExGovernor` | `0x7d3455421bbc5ed534a83c88fd80387dc8271392` | Separate legacy governor address. The pinned Exchange Proxy owner is exchangeProxyGovernor. |
| `zrxVault` | `0xba7f8b5fb1b19c1211c5d49550fcd149177a5eaf` | Legacy ZRX staking custody contract. Its reachability through the in-scope staking dependency is still open. |
| `staking` | `0x2a17c35ff147b32f13f19f2e311446eeb02503f3` | The standalone legacy Staking address. The pinned staking proxy uses a different implementation, recorded below. |
| `stakingProxy` | `0xa26e80e7dea86279c6d778d702cc413e6cffa777` | Live in-protocol dependency. Native Orders fee collection names this staking proxy, and the pinned getter resolves its implementation. |
| `erc20BridgeProxy` | `0x8ed95d1746bf1e4dab58d8ed4724f1ef95b20db0` | Legacy v3 ERC-20 bridge asset proxy. The v4 transformer and bridge-adapter dependency closure remains open. |
| `erc20BridgeSampler` | `0xd8c38704c9937ea3312de29f824b4ad3450a5e61` | Separate quote-sampling contract. It has no route in the pinned Exchange Proxy registry. |
| `exchangeProxyGovernor` | `0x618f9c67ce7bf1a50afa1e7e0238422601b0ff6e` | The pinned owner() route returns this governor address. Its own callable inventory needs status evidence. |
| `exchangeProxy` | `0xdef1c0ded9bec7f1a1670819833240f027b25eff` | 118 classified native and selector-routed callables are in ../callables.ndjson. |
| `exchangeProxyTransformerDeployer` | `0x39dce47a67ad34344eab877eae3ef1fa2a1d50bb` | The pinned getTransformerDeployer() route returns this deployer. Its own callable inventory needs status evidence. |
| `exchangeProxyFlashWallet` | `0x22f9dcf4647084d6c31b2765f6910cd85c178c18` | The pinned getTransformWallet() route returns this wallet. Its own callable inventory needs status evidence. |
| `exchangeProxyLiquidityProviderSandbox` | `0x407b4128e9ecad8769b2332312a9f655cb9f5f3a` | A pinned routed facet embeds and calls this sandbox. Its own callable inventory needs status evidence. |
| `zrxTreasury` | `0x0bb1810061c2f5b2088054ee184e6c79e1591101` | Separate treasury deployment. The Exchange Proxy registry and owner getter do not route to it. |
| `transformers.wethTransformer` | `0xb2bc06a4efb20fc6553a69dbfa49b7be938034a7` | Official Exchange Proxy transformer. Exchange Proxy uses a configured wallet and nonce-derived transformer addresses. This receipt verifies deployment and source. Per-address dispatch and callable scope need reconciliation. |
| `transformers.payTakerTransformer` | `0xea500d073652336a58846ada15c25f2c6d2d241f` | Official Exchange Proxy transformer. Exchange Proxy uses a configured wallet and nonce-derived transformer addresses. This receipt verifies deployment and source. Per-address dispatch and callable scope need reconciliation. |
| `transformers.affiliateFeeTransformer` | `0x8146cbbe327364b13d0699f2ced39c637f92501a` | Official Exchange Proxy transformer. Exchange Proxy uses a configured wallet and nonce-derived transformer addresses. This receipt verifies deployment and source. Per-address dispatch and callable scope need reconciliation. |
| `transformers.fillQuoteTransformer` | `0x2fd08c1f9fc8406c1d7e3a799a13883a7e7949f0` | Official Exchange Proxy transformer. Exchange Proxy uses a configured wallet and nonce-derived transformer addresses. This receipt verifies deployment and source. Per-address dispatch and callable scope need reconciliation. |
| `transformers.positiveSlippageFeeTransformer` | `0x818a4a855bfeb16c305cb65e8d4fb239a308bc48` | Official Exchange Proxy transformer. Exchange Proxy uses a configured wallet and nonce-derived transformer addresses. This receipt verifies deployment and source. Per-address dispatch and callable scope need reconciliation. |

The [March 2023 registry](https://github.com/0xProject/protocol/blob/6e926af41cd93ebd8686163f5ac34759b4ff1446/packages/contract-addresses/addresses.json) lists `0xd8e10b0689d0b2f28136777635caa4abd2bb9f04` for FillQuoteTransformer. The current registry lists `0x2fd08c1f9fc8406c1d7e3a799a13883a7e7949f0`. Both have matching pinned runtime and source. The older transformer remains a reachability question.

The [fixed dependency receipt](data/drafts/68/closure/fixed-dependency-receipt.json.gz) also resolves the allowance target `0xf740b67da229f2f10bcbd38a7979992fcc71b8eb`, fee collector controller `0x795e7d412dd832f094291108fdf0298cb65bdab2` and staking implementation `0xc46e213cc97653a8ac24b005bc7e20badacb91b8`. These in-protocol dependencies need callable classification. The [0x fee collector documentation](https://github.com/0xProject/protocol/blob/2c8e51e36ccbafa39f7c9003f4087710665acb02/docs/architecture/fee_collectors.rst) describes per-pool CREATE2 deployments. Their enumeration and the transformer dispatch closure remain pending.

## Verification and release blockers

The [validation receipt](data/drafts/68/closure/validation.json) reconciles all 118 normalized evidence pointers, preserves the 115 previous rows in both inventories, and records the website checker results. The local catalog generator independently produced the same 118 address, signature and selector tuples. The draft's baseline catalog verifier passed for 55 builds. In an isolated overlay on current `main`, the verifier passed for 61 builds and 50,631 previously published callables with identical tracked evidence files.

The website's later-version checker allow-list still omits 0x Exchange Proxy. A diagnostic using the released checker and four held 0x reports flagged the three native rows and four preserved routed rows. The source receipts establish the version-specific rulings. The four canonical status checks still require a complete canonical export and reconciliation. The Multiplex facet has an exact independent rebuild, while Sourcify has no match and Blockscout returns bytecode without verified source. The dependency inventory and independent release review are also open.
