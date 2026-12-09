# #74 Base Bridge: status (2026-12-09)

Catalog build `base-bridge` (`data/catalog/base-bridge-a34e507b687ffed7.json`): **36 contracts, 576 callables**, Ethereum block 26,392,435. Evidence: `data/supplements/full-version-base-bridge.v1.json` (18 reports, 69 bindings, 52 earlier-version rulings), `data/supplements/full-version-base-bridge-audit-search.v1.json` (11 no-report searches), candidates in `data/supplements/candidates/base-bridge-*.json`.

## Four statuses (website `explorerSummaries()`)

| Status | Callables |
|---|---:|
| Audited, same code | 72 |
| Audited earlier version, code changed | 252 |
| Audit found, code not confirmed | 181 |
| No report found yet | 71 |
| Not checked | **0** |

`npm run manifest`, `npm run check` and `npm run verify` pass. Site check (explorerSummaries, vitest) gives not-checked 0.

## Official deployment list

https://docs.base.org/base-chain/network-information/base-contracts, table "L1 Contract Addresses / Ethereum Mainnet", read 2026-12-09 (markdown export https://docs.base.org/base-chain/network-information/base-contracts.md, 16,960 bytes, sha256 b25f067db1498a74532ff2df3308cdeaff101295c4eac2e823fe337a230b348e). All 22 addresses are included:

AddressManager, AggregateVerifier, AnchorStateRegistryProxy, CertManager, DelayedWETHProxy, DisputeGameFactoryProxy, L1CrossDomainMessenger, L1ERC721Bridge, L1StandardBridge, NitroValidator, OptimismMintableERC20Factory, OptimismPortal, P384Verifier, ProtocolVersionsProxy, ProxyAdmin, RiscZeroSetVerifier, RiscZeroVerifierRouter, SystemConfig, SystemDictator, TEEProverRegistryProxy, TEEVerifier, ZkVerifier.

Also included: the 12 implementations the proxies name at the pinned block (two-provider EIP-1967 slot reads; L1CrossDomainMessenger through `AddressManager.getAddress("OVM_L1CrossDomainMessenger")`), and SuperchainConfig proxy 0xb535ff7f… with its implementation 0xc4ceeb26… (`OptimismPortal2.superchainConfig()`, read by OptimismPortal2 and SystemConfig). `DisputeGameFactory.gameImpls(621)` names AggregateVerifier 0xc08b8ffa…. Source: Sourcify for 29 contracts; Blockscout (partial, recompiled runtime compared apart from metadata and immutables) for CertManager, NitroValidator, P384Verifier, ProtocolVersions proxy and implementation, L1ERC721Bridge and OptimismMintableERC20Factory implementations.

## Left out (`notIncluded`)

- **Base L2 contracts (the L2 Contract Addresses tables of the same page: predeploys 0x4200…, L2 OptimismMintableERC20Factory, LegacyERC20ETH)**: Deployed on Base, not on Ethereum mainnet; the catalog is pinned to Ethereum block 26,392,435.
- **Base admin addresses on the same page (Base Security Council, CB Multisig, Proxy Admin Owner / Guardian 0x7bb41c30…, SystemConfig owner / Incident Multisig 0x14536667…, Batch Sender, Batch Inbox, Output Proposer, Challenger, Registrar)**: Gnosis Safe wallets and EOAs that hold admin roles; they are accounts, not Base Bridge contract code. The Safes are Safe singleton proxies whose code belongs to the Safe protocol.
- **26,219 dispute game proxies created by DisputeGameFactory 0x43edb88c… up to the pinned block (13,710 of game type 0, 12,509 of game type 621; enumerated from DisputeGameCreated logs in drafts/74-base-bridge/factory-games)**: Each game is a clone-with-immutable-args proxy that forwards every call to its template; the clones have no verified source on Sourcify or Blockscout and the catalog has no clone-with-immutable-args routing. The current template AggregateVerifier 0xc08b8ffa… is included. Submitting the clones to Sourcify is not allowed in this pass.
- **Ten earlier dispute game templates verified on Sourcify: FaultDisputeGame 0xcd3c0194…, 0xc5f3677c…, 0x13fbbdef…, 0xab91fb6c…, 0xe4066890…, FaultDisputeGameV2 0x6ddba09b…, AggregateVerifier 0x327dde84…, 0xeecb8a59…, 0x1bd8db51…, 0xee303ba0…**: Superseded templates: at the pinned block DisputeGameFactory.gameImpls names only AggregateVerifier 0xc08b8ffa… (game type 621; game type 0 was set to the zero address at block 25,181,743). Games created from them still forward to them; they are recorded in drafts/74-base-bridge/factory-games and left for a follow-up build.
- **Four earlier dispute game templates without a Sourcify match: FaultDisputeGame 0x979cb7e3…, 0xe17d6700…, AggregateVerifier 0xef9ecea1…, 0x4c0daf5d…**: Superseded templates (see above) with only a partial Blockscout verification; left for a follow-up build.
- **SP1VerifierGateway 0xdc32e228636273285befa5f001dbb5142517c106 (ZkVerifier.SP1_VERIFIER()) and the verifiers behind RiscZeroVerifierRouter**: External proof verifiers maintained by Succinct and RISC Zero, not on the Base contracts page; ZkVerifier and the router are included.

No Sourcify submissions were made.

## Rules applied

- A file is credited only when the report's own scope section, scope tree or reviewed-files table names it, and the report states the reviewed commit. Findings mentions and README tables are not scope.
- The deployed file is compared with the file at that commit (normalized: comments, whitespace, pragma). Identical → same code; differs at every stated commit → earlier version; commit not stated or not public → code not confirmed.
- Cantina TEE (March 2026) validated the fix commit a94f57a (p.5, "Cantina Managed: Fixed"), so TEEVerifier.sol is compared there (identical).
- Base's audits README says OP Stack audits through Upgrade 18 apply to Base. OP reports after U18 are bound only where the deployed file is identical (U22 for ProxyAdminOwnedBase.sol).
- Not confirmed: Cobalt (Sep 2026) names OptimismPortal2, SystemConfig, DisputeGameFactory and TEEProverRegistry but states no commit (PRs #250/#378/#399/#405 only); 200ms Blocks (Oct 2026) states contracts@530f49a5, which is not public; Hexens (May 2024) lists RiscZeroVerifierRouter by main-branch URL with no commit.
- Flattened sources (SuperchainConfig.sol, the two Proxy.sol of the ProtocolVersions and SuperchainConfig proxies) are compared per contract body; the inlined ProxyAdminOwnedBase in SuperchainConfig.sol is "No report found yet".
- Reports read but not usable for scope: OpenZeppelin Bedrock Contracts 2022-05 (font-encoded text), Sherlock Bedrock 2023 and Fault Proofs 2024 (scope is "L1 Contracts" / "see contest details"), Spearbit fault proofs 2024-08 (no file list, truncated commit), U13, U16a, U19, MCP L1 (no file list), the 2025 Cantina nitro-validator report (no file list).

## Per defining file

| Defining file (git blob) | Callables | Status | Reports (comparison) |
|---|---:|---|---|
| `Proxy.sol` (07794932, flattened) | 7 | Audited earlier version, code changed | OpenZeppelin Bedrock & Periphery 2022-09 (differs) |
| `contracts/src/RiscZeroVerifierRouter.sol` (93475f15) | 7 | Audit found, code not confirmed | Hexens RISC Zero verifier 2024-05 (not comparable) |
| `lib/contracts/src/L1/ProxyAdminOwnedBase.sol` (ad4b91e7) | 4 | Audited, same code | Cantina U22 2026-11 (identical) |
| `lib/contracts/src/dispute/AnchorStateRegistry.sol` (46bb203c) | 26 | Audited earlier version, code changed | Spearbit U16 2025-05 (differs); Cantina U18 2026-01 (differs) |
| `lib/contracts/src/dispute/DelayedWETH.sol` (08cf6538) | 12 | Audited, same code | Spearbit U16 2025-05 (identical) |
| `lib/contracts/src/multiproof/Verifier.sol` (1857dde9) | 6 | Audited earlier version, code changed | Cantina Multiproof 2026-03 (differs) |
| `lib/contracts/src/multiproof/tee/TEEVerifier.sol` (73878af8) | 3 | Audited, same code | Cantina Multiproof 2026-03 (differs); Cantina TEE 2026-03 (identical) |
| `lib/contracts/src/multiproof/zk/ZKVerifier.sol` (7508eab6) | 3 | No report found yet | — |
| `lib/contracts/src/universal/Proxy.sol` (4fd53dae) | 14 | Audited earlier version, code changed | OpenZeppelin Bedrock & Periphery 2022-09 (differs) |
| `lib/contracts/src/universal/ReinitializableBase.sol` (056a1598) | 2 | No report found yet | — |
| `lib/contracts/src/universal/WETH98.sol` (6c066ca7) | 12 | No report found yet | — |
| `lib/openzeppelin-contracts-upgradeable/contracts/access/OwnableUpgradeable.sol` (affb7cdc) | 9 | No report found yet | — |
| `lib/openzeppelin-contracts/contracts/access/Ownable.sol` (6d4e866f) | 6 | No report found yet | — |
| `lib/openzeppelin-contracts/contracts/access/Ownable.sol` (bd96f666) | 2 | Audited earlier version, code changed | OpenZeppelin Contracts 5.0 2023-10 (differs) |
| `lib/openzeppelin-contracts/contracts/access/Ownable2Step.sol` (f0427e2f) | 3 | Audited, same code | OpenZeppelin Contracts 5.0 2023-10 (identical) |
| `lib/optimism/packages/contracts-bedrock/contracts/deployment/SystemDictator.sol` (6ff793db) | 21 | No report found yet | — |
| `lib/optimism/packages/contracts-bedrock/contracts/legacy/AddressManager.sol` (246c8177) | 2 | No report found yet | — |
| `lib/optimism/packages/contracts-bedrock/contracts/legacy/L1ChugSplashProxy.sol` (220e3805) | 7 | Audited earlier version, code changed | OpenZeppelin Bedrock & Periphery 2022-09 (differs) |
| `lib/optimism/packages/contracts-bedrock/contracts/legacy/ResolvedDelegateProxy.sol` (0271ece8) | 1 | No report found yet | — |
| `lib/optimism/packages/contracts-bedrock/contracts/universal/Proxy.sol` (242cc770) | 35 | Audited earlier version, code changed | OpenZeppelin Bedrock & Periphery 2022-09 (differs) |
| `lib/optimism/packages/contracts-bedrock/contracts/universal/ProxyAdmin.sol` (289e99ec) | 14 | Audited earlier version, code changed | OpenZeppelin Bedrock & Periphery 2022-09 (differs) |
| `src/CertManager.sol` (d8802cf6) | 27 | Audited earlier version, code changed | Cantina nitro-validator 2026-08 (differs) |
| `src/L1/L1CrossDomainMessenger.sol` (b6208c80) | 7 | Audited, same code | OpenZeppelin Bedrock & Periphery 2022-09 (differs); Trust Superchain Config 2024-01 (differs); Spearbit U16 2025-05 (differs); Cantina U17 2025-10 (identical) |
| `src/L1/L1ERC721Bridge.sol` (98c557a6) | 7 | Audited, same code | OpenZeppelin Bedrock & Periphery 2022-09 (differs); Trust Superchain Config 2024-01 (differs); Spearbit U16 2025-05 (differs); Cantina U17 2025-10 (identical) |
| `src/L1/L1StandardBridge.sol` (465ec7f7) | 13 | Audited, same code | OpenZeppelin Bedrock & Periphery 2022-09 (differs); Trust Superchain Config 2024-01 (differs); Spearbit U16 2025-05 (differs); Cantina U17 2025-10 (identical) |
| `src/L1/OptimismPortal2.sol` (c8932bea) | 26 | Audit found, code not confirmed | Spearbit U16 2025-05 (differs); Cantina U17 2025-10 (differs); Cantina CGT 2025-11 (differs); Cantina U18 2026-01 (differs); Cantina Cobalt 2026-09 (not comparable) |
| `src/L1/ProtocolVersions.sol` (607401ef) | 15 | Audited earlier version, code changed | Spearbit U16 2025-05 (differs); Cantina Dynamic Upgrades 2026-09 (differs) |
| `src/L1/ProxyAdminOwnedBase.sol` (b23ce019) | 6 | Audited, same code | Cantina U22 2026-11 (identical) |
| `src/L1/ResourceMetering.sol` (465c7381) | 1 | Audited earlier version, code changed | OpenZeppelin Bedrock & Periphery 2022-09 (differs) |
| `src/L1/SystemConfig.sol` (4f2d0bf0) | 55 | Audit found, code not confirmed | Spearbit U16 2025-05 (differs); Cantina U17 2025-10 (differs); Cantina CGT 2025-11 (differs); Cantina U18 2026-01 (differs); Cantina Cobalt 2026-09 (not comparable) |
| `src/L1/proofs/AggregateVerifier.sol` (5c59ea36) | 62 | Audit found, code not confirmed | Cantina Multiproof 2026-03 (differs); Cantina AggregateVerifier 2026-04 (draft) (differs); Cantina Dynamic Upgrades 2026-09 (differs); Cantina 200ms Blocks 2026-10 (not comparable) |
| `src/L1/proofs/DisputeGameFactory.sol` (de25a361) | 15 | Audit found, code not confirmed | Spearbit U16 2025-05 (differs); Cantina U17 2025-10 (differs); Cantina U18 2026-01 (differs); Cantina Cobalt 2026-09 (not comparable) |
| `src/L1/proofs/tee/TEEProverRegistry.sol` (a575647f) | 16 | Audit found, code not confirmed | Cantina Multiproof 2026-03 (differs); Cantina TEE 2026-03 (differs); Cantina Proof Contracts 2026-06 (differs); Cantina Cobalt 2026-09 (not comparable) |
| `src/NitroValidator.sol` (51d5a418) | 18 | Audited earlier version, code changed | Cantina nitro-validator 2026-08 (differs) |
| `src/P384Verifier.sol` (d8153033) | 1 | Audited, same code | Cantina nitro-validator 2026-08 (identical) |
| `src/Proxy.sol` (432086fe, flattened) | 7 | Audited earlier version, code changed | OpenZeppelin Bedrock & Periphery 2022-09 (differs) |
| `src/RiscZeroSetVerifier.sol` (7410998b) | 8 | Audited earlier version, code changed | Veridise Boundless 2025-04 (differs) |
| `src/SuperchainConfig.sol` (acce60b3, flattened), contract SuperchainConfig | 14 | Audited earlier version, code changed | Trust Superchain Config 2024-01 (differs); Spearbit U16 2025-05 (differs); Cantina U17 2025-10 (differs) |
| `src/universal/CrossDomainMessenger.sol` (ba21a0c7) | 20 | Audited earlier version, code changed | OpenZeppelin Bedrock & Periphery 2022-09 (differs); Trust Superchain Config 2024-01 (differs) |
| `src/universal/ERC721Bridge.sol` (abb9ab15) | 6 | Audited earlier version, code changed | Trust Superchain Config 2024-01 (differs) |
| `src/universal/OptimismMintableERC20Factory.sol` (adebbffc) | 8 | Audited, same code | Cantina U17 2025-10 (identical) |
| `src/universal/OwnableManagedUpgradeable.sol` (2f9b3392) | 6 | No report found yet | — |
| `src/universal/Proxy.sol` (0325a61d) | 14 | Audited earlier version, code changed | OpenZeppelin Bedrock & Periphery 2022-09 (differs) |
| `src/universal/ProxyAdminOwnedBase.sol` (ad4b91e7) | 8 | Audited, same code | Cantina U22 2026-11 (identical) |
| `src/universal/ReinitializableBase.sol` (056a1598) | 7 | No report found yet | — |
| `src/universal/StandardBridge.sol` (9473b5f3) | 11 | Audited earlier version, code changed | OpenZeppelin Bedrock & Periphery 2022-09 (differs); Trust Superchain Config 2024-01 (differs) |
| `src/SuperchainConfig.sol` (acce60b3, flattened), inlined ProxyAdminOwnedBase | 2 | No report found yet | — |

## Open

- Second reviewer approval.
- Follow-up (separate build): the 14 superseded dispute game templates and the 26,219 game clones listed under Left out.
