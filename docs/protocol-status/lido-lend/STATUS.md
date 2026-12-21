# Lido Lend on Ethereum

DefiLlama’s Lido Lend listing measures the Lido Lend core on Ethereum. This build covers **45 deployed contracts and 729 callable entries** at finalized block **26,674,033** (`0x01819d2732651b73d8694a76578c0c1fca5575992d177d1425c6c82546c5415b`). This protocol has its own snapshot because the first market was activated after the catalog’s default block. [DefiLlama](https://defillama.com/protocol/lido-lend) · [Lido deployment registry](https://docs.lido.fi/lend/deployed-contracts/)

## Deployment evidence

The census includes the Lido Lend core, all implementation templates and factory-created proxies, the interest-rate router and applied configuration, market oracles, the Circuit Breaker, Bundler and adapters, exit books, and the Easy Track factories. The contract list includes the publicly deployed Exit Book factory that Lido documents as unused at screening.

The core emitted one `CreateMarket` event, for WETH against wstETH. The factory emitted four `MarketComponentsDeployed` events. The other three sets of contracts already had live code, with no corresponding core market activation at the snapshot. The factory census starts at the earliest core deployment block and ends at the pinned block. The adapter, wrapper, controller and oracle routes close the inventory beyond the published launch registry. Shared Lido DAO governance contracts and external collateral, loan assets and Centrifuge vaults are dependencies. [Market events](market-events.json) · [Paired getter reads](getter-receipts.json)

Blast and dRPC agreed on 212 release capture reads, including runtime identities and all 16 proxy implementation slots. The release retains the source bundle and compiler-derived ABI for every contract. Implementation callables shared by multiple proxies are indexed once and linked to every verified route.

The local compiler matches the executable runtime for LidoLendApplyIrmConfig and LidoLendPreseeder outside compiler-identified immutable ranges. Their Solidity CBOR trailers differ only in the 32-byte IPFS digest. MixBytes independently confirmed the constructor immutables and recorded the same metadata difference for its deployed Easy Track set. These two source proofs are marked partial to express that difference.

| Contract | Ethereum address | Role | Callables | Source |
| --- | --- | --- | ---: | --- |
| LidoLend core (proxy) → LidoLend | `0x026a770badc7126c7252ef8d407e5b9c56147491` | proxy surface | 9 | [Public-source rebuild](https://etherscan.io/address/0x026a770badc7126c7252Ef8d407E5b9C56147491#code) |
| AdaptiveCurveConfig | `0x6076f89f5cd68c526c73ea1f730d9ce8f05301a6` | direct contract | 8 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x6076f89f5cd68c526c73ea1f730d9ce8f05301a6) |
| AdaptiveCurveIrm | `0xf6f1565f4fd3d29e6bdab86764a50bcde381422f` | direct contract | 10 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0xf6f1565f4fd3d29e6bdab86764a50bcde381422f) |
| Bundler3 | `0x0056b888e90a1b783311351b54b782de5de61e87` | direct contract | 4 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x0056b888e90a1b783311351b54b782de5de61e87) |
| CentrifugeNavOracle | `0x6ed805776e1efeb1faea628802e87a20610c0bf1` | implementation | 38 | [Public-source rebuild](https://etherscan.io/address/0x6eD805776E1efeb1FaEa628802E87a20610c0bf1#code) |
| CentrifugeNavOracle | `0x5870d6c9735117c58fac24c1f825780e95d6cbc1` | implementation | 38 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x5870d6c9735117c58fac24c1f825780e95d6cbc1) |
| CentrifugeNavOracle | `0x1d9fafc4cee4758fc61a7e8ac1fce12d96ed1325` | implementation | 38 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x1d9fafc4cee4758fc61a7e8ac1fce12d96ed1325) |
| OssifiableProxy → CentrifugeNavOracle | `0xed8c2ecb35353a7ada106afe827b42ee2e67ae08` | proxy surface | 9 | [Public-source rebuild](https://etherscan.io/address/0xED8C2eCb35353A7Ada106AFE827b42eE2e67aE08#code) |
| OssifiableProxy → CentrifugeNavOracle | `0xdb1d4efb37462ba50610708c13f0d0c8b27be228` | proxy surface | 9 | [Public-source rebuild](https://etherscan.io/address/0xdB1D4eFB37462BA50610708c13F0d0c8b27BE228#code) |
| OssifiableProxy → CentrifugeNavOracle | `0x9c9468e6b9a6d2b2e30f2080b2fd2a03ee0224de` | proxy surface | 9 | [Public-source rebuild](https://etherscan.io/address/0x9c9468e6b9a6d2b2e30f2080B2FD2a03ee0224De#code) |
| CircuitBreaker | `0xd0a81a130a303237d338a0b5835edcb011ab3afd` | direct contract | 17 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0xd0a81a130a303237d338a0b5835edcb011ab3afd) |
| Erc4626ExitBook | `0x0d2580e4c9b20507edfaefc7777d760f12ad55d4` | direct contract | 39 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x0d2580e4c9b20507edfaefc7777d760f12ad55d4) |
| EthereumGeneralAdapter1 | `0x0c6151f0205a6edf143b42c4f7b4e97a8f099260` | direct contract | 30 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x0c6151f0205a6edf143b42c4f7b4e97a8f099260) |
| GuardianSignals (implementation) | `0x66afc8bb3ab2f01127fddeb05425bad77923091f` | implementation | 44 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x66afc8bb3ab2f01127fddeb05425bad77923091f) |
| GuardianSignals (proxy) → GuardianSignals | `0xc8a8cbbf4c55980f85332fd8470df0fc52d690ac` | proxy surface | 9 | [Public-source rebuild](https://etherscan.io/address/0xc8a8CBBF4c55980F85332fD8470DF0fC52d690aC#code) |
| OssifiableProxy → GuardianSignals | `0x2b3288bf649437302e1235890ff7c731991c65c1` | proxy surface | 9 | [Public-source rebuild](https://etherscan.io/address/0x2B3288bf649437302E1235890FF7c731991C65c1#code) |
| IrmConfigFactory | `0xe7ce129eb67970c4d71e1456ad50f84b43c35496` | direct contract | 4 | [Public-source rebuild](https://etherscan.io/address/0xE7ce129Eb67970C4d71e1456ad50f84B43C35496#code) |
| IrmRouter (implementation) | `0x683ea34c29658fb6cdecc92eb4b4e7f766979868` | implementation | 11 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x683ea34c29658fb6cdecc92eb4b4e7f766979868) |
| IrmRouter (proxy) → IrmRouter | `0x81b7cc9523b30429110282d90db2fa90ff443d91` | proxy surface | 9 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x81b7cc9523b30429110282d90db2fa90ff443d91) |
| LidoLend core (implementation) | `0xa40bd2281f54a2d3845f9535b74d2abd946e1911` | implementation | 32 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0xa40bd2281f54a2d3845f9535b74d2abd946e1911) |
| LidoLendActivateMarket | `0x17bb2a2b5983d29392a5d31d627d4c8b13383fe6` | direct contract | 11 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x17bb2a2b5983d29392a5d31d627d4c8b13383fe6) |
| LidoLendApplyIrmConfig | `0x5795e73c0c2007ced7d65ce4fc21c0c09f14c668` | direct contract | 6 | [Rebuilt, IPFS digest differs](https://etherscan.io/address/0x5795E73C0c2007ceD7D65cE4FC21c0C09F14C668#code) |
| LidoLendCircuitBreakerActions | `0x4e89cc970f0dbae2f8c38c083d5d345b4f9e76b8` | direct contract | 7 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x4e89cc970f0dbae2f8c38c083d5d345b4f9e76b8) |
| LidoLendERC4626 (implementation) | `0x8549736900bf3e643d7660e6dfdd09b0fba2e286` | implementation | 34 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x8549736900bf3e643d7660e6dfdd09b0fba2e286) |
| OssifiableProxy → LidoLendERC4626 | `0xce96ebdb6e9e3fd431db7b31d6bbfa610e25f779` | proxy surface | 9 | [Public-source rebuild](https://etherscan.io/address/0xce96Ebdb6e9E3Fd431Db7b31d6bBFa610E25F779#code) |
| OssifiableProxy → LidoLendERC4626 | `0x2ac85b92953925d69161424afc7ae1662180c1eb` | proxy surface | 9 | [Public-source rebuild](https://etherscan.io/address/0x2AC85B92953925d69161424AFC7AE1662180C1EB#code) |
| OssifiableProxy → LidoLendERC4626 | `0x2c0d8c1f458a70b082b80d9492e0b0dec8c0eec5` | proxy surface | 9 | [Public-source rebuild](https://etherscan.io/address/0x2c0D8c1F458a70B082B80d9492E0b0Dec8C0EEC5#code) |
| LidoLendERC4626 (proxy) → LidoLendERC4626 | `0xd8765fa896be3d30a49b9a7d95453e34e2c7a056` | proxy surface | 9 | [Public-source rebuild](https://etherscan.io/address/0xd8765FA896be3D30A49B9a7d95453E34E2c7A056#code) |
| LidoLendExitBookActions (not used yet) | `0xa30b212c3657fa745feae4b48b7eb0a8f429c604` | direct contract | 7 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0xa30b212c3657fa745feae4b48b7eb0a8f429c604) |
| LidoLendGuardianActions | `0x9fe41afb2114bf9430d7f9b1fb65f0a4b9def779` | direct contract | 11 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x9fe41afb2114bf9430d7f9b1fb65f0a4b9def779) |
| LidoLendMarketController (implementation) | `0x69136ab2be05194c0b2773f6e2cb944bceb1d6b8` | implementation | 49 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x69136ab2be05194c0b2773f6e2cb944bceb1d6b8) |
| LidoLendMarketController (proxy) → LidoLendMarketController | `0xcf1b266d320ca9c0d4e13ef2c46465962f040e88` | proxy surface | 9 | [Public-source rebuild](https://etherscan.io/address/0xCF1B266d320CA9c0d4e13eF2C46465962F040e88#code) |
| OssifiableProxy → LidoLendMarketController | `0x706ecbe79e2d49db621a67a094333d92482f8985` | proxy surface | 9 | [Public-source rebuild](https://etherscan.io/address/0x706Ecbe79e2d49db621a67A094333d92482f8985#code) |
| OssifiableProxy → LidoLendMarketController | `0x6577afc377b17605cd4574cfe92078f5b498ae97` | proxy surface | 9 | [Public-source rebuild](https://etherscan.io/address/0x6577Afc377b17605CD4574CFe92078F5b498ae97#code) |
| OssifiableProxy → LidoLendMarketController | `0x3c9a997bf18a53c2b56f1481886cc9fbce2ac041` | proxy surface | 9 | [Public-source rebuild](https://etherscan.io/address/0x3C9A997bF18A53C2b56F1481886cc9FBCE2AC041#code) |
| LidoLendMarketFactory | `0xbe1c1eabda3ed8a93d3ce3246cf4eef8111c76c7` | direct contract | 17 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0xbe1c1eabda3ed8a93d3ce3246cf4eef8111c76c7) |
| LidoLendMarketManagerActions | `0x9d75eae321976e85e472847afd21246f1f87dc43` | direct contract | 11 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x9d75eae321976e85e472847afd21246f1f87dc43) |
| LidoLendOwner | `0x85378a1073e8f338e11a97e090e47e2f0fdd3d5a` | direct contract | 31 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x85378a1073e8f338e11a97e090e47e2f0fdd3d5a) |
| LidoLendPreseeder | `0x3f107d1fbca49f425321cb27f6ef5cbb94a72c41` | direct contract | 15 | [Rebuilt, IPFS digest differs](https://etherscan.io/address/0x3F107d1fbCA49F425321Cb27f6Ef5CbB94a72c41#code) |
| LidoLendRiskStewardActions | `0x7276ce5f92911216d41c7b0a9c3575de873763e9` | direct contract | 5 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x7276ce5f92911216d41c7b0a9c3575de873763e9) |
| LidoLendVaultAdapter | `0xb1a64663b5390ecf1a582df7e19d0a6753d1b84a` | direct contract | 5 | [Public-source rebuild](https://etherscan.io/address/0xb1A64663B5390Ecf1a582df7e19d0a6753d1B84A#code) |
| MorphoExitBook | `0xad28efa8f2ef56a68b0eb6836f4ae1d2d6459ecd` | direct contract | 40 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0xad28efa8f2ef56a68b0eb6836f4ae1d2d6459ecd) |
| RiskStewardDashboard | `0xc3c241bc213ef3ba16234a7c689999209ce515d7` | direct contract | 21 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0xc3c241bc213ef3ba16234a7c689999209ce515d7) |
| WstEthRateOracle (implementation) | `0xea67847d37069bf385983c6f58e59dd6011a59a0` | implementation | 2 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0xea67847d37069bf385983c6f58e59dd6011a59a0) |
| WstEthRateOracle (proxy) → WstEthRateOracle | `0x20a078f9940dc05c46de4153d1bcbd54d2b5b151` | proxy surface | 9 | [Public-source rebuild](https://etherscan.io/address/0x20a078F9940dC05C46De4153D1bCbd54D2b5b151#code) |

## Audit scope

The Cyfrin report identifies the exact 53 reviewed source files by digest. The three named public revisions reproduce all 53 file digests and the report’s aggregate digest. The commit-role receipts preserve the auditor’s statement about those public revisions. The supplementary deployment report separately confirms bytecode identity for its named deployments. The older standalone Circuit Breaker reports identify a different deployment address, and the file credit here uses the matching reviewed source at the cited re-audit revision. The OpenZeppelin Bundler report explicitly examined a later revision and GitHub records the Bundler source rename. [Cyfrin deployment verification](https://github.com/lidofinance/audits/blob/d63a8f858f927b227a184055feb42ea447d5a972/lend/2026-11-16-cyfrin-lido-lend-deployment-verification.pdf) · [Reviewed file digests](reviewed-file-checksums.json) · [Commit-role receipts](cyfrin-role-receipts.json) · [Bundler rename evidence](https://github.com/morpho-org/bundler3/compare/d7940c9...99e4a495)

| Report | Reviewed revisions | SHA-256 |
| --- | --- | --- |
| [Cyfrin · Lido Lend audit, version 2.0](https://raw.githubusercontent.com/lidofinance/audits/50863660cbc5c6760c3a0ffee208fc4467f848a2/lend/2026-10-26_Cyfrin_Lido-Lend.pdf) | `4d55f1dd98a0` · `97af4c39c51f` · `23416c43c403` | `8143fa9e14f2e925f9a858b75db428e689b81eca4a6954523e15fc51fc68f6db` |
| [MixBytes · Lido Lend Easy Track factories audit](https://raw.githubusercontent.com/lidofinance/audits/9b3d229d5a8ae4b844fb107d0719413bac15a0c4/lend/2026-11-10-mixbytes-lido-lend-easy-track-factories-audit-report.pdf) | `4caa91174356` | `0708f4f5343f8512e69e916148449a602dcf6778fb2719c5b4716c54fe6a2dcb` |
| [MixBytes · Lido Circuit Breaker audit](https://raw.githubusercontent.com/lidofinance/audits/bdf9cdc4afc3d84cf8ca99d7354f4cbe2cffb90c/MixBytes%20CircuitBreaker%20Audit%20Report%2004-2026.pdf) | `b4b2fbc921b3` | `ba18e4870f4d6dc13d282fc8491d4fc1f8e3c43c7c6f47bd4951f108105b622c` |
| [Cyfrin · Lido Circuit Breaker audit and change review](https://raw.githubusercontent.com/lidofinance/audits/2dd6c129375faeeef677984bfdda611016c53643/Cyfrin%20CircuitBreaker%20Audit%20Report%2004-2026.pdf) | `b4b2fbc921b3` | `0b1dc92c84cd304714ccb9bceadf1dc904e05cae30aa34ab5aafa0bfde514d18` |
| [OpenZeppelin · OpenZeppelin Contracts v5.6 Audit](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/ca6f5fab7cf2bf71d6301dc2153abe993cef42f9/audits/2026-02-v5.6.pdf) | `68e4095c1de9` | `15249a5439c42a2e4805d742bbc462a61ddfe579c6dbf18abb4f543505f8e80b` |
| [OpenZeppelin · Contracts 5.0 Release Audit](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/efaa6f78ab1dde05416246e801c0baaf4f900d49/audits/2023-10-v5.0.pdf) | `b027c3541c03` | `681c82a5473517130c616b5868e42217c05c79f976327153c25d2f72cd4e639e` |
| [OpenZeppelin · Contracts v5.1 Release Audit](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/8b591baef460523e5ca1c53712c464bcc1a1c467/audits/2024-10-v5.1.pdf) | `aba9ff61ac6d` | `b616df34851b6cc9b8d241a2ea4d5d7744bf94d009466a73eb90ddfd9eb5d26a` |
| [OpenZeppelin · Morpho Bundler 3 diff audit](https://raw.githubusercontent.com/morpho-org/bundler3/cdd4886b72f170f10da76043e3fb64f86bba569d/audits/2025-02-18-bundler3-with-update-open-zeppelin.pdf) | `d7940c994c6d` · `263f75d3662f` | `d8189fd5fa07ddb109f0c6179253fb1ad719b85fec586c03cd3dbbbbf6f15ee7` |

| Audit status | Callable entries |
| --- | ---: |
| Audited, same code | 537 |
| Audited earlier version, code changed | 24 |
| Audit found, code not confirmed | 0 |
| No report found | 168 |
| Unchecked | 0 |
