# 73 Arbitrum Bridge (Ethereum L1 side of Arbitrum One)

Snapshot: Ethereum mainnet block 26,392,435. Protocol id `arbitrum-bridge`. Status 2026-12-09 (Kiro): build complete,
every callable has one of the four statuses, 0 unchecked, `npm run manifest`, `check` and `verify` pass, site check passes.

The earlier draft files in this folder (inventory.json, status-candidates.csv and the *-check.json files) are the
superseded first pass (409 and later 541 callables). The release build is in `data/catalog` and `data/supplements`.
The generator scripts used for the build are in `gen/`.

## Official deployment list

- https://docs.arbitrum.io/arbitrum-essentials/reference/contract-addresses, read 2026-12-09: the Arbitrum One column of
  the tables deployed on Ethereum (L1): core, cross-chain messaging, fraud proof and token bridge contracts. The page
  source is OffchainLabs/arbitrum-docs `content/partials/_reference-arbitrum-contract-addresses-partial.mdx` at
  d02a3fc67acf4c3c1f49b0fa028672b25e1a47f9 (committed 2026-11-27, sha256 05974fb1167dc98e1a31d55524fd6b50a06cff7520557baa8f3f38f79ab04776).
- L1Teleporter: OffchainLabs/l1-l3-teleport-contracts `deployments/mainnet.json` at cac2385fb4f12debf66e1bd8d98ec1ec3b9be8d6.

## Contracts (config `scripts/catalog-sources/arbitrum-bridge.json`)

43 catalog contracts, plus 14 addresses checked as sameCode instances (57 addresses):

- Listed on the docs page (19 of 20 Arbitrum One L1 addresses): Rollup, Sequencer Inbox, CoreProxyAdmin, Delayed Inbox,
  Bridge, Outbox, both Classic Outboxes, ChallengeManager, OneStepProver0, OneStepProverMemory, OneStepProverMath,
  OneStepProverHostIo, OneStepProofEntry, L1 Gateway Router, L1 ERC20 Gateway, L1 Arb-Custom Gateway, L1 Weth Gateway,
  L1 Proxy Admin. Each proxy has its EIP-1967 implementation and an admin slot read.
- The rollup is a two-implementation proxy: the admin (UpgradeExecutor) reaches RollupAdminLogic, every other caller
  reaches RollupUserLogic (secondary slot read at the pinned block). Both are catalogued.
- Found from the rollup at the pinned block: UpgradeExecutor proxy, implementation (Blockscout full verification,
  Sourcify 404) and its ProxyAdmin; RollupEventInbox proxy and implementation; ValidatorWalletCreator, its ValidatorWallet
  template, the 8 validator wallets (one sample, 7 sameCode) and their 8 ProxyAdmins (one sample, 7 sameCode);
  loserStakeEscrow (ParentToChildRewardRouter). L1Teleporter.
- `notIncluded` (with reasons in the config):
  - L1 Weth (WETH9): not an Arbitrum contract.
  - Reader4844 0x15b25e3fb8419da4848a6f193bb9b43519d0d4ca: no verified source (Sourcify no match, Blockscout none; it is compiled from Yul).
    It was not submitted anywhere (Sourcify submissions are not allowed).
  - Batch poster manager 0xd0fda6925f502a3a94986dfe7c92fe19ebbd679b: a Safe multisig.
  - L2ForwarderFactory and L2Forwarder implementation: L2 contracts, no code on Ethereum.
  - L2 contracts, Nova and Sepolia columns, Arbitrum DAO governance contracts.
- Capture: 174 reads agree between ethereum.drpc.org and rpc.mevblocker.io (`pinned-state-arbitrum-bridge-2026-12-09.json`).

## Statuses (610 callables, 93 defining files)

| Status | Callables |
|---|---:|
| Audited, same code | 304 |
| Audited earlier version, code changed | 62 |
| Audit found, code not confirmed | 86 |
| No report found yet | 158 |
| Unchecked | 0 |

Reports: all 51 reports on https://docs.arbitrum.io/audit-reports were downloaded and their scope sections read. The
nitro-contracts repository has no audits folder. 11 reports credit files (`data/supplements/full-version-arbitrum-bridge.v1.json`):

- ConsenSys Diligence, Arbitrum Smart Contracts (November 2021), commit d730bc40, appendix file list: Whitelist.sol and
  Cloneable.sol same code; Classic Outbox.sol and OldOutbox.sol earlier version (Nitro migration functions added later);
  the token bridge gateways earlier version.
- Trail of Bits, Governance & Token Bridge (January 2023), token-bridge-contracts b30dfcda: L1ArbitrumExtendedGateway
  (custom, ERC20), L1ArbitrumGateway, L1CustomGateway, L1ERC20Gateway, GatewayRouter, TokenGateway same code;
  L1WethGateway and the WETH gateway's L1ArbitrumExtendedGateway earlier version.
- Trail of Bits, Nitro 2 of 2 (October 2022), nitro contracts cc7bd52a: ValidatorWallet, ValidatorWalletCreator same code.
- ConsenSys Diligence, Nitro Smart Contracts (2022), nitro contracts/src at ae5c3ba6: UUPSNotUpgradeable same code
  (comments only differ); RollupAdminLogic earlier version.
- Trail of Bits, Nitro Contracts with BoLD (October 30, 2024), nitro-contracts acb2fd27, a diff review of the changes from
  bold 6b42a38f: AbsInbox, AbsOutbox, Bridge, Inbox, SequencerInbox, DoubleLogicUUPSUpgradeable, RollupProxy,
  AbsRollupEventInbox, the five one-step-proof contracts, RollupCore and RollupUserLogic (imports only differ) same code.
  Each credited file was checked to differ between bold 6b42a38f and acb2fd27. This is the catalog report.
- Trail of Bits, BoLD Fixes (December 26, 2024): pull requests without commits. PR #230 (AbsBridge), #262
  (EdgeChallengeManager) and #270 (RollupAdminLogic) are credited without a comparison, so those three files are
  "Audit found, code not confirmed" (AbsBridge also carries an Arbitrum One call blacklist that is in no public commit).
- Trail of Bits, BoLD and Delay Buffer (May 2024): EdgeChallengeManager.sol finding target, earlier version.
- L1GatewayRouter: "Audit found, code not confirmed". The ToB 2023 commit b30dfcda adds `_outboundTransferChecks` that the
  deployed router (162e9134, October 2022) lacks, and neither commit is an ancestor of the other, so an "earlier version"
  label would not be true.
- Trail of Bits, L1-L3 Teleporter (March 2024), 6a764526: L2ForwarderPredictor same code, L1Teleporter earlier version.
- ChainSecurity, Fund Distribution (March 2024), 61f4f603 and Trail of Bits, BoLD and DAC Rewards (August 2024), b390734d:
  DistributionInterval same code (licence line only), ParentToChildRewardRouter earlier version.
- Trail of Bits, Upgrade Executor (July 2025), eaa9d607: UpgradeExecutor.sol same code.

Checked and not credited:
- Code4rena BoLD (June 2024): the PDF names files only in finding links at code-423n4 6f861c85. Every catalog defining
  file it links differs from the deployed file, so the report would only add earlier-version credits to files that
  already have a status from a later review.
- Trail of Bits ArbOS 50/51 (nitro-contracts 58828970) and Nitro External DA (940373b6): their scope is the ArbOS 50
  payload and ResourceConstraintManager, and the external DA changes. They match some deployed files only because those
  files did not change, so they are not credited.
- Reward distributor reports: they cover RewardDistributor, not the deployed router.

No report found yet (158): OpenZeppelin dependency files (OZ 3.4, 4.4–4.9 proxies, ProxyAdmin, Ownable, Pausable,
AccessControl, UUPSUpgradeable). No held report reviews these versions. The 4.9 release audit lists only the files
changed in 4.9 (its TransparentUpgradeableProxy is a later line than the deployed ones). The per-file search is in
`full-version-arbitrum-bridge-audit-search.v1.json`.

## Checks

- `npm run manifest`, `npm run check`, `npm run verify`: pass (75 protocol builds).
- Site check: `explorerSummaries()` for arbitrum-bridge gives same-code 304, earlier-version 62, not-compared 86,
  no-report 158, not-checked 0.
- Not run: the veersec Part 2 checkers (tp_gate / check_same_code / commit-roles). The new report documents are not in
  commit-roles.v1.json yet. Every quote was checked on its cited page of the held PDF text, every reviewed commit is a
  Project Targets / Scope commit, and every same-code file was compared at that commit.

## Open

- Second review (CONTRIBUTING step 3).
