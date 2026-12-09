# Independent review: alchemixv2, superfluid, arbitrum-bridge, base-bridge

Main `da6140c4`, release `469dcaee`. Read-only review: no evidence file was edited. Statuses below are the site's own
(`buildStatusMap` via `scripts/part2/export-evidence.vitest.ts` from veersec main `724497b8`, run on this repo's `data/` + `release.json`).
Raw check output: `four-new-data/` (`report-hashes.json`, `cite-results.json`, `cmp-results.json`, `onchain-results.json`).

## Method

1. Downloaded all 39 reports from the recorded URLs and hashed them. Extracted text per page (pypdf 7.1.1) and checked
   every binding quote and cited-commit quote on its recorded page (whitespace and NFKC-ligature normalized).
2. For every binding and `compared` ruling with a codeMatch (24 + 48 + 46 + 63), fetched the file at the reviewed commit
   from raw.githubusercontent.com, checked `reviewedSha256`, checked `deployedSha256` against `data/catalog/sources`, and
   recompared with my own normalizer (comments, whitespace, pragma, SPDX, imports removed). Flattened files compared by
   contract body.
3. Checked commit existence for every not-public / no-commit binding (GitHub commits API).
4. "No report" sample (10+ files per protocol) against the protocol's audit pages / audits folders, the 51 Optimism
   security reviews, the 51 Arbitrum audit reports page, the OpenZeppelin audits folder and a Code4rena/Sherlock search.
5. Catalog: `eth_getCode` at block 26,392,435 (drpc) for 8 contracts per protocol (32/32 runtime hashes match); every
   EIP-1967 implementation slot (43/43 match, one re-read on mevblocker after a drpc rate limit); official lists
   compared with catalog addresses + `notIncluded`.

## Common results

- Reports: 38/39 sha256 match. `fv-alchemixv2-code4rena` (code4rena.com HTML page) hashes differently now: re-rendered page, quotes still present.
- Quotes: all found on the recorded page. Only extractor differences (ligatures `ﬀ`/`ﬁ`, ConsenSys 2022-06 drops the `f` of "files").
- Hashes: every `reviewedSha256` and `deployedSha256` reproduced. No binding marked `source-identical` differs under my normalizer.
- On-chain: 32/32 sampled runtime hashes and 43/43 proxy implementation slots match the catalog.
- Official lists: Base 22/22, Superfluid networks.json 20/20, Arbitrum One L1 column 18/18 (+ L1 WETH in notIncluded),
  Alchemix docs 22/25 in the catalog and 3 historical implementations in notIncluded (0xf547…acfb, 0xad2a…0298, 0x4370…948f).

## alchemixv2 — CORRECT (no fix needed)

- Bindings 28/28 + 19 rulings checked. Same-code credits (175 functions) all verified: TransmuterBuffer, WETHGateway,
  YearnTokenAdapter, Whitelist are byte-identical to `code-423n4/2022-05-alchemix@71abbe68 contracts-full/`; the four flattened
  files (EthAssetManager, RETHAdapterV1 docs, Whitelist fraxeth, WstETHAdapterV1 docs) have contract bodies equal after normalization.
- Scope: the report's Scope quote names the C4 repo; the repo README (L23) says "All the contracts in the contracts-full folder are to be reviewed".
- Runtime Verification commit b5f67710 is absent from alchemix-finance/v2-contracts, v2-foundry and the C4 repo (HTTP 422): "code not confirmed" is right.
- No-report sample (StaticAToken, AAVETokenAdapter, PoolAssetManager, AlToken, AlEth, WstETHAdapter, FraxEthAdapter,
  apxETHAdapter, OZ TransparentUpgradeableProxy/Ownable): none is in contracts-full (PoolAssetManager ≠ ThreePoolAssetManager)
  or in any other report found (Alchemix audit pages list only RV and C4 for V2; Sherlock 2024-04 is the L2 xalAsset work; later audits are V3).

## superfluid — FIXES NEEDED (small)

- Bindings 50/50 + 44 rulings checked; all recorded states reproduced.
- SuperAppBase (12 functions, FlowScheduler/VestingScheduler): reviewed `>= 0.7.0`, deployed `>= 0.8.0`, nothing else differs.
  Credit is correct under the site rule; the file has no arithmetic, so 0.8 checked math changes nothing. PeckShield p.5 scope is the whole monorepo at e31d135.
- Wrong credit: `superfluid-clear-macro-forwarder-permit2` `eip712Domain()` (EIP712.sol) is "Audited, same code" from OZ v5.4.
  OZ v5.4 is a diff audit (p.5: "compared with commit e4f7021 (release v5.3)"); EIP712.sol changed between e4f7021 and f6fea857 only in a
  doc comment, so the reviewed diff did not touch its code. Correct: "Audited earlier version, code changed" (OZ v5.0 Phase 2 at 8fff875 names EIP712.sol; code differs by `_TYPE_HASH`→`TYPE_HASH`).
- Misses ("No report found yet" that a held report covers):
  - `superfluid-pool-implementation` `proxiableUUID` (BeaconProxiable.sol, 1 fn): ToB 2023-12 targets "SuperfluidPool contracts, and their dependencies" (p.10);
    SuperfluidPool imports BeaconProxiable; deployed == 4ece1a3f after normalization → "Audited, same code".
  - `superfluid-slots-bitmap-library` (SlotsBitmapLibrary.sol, 2 fns): imported by GDA (ToB dependency), code differs → "Audited earlier version, code changed".
  - `superfluid-gda-implementation` 0x7730599e (IGeneralDistributionAgreementV1.sol, 1 fn): imported by GDA, differs → "code changed".
  - `superfluid-full-upgradable-supertoken-proxy` `initialize()` (1 fn): PeckShield's whole-repo scope at e31d135 has
    `packages/ethereum-contracts/contracts/tokens/FullUpgradableSuperTokenProxy.sol` (same contract, moved/renamed, require→custom error) → "code changed" with a MOVED rule.
- Checked and right: scheduler commit 0b821885 absent from both monorepo orgs (422) → "code not confirmed"; Sherlock 2026-01/05 and Halborn scope lists;
  PoolNFTBase/PoolAdminNFT (GDA imports only the interfaces), VestingSchedulerV3, auto-wrap Manager/WrapStrategy, forwarders: no report found.
- Caveat (not a rule break): Sherlock 2026-01 calls itself "an incremental update"; SuperfluidToken.sol same-code (16 fns) rests on the file list.

## arbitrum-bridge — FIXES NEEDED

- Bindings 49/49 + 15 rulings checked; all recorded hashes reproduced.
- ToB 2024-10 is a diff review: p.7 "The scope of the review included only the specific changes made to the BoLD contracts between 6b42a38f (previously audited) and acb2fd2".
  I diffed every credited file between `OffchainLabs/bold@6b42a38f contracts/` and `nitro-contracts@acb2fd27`.
  In 9 files the code statements are identical (only forge-fmt line wrapping and import removal), so the reviewed changes did not touch their code.
  That fails the site's own rule ("for a diff review, a match at the head counts only when the diff changed the file's code"). 34 functions are wrongly "Audited, same code" from this report:

  | File (contract) | fns | Correct status | Evidence |
  |---|---|---|---|
  | rollup/RollupUserLogic.sol | 17 | Audited earlier version, code changed | ConsenSys 2022-06 (contracts/src @ae5c3ba) and C4 BoLD scope list; deployed differs from both |
  | osp/OneStepProofEntry.sol | 7 | code changed | ConsenSys 2022-06 contracts/src; differs |
  | osp/OneStepProver0, ProverMemory, ProverHostIo | 3 | code changed | same |
  | bridge/Bridge.sol (Bridge) | 2 | code changed | ConsenSys 2022-06 contracts/src; differs |
  | osp/OneStepProverMath.sol | 1 | same code, but re-bind | deployed == nitro@cc7bd52a (ToB 2022-10 target `nitro/contracts`) |
  | rollup/RollupProxy.sol | 1 | same code, but re-bind | deployed == C4 2024-05-arbitrum-foundation repo; README scope lists RollupProxy.sol; report on docs.arbitrum.io (2024_06_17_code4rena…), not held |
  | libraries/DoubleLogicUUPSUpgradeable.sol | 3 | No report found yet | not in C4 scope list, absent at nitro ae5c3ba/cc7bd52a |

- The other ToB 2024-10 credits (AbsInbox 14, AbsOutbox 20, Inbox 13, SequencerInbox 44, AbsRollupEventInbox 5, RollupCore 82) pass the site rule, because the diff changed their code.
  The whole file was not reviewed, though: the report reviewed only the changed lines, e.g. Inbox.sol's only change is `_fromNativeTo18Decimals`.
  This is a policy decision for the owner. Under a strict "whole file reviewed" reading, these become "code changed".
- Token-bridge credits (ToB 2023-01 @b30dfcda: L1ArbitrumGateway, L1CustomGateway, L1ERC20Gateway, GatewayRouter, TokenGateway, L1ArbitrumExtendedGateway) are correct: identical or imports-only.
- Others correct: ConsenSys 2021-11 Whitelist/Cloneable (identical), UUPSNotUpgradeable (line wrap), ValidatorWallet(Creator) (ToB 2022-10, identical; its coverage list does not name them, credit rests on the repo target),
  L2ForwarderPredictor, DistributionInterval (SPDX only), UpgradeExecutor.
- Unheld report to add: Code4rena Arbitrum BoLD (docs.arbitrum.io/audit-reports/2024_06_17_code4rena_security_audit_arbos30_nitro_upgrade.pdf; scope list in code-423n4/2024-05-arbitrum-foundation README).
- No-report sample: OZ files (3.4/4.4–4.9 lines). None is in an OZ release audit of its own version line, so "No report" is right.

## base-bridge — FIXES NEEDED (under-credits only; no false same-code found)

- Bindings 69/69 + 52 rulings checked; all recorded hashes reproduced.
- OP Stack reports: only U16, U17, U18, U22 (+ Bedrock OZ 2022-09, Trust 2023-12, CGT 2025-11) are bound; there are no U19–U21 bindings.
  U17 same-code credits (L1CrossDomainMessenger, L1ERC721Bridge, L1StandardBridge, OptimismMintableERC20Factory) are proven exactly: the keccak256
  of each file at aeed7033 equals the hash in U17's appendix 4.1, and the deployed files are identical.
  U22 (after Base's "through Upgrade 18" README line) is used only where the code is identical (ProxyAdminOwnedBase.sol, in U22's scope tree, universal/); that is a true positive for the code.
  Trust 2023-12 is a diff review ("all changes … since the Sherlock contest commit"); all its bindings are "code changed", so there is no false credit.
- Under-credit 1: `base-superchain-config-implementation` `proxyAdmin()` 0x3e47158c and `proxyAdminOwner()` 0xdad544e0 (2 functions) are "No report".
  The flattened src/SuperchainConfig.sol inlines ProxyAdminOwnedBase, whose body equals optimism@a0938e6c (U22). This needs a `compared` ruling for that inlined contract → "Audited, same code", as for the other 9 contracts.
- Under-credit 2 (lead, owner decision): `base-aggregate-verifier` (62 functions) is "Audit found, code not confirmed" from the 200ms report.
  The deployed AggregateVerifier.sol is byte-identical to `base/contracts@26902ae0`. That commit is written in the report (p.4) and exists only in base/contracts.
  base/base has 48786432; 530f49a5 exists nowhere. Base's audits README links the report to base/contracts/tree/26902ae0. The report's "respectively" pairing is the only obstacle.
- Lead: Cobalt (PR review). Base README gives 385f21a4; SystemConfig, DisputeGameFactory and TEEProverRegistry are identical there. Not stated in the report, so "not confirmed" is defensible.
- Fix-commit notes (ne3 a94f57a, trust 81b56fee, ver a123a34): no same-code credit depends on a fix commit. TEEVerifier's identical match is at the reviewed 2421afdd.
- No-report sample (SystemDictator, WETH98, ReinitializableBase ×2, OwnableManagedUpgradeable, ZKVerifier, AddressManager, ResolvedDelegateProxy, OZ Ownable/OwnableUpgradeable):
  none named in any of the 51 Optimism reviews, the Base/nitro-validator/RISC Zero reports or the Sherlock 2023-01 scope (L1/L2 folders only).
  The U16 finding 5.1.1 discusses the "ReinitializableBase pattern" but its Context lines point at SuperchainConfig.sol, so it does not name the file.
- Unbound held report `cantina_coinbase_nitro_enclave_apr2026.pdf`: its scope is only NitroEnclaveVerifier.sol, which is not deployed in the catalog. Correctly unbound.
