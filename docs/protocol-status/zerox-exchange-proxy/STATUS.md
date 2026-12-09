# #68 0x Exchange Proxy (`zerox-exchange-proxy`)

Ethereum mainnet block 26,392,435 (hash `0xb91f33be…2a54`). Catalog build `data/catalog/zerox-exchange-proxy-92ce48c2598ed1bd.json`:
82 contracts, 512 callables, **0 unchecked** by the website's `explorerSummaries()`.

| Status | Callables |
| --- | ---: |
| Audited, same code | 91 |
| Audited earlier version, code changed | 100 |
| Audit found, code not confirmed | 33 |
| No report found yet | 288 |
| Not checked | 0 |

Exchange Proxy surface (proxy + routed features, 110 of the 512): same code 11, earlier version 15, not confirmed 23, no report 61.
The draft's 118 rows minus the 8 Multiplex rows (see open items).

## Official deployment list

[0x `packages/contract-addresses/addresses.json` at `652d4226`](https://github.com/0xProject/protocol/blob/652d4226229c97895ae9350bbf276370ebb38c5e/packages/contract-addresses/addresses.json)
(sha256 `9139d1f3…8713`), 19 Ethereum addresses.

| Entry | Address | In build |
| --- | --- | --- |
| exchangeProxy | 0xdef1c0de…25eff | included (ZeroEx + 17 verified features routed by `getFunctionImplementation`) |
| exchangeProxyGovernor | 0x618f9c67…ff6e | included (`owner()` of proxy, deployer, allowance target) |
| exchangeProxyTransformerDeployer | 0x39dce47a…50bb | included |
| exchangeProxyFlashWallet | 0x22f9dcf4…8c18 | included |
| exchangeProxyLiquidityProviderSandbox | 0x407b4128…3f5a | included |
| transformers.* (5) | 0xb2bc06a4, 0xea500d07, 0x8146cbbe, 0x2fd08c1f, 0x818a4a85 | included, with all 33 deployer nonces (all have code) |
| stakingProxy | 0xa26e80e7…a777 | included (immutable of NativeOrders and FeeCollectorController) + implementation 0xc46e213c |
| zrxVault | 0xba7f8b5f…5eaf | included: constant of the staking implementation, `getZrxVault()` returns it |
| zeroExGovernor | 0x7d345542…1392 | included (`owner()` of staking proxy and ZrxVault) |
| erc20BridgeProxy | 0x8ed95d17…20db0 | notIncluded: no v4 runtime embeds it, no pinned getter returns it; reachable only via the v3 Exchange registry (owner decision: stop at v3) |
| staking | 0x2a17c35f…03f3 | notIncluded: superseded, `stakingContract()` = 0xc46e |
| erc20BridgeSampler | 0xd8c38704…5e61 | notIncluded: off-chain sampler, not routed |
| zrxTreasury | 0x0bb18100…1101 | notIncluded: not referenced by included code |
| zrxToken | 0xe41d2489…f498 | notIncluded (flagged): token product; solc 0.4.11 gives no compact AST for the pipeline |
| etherToken | WETH9 | notIncluded: external (external-scope WETH9) |

Also included as fixed dependencies: AllowanceTarget 0xf740b67d, FeeCollectorController 0x795e7d41, v3 ERC20Proxy 0x95e6f482
(`zrxAssetProxy()` of the vault), and 20 verified bridge adapters (`bridgeAdapter()` of each FillQuoteTransformer).
The full `notIncluded` list with evidence is in `scripts/catalog-sources/zerox-exchange-proxy.json`.

## Evidence

`data/supplements/full-version-zerox-exchange-proxy.v1.json` (7 reports, 64 bindings, 42 credit rulings) and
`full-version-zerox-exchange-proxy-audit-search.v1.json` (27 searches). Reports: Consensys Diligence Exchange v4
(475b608), ABDK MetaTransaction v1.0 (code with fixes 6e926af), ABDK NFT orders v1.0 (branch only, no commit),
Ourovoros governance (bcbfbfa/3574ea5), Consensys v3 Staking (b8e01d7), Consensys v3 Exchange (file SHA-1s),
Trail of Bits v3 (abd479dc/d21f978d), Consensys v2 (a05b14e4). Each reviewed file was fetched at its commit and compared.

The 7 flagged no-report rows (ZeroEx.sol x3, MetaTransactionsFeature.sol at 0x1f01 x3, TransformERC20Feature.sol at
0x0f52 x1) were re-searched: Consensys v4 and Ourovoros name those files, but every reviewed commit postdates the
deployment and the file differs, so the reports reviewed later versions. They stay **No report found yet** (README
"Protocol later version"). `check_no_report.py` will flag them until `zerox-exchange-proxy` is added to
`PROTOCOL_LATER_VERSION_PROTOCOLS` in veersec `tnlib.py`.

## Checks

`npm run manifest`, `npm run check`, `npm run verify` pass (67 builds). Site check: `not-checked` = 0.

## Open

1. MultiplexFeature 0xc8c10815… (8 routed selectors): no verified source on Sourcify or Blockscout. Not submitted (not approved).
2. BridgeAdapter 0x250f7e62… (FillQuoteTransformer nonce 31): no verified source.
3. Four website status checks and the second reviewer: Kiro. The later-version allow-list entry is needed (above).
4. Review the scope decisions: v3 Exchange chain and ZRX token left out.
