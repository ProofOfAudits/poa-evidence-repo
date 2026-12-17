# Ethereum protocols 81–85

This batch covers five distinct deployments at Ethereum block 26,392,435. The baseline is release `ae7fa0a6` with 80 protocols and 98,968 callable entries. The linked mainnet lists and the code reached from them define each product boundary.

| Slot | Product | Official deployment list | Mainnet contracts |
|---|---|---|---|
| 81 | Sablier Flow v3.0 | [SDK broadcast](https://github.com/sablier-labs/sdk/blob/a50297525394a41e0d261c6bbae5db179b42412d/deployments/flow/v3.0/broadcasts/mainnet.json) | Flow, NFT descriptor and shared comptroller proxy and implementation |
| 82 | 1inch Aqua | [Ethereum registry](https://github.com/1inch/aqua/blob/86abe30fa39f757a98fd0f917524035626ebf6f8/deployments.md#ethereum-1) | Aqua registry and SwapVM router |
| 83 | Splits V1 | [Mainnet network file](https://github.com/0xSplits/splits-contracts/blob/5b4ddf53861cadfef528fc027780d88bd0df7d6e/networks/mainnet.json) | SplitMain, SplitWallet and the wallet clone class |
| 84 | Calibur v1.1.0 | [Deployment addresses](https://github.com/Uniswap/calibur/blob/3f16977e8846256ffce234e99f27d8a47c8e772e/README.md#deployment-addresses) | CaliburEntry, the EIP-7702 delegation target |
| 85 | ERC-4337 EntryPoint v0.7 | [Release dated 2024-02-22](https://github.com/eth-infinitism/account-abstraction/releases/tag/v0.7.0) | EntryPoint and its SenderCreator |

## Results

The [function inventory](functions.csv) lists all 200 signatures, their status, source location and links to the supporting evidence. The two versions of EntryPoint have separate mainnet addresses. This batch adds v0.7 alongside the existing v0.8. Sablier Flow and Sablier Lockup are also separate products.

| Product | Contracts or classes | Callable | Same code | Earlier version | Code unconfirmed | No report found yet | Unchecked |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sablier Flow v3.0 | 4 | 97 | 93 | 1 | 0 | 3 | 0 |
| 1inch Aqua and SwapVM | 2 | 25 | 17 | 7 | 0 | 1 | 0 |
| Splits V1 | 3 | 24 | 0 | 0 | 24 | 0 | 0 |
| Calibur v1.1.0 | 1 | 34 | 3 | 31 | 0 | 0 | 0 |
| ERC-4337 EntryPoint v0.7 | 2 | 20 | 20 | 0 | 0 | 0 | 0 |
| **Total** | **12** | **200** | **133** | **39** | **24** | **4** | **0** |

## Address reconciliation

All Ethereum addresses listed for these versions are included. Runtime reads from dRPC and MEV Blocker agree at block 26,392,435. Nine builds use Sourcify, two use Blockscout full verification and one class uses the runtime emitted by the verified SplitMain factory. No other networks are included.

| Deployment | Mainnet address | Basis | Callable |
|---|---|---|---:|
| SablierFlow | `0x844344cd871b28221d725ece9630e8bde4e3a181` | SDK v3.0 broadcast | 61 |
| FlowNFTDescriptor | `0x24be13897ee1f83367661b6ba616a72523fc55c9` | Flow `nftDescriptor()` | 1 |
| ERC1967Proxy | `0x0000008abbff7a84a2fe09f9a9b74d3bc2072399` | Flow `comptroller()` | 1 |
| SablierComptroller | `0xfc50d0e77fa046fcd0661e78c808732943b62256` | EIP-1967 implementation slot at the proxy | 34 |
| AquaRouter | `0x1111113ccf1426a8e30e2bff5e005d929bf6a90a` | Ethereum registry | 12 |
| AquaSwapVMRouter | `0x111111338c5091e8440b67b168bae16a668ac0de` | Ethereum registry and router `AQUA()` lookup | 13 |
| SplitMain | `0x2ed6c4b5da6378c7897ac67ba9e43102feb694ee` | Mainnet network file | 20 |
| SplitWallet | `0xd94c0ce4f8eefa4ebf44bf6665688edeef213b33` | Mainnet file and `walletImplementation()` | 3 |
| SplitWallet proxy | `0xf8843981e7846945960f53243ca2fd42a579f719` | One representative of 4,394 clones | 1 |
| CaliburEntry | `0x000000005c84f8fd50b21cac312528a64437030e` | Mainnet deployment at `249cac5` | 34 |
| EntryPoint | `0x0000000071727de22e5e9d8baf0edac6f37da032` | v0.7.0 release | 19 |
| SenderCreator | `0xefc2c1444ebcc4db75e7613d20c6a62ff67a167c` | EntryPoint CREATE nonce 1 and embedded immutable | 1 |

### Sablier Flow

The controller proxy and its implementation are both included. Tokens supplied by users and the external price feed are separate products. The Cantina review explicitly covers its follow-up monorepo revision on page 4. The fallback in OpenZeppelin’s `Proxy.sol` differs from the reviewed revision. For the three inherited `UUPSUpgradeable.sol` entries, the controller uses `openzeppelin-contracts-upgradeable`. The v5.6 release audit names a file with the same basename in `openzeppelin-contracts`. The [search record](../../../data/supplements/full-version-sablierflow-audit-search.v1.json) lists the reports checked.

### 1inch Aqua

Both official Ethereum addresses are included. External applications, strategies and tokens vary by user. The reviewed Aqua and SwapVM revisions, 1inch mixins and library comparisons are recorded separately. Six inherited `Ownable.sol` functions and one `EIP712.sol` function differ from the reviewed sources. No checked report names the inherited `EthReceiver.sol` in scope. The [search record](../../../data/supplements/full-version-aqua-audit-search.v1.json) includes 13 Aqua and SwapVM reports across two releases.

### Splits V1

The [wallet inventory and paired responses](../../../data/catalog/pinned-state-splitsv1-wallets-2026-12-17.json) cover all 4,394 distinct `CreateSplit(address)` event addresses. MEV Blocker supplied the logs in windows of up to 10,000 blocks from factory deployment at 14,206,768 through 26,392,435. MEV Blocker and Tenderly each returned the same 93 bytes for every wallet. The [wallet verifier](../../../scripts/catalog-splits-wallets.mjs) reconstructs the runtime from the factory’s `Clones.sol` assembly and the pinned wallet implementation.

Each wallet emits `ReceiveETH` directly on empty calldata. The catalog counts that path once as `receive()` on the proxy class. The three nonempty calls delegate to the shared SplitWallet implementation and are counted there. SplitMain has its own separate receive handler.

Macro page 4 identifies reviewed commit `eb909d91fb4b5b94123e36f0b927b9997c67653a`. That revision could not be obtained from either the linked repository or the public successor. The printed SHA-256 values for `SplitWallet.sol` (`a942d6c8…`) and `Clones.sol` (`a9c796d7…`) match the factory sources. The printed `SplitMain.sol` digest (`c265420e…`) differs from the deployed source (`892f00d6…`). The reviewed tree is unavailable, so all 24 entries remain unconfirmed.

### Calibur

This release covers the EIP-7702 delegation target. User accounts, example hooks, the independent EntryPoint and the [ERC20ETH adapter](https://github.com/Uniswap/erc20-eth) at `0x00000000e20e49e6dcee6e8283a0c090578f0fb9` are outside Calibur’s deployment list. The reviewed `MinimalDelegation.sol` became `Calibur.sol` in `cb46279dc4ebf179e528b27d318326c3fdd3386a`. Only `ERC7821.sol` and Solady’s `Receiver.sol` match. Seven other defining files differ.

### ERC-4337 EntryPoint v0.7

The release lists EntryPoint. Its constructor creates SenderCreator. The nonce-derived address also appears in the pinned runtime. User accounts, paymasters and user-selected factories are independent deployments. The release moves simulation methods off-chain. All four defining files match the reviewed revision.

## Audit sources

The [supplements](../../../data/supplements/) store complete commit IDs, page numbers, scope quotes and deployed file digests under `full-version-<id>.v1.json`. The [role table](commit-roles.json) records extracted revisions. Five [quoted overrides](commit-role-overrides.json) identify reviewed revisions. Remediation references alone receive no credit.

| Report | Document SHA-256 | Review revisions |
|---|---|---|
| [Cantina · Sablier EVM Monorepo Security Review](https://raw.githubusercontent.com/sablier-labs/audits/930e5b6051212663031983be64753f24a72fe029/flow/v3.0/20260318_cantina.pdf) | `323f70c476332c5fa346d0f0c2f9fd4c19370aef2aabffd81e71a304bd6b5842` | `7c9d5d4b`, `f9c14e2f` |
| [OpenZeppelin · Contracts 5.0 Release](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits/2023-10-v5.0.pdf) | `681c82a5473517130c616b5868e42217c05c79f976327153c25d2f72cd4e639e` | `8fff8755`, `b027c354` |
| [OpenZeppelin · OpenZeppelin Contracts Release v5.1 Audit](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits/2024-10-v5.1.pdf) | `b616df34851b6cc9b8d241a2ea4d5d7744bf94d009466a73eb90ddfd9eb5d26a` | `aba9ff61` |
| [OpenZeppelin · 1inch Aqua and SwapVM MVP v1.0 Audit](https://raw.githubusercontent.com/1inch/1inch-audits/5ae3c633ac190c3bfb6ce0693206890673b3a02b/Aqua%20and%20SwapVM%20v1/Aqua_SwapVM_v1_OpenZeppelin.pdf) | `2f7153859c88cbb050a1f86c022f488d32370311910ed11c1b4d4e74fd8c81d7` | `89cedfa6`, `38e5f8de`, `af53fc31`, `f6631a0b`, `81ad207e`, `b2daef83` |
| [MixBytes · 1inch Aqua & Swap-VM Security Audit Report](https://raw.githubusercontent.com/1inch/1inch-audits/5ae3c633ac190c3bfb6ce0693206890673b3a02b/Aqua%20and%20SwapVM%20v1/Aqua_SwapVM_v1_Mixbytes.pdf) | `fc0fc9045eca9b40c51b96a4f41921257c1bc7f47dbc76572f26c342a0107409` | `29043f22` |
| [Macro · 0xSplits A-1 Security Audit](https://raw.githubusercontent.com/0xSplits/splits-contracts/5b4ddf53861cadfef528fc027780d88bd0df7d6e/audit/0xSplits_A-1.pdf) | `a758d19dacbe2d0448024299c9d721f483e208841a45035156dbbe712a52cc45` | `eb909d91` |
| [OpenZeppelin · Uniswap Calibur Audit](https://raw.githubusercontent.com/Uniswap/calibur/3f16977e8846256ffce234e99f27d8a47c8e772e/audits/OpenZeppelin_audit.pdf) | `cd7df671572afb962f48aa873008148ad14137d61b60de0886fb7965aefcc7be` | `732a20a8` |
| [Spearbit · Coinbase Solady Security Review](https://raw.githubusercontent.com/Vectorized/solady/017c8fcfb811e944408787e1b983f545039630da/audits/cantina-spearbit-coinbase-solady-report.pdf) | `ab563d85b6a29ef5c4af2a0c6e1c9dcf92ff904e66eca4204e8c1a6edd3779af` | `4c895b96` |
| [Cantina · Minimal Delegation Security Review](https://raw.githubusercontent.com/Uniswap/calibur/3f16977e8846256ffce234e99f27d8a47c8e772e/audits/Cantina_audit.pdf) | `89e79f3ef99ded01ae4526532b94278fcb8d36cf8876b3ac7f45ed4f46f961c8` | `732247c5` |
| [OpenZeppelin · Account Abstraction Audit](https://raw.githubusercontent.com/eth-infinitism/account-abstraction/1c6b669d0eea734e09a87e095ba15e076151718a/audits/ERC-4337%20Account%20Abstraction%20Incremental%20Audit%20Report%20Feb%2020%202024.pdf) | `95c17db9fde0c28bccf9c8bb4046de46805208d83aa4291e43041419f85ed194` | `9879c931`, `8086e7ba` |

## Selection and checks

The five products have public Ethereum deployment references, verified Solidity sources, pinned runtimes and reports identifying review revisions. DefiLlama’s 2026-12-17 snapshot showed $365,373 for Sablier Flow on Ethereum. The other four had no separate Ethereum TVL in that snapshot. TVL was used only for ranking.

Permit2 already appears in the catalog. The Gnosis Conditional Tokens report located during screening covered the accumulator. The MagicSpend deployment list did not establish Ethereum coverage. The 1inch aggregation router required a separate flattened-source review. Sablier Bob and EntryPoint v0.6 were left as alternatives. No paid Exa searches were run.

The site’s Part 2 export produced 99,168 entries. All 98,968 earlier function records matched the main export byte for byte. Their serialized array contents hash to `cba525e3cfd68e94975f56e5402f9e76fb608260cf797451edec3b30c7265c35`. All 80 prior index entries and 4,942 existing data files outside the shared catalog index and manifest are unchanged.

The four scoped checks passed for all 200 entries, with zero failures and zero unavailable rows. The positive evidence gate passed 23 file bindings. The role fixture passed all 34 cases. The [checker setup](CHECKS.md) explains the protocol registrations and how to reproduce the review.
