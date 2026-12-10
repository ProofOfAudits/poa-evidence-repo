# Review 2026-12-10, group g4: status corrections

Brief: `REVIEW_BRIEF.md` of 2026-12-10, applying the owner-approved rules of 2026-12-09 (rule 1 diff-only reviews, rule 2
descent for "earlier version", rule 3 scope section only, rule 4 direct imports, rule 5 fix-review commits, rule 6
library diff audits).

Protocols: resolv llamapay swell pooltogetherv5 sablierlockup uma-oov3 angletransmuter entrypoint-v08 uniswapx-v2
pyth-core-evm stargate-v2 superformv1 usdt0 layerzero-v2 circle-cctp-v2 seaport-v16 polygon-pos-bridge
zerox-exchange-proxy silo. Base: main 77e4765 (release 83fc5fa0). Website code: veersec main 724497b8.

## How to reproduce

From a workspace holding `ev` (this repository, clean main) and `web` (veersec worktree): `python3 tools/apply.py`
restores every touched supplement from origin/main and applies all corrections; it ends with `rule2_pass`, which runs
the rule-2 descent check (GitHub compare) on every earlier-version credit of the 19 protocols. `tools/siteexport.sh`
runs the site's own `buildStatusMap` / `explorerSummaries` (throwaway vitest, deleted after) and `tools/cmp.py` writes
the table below and `function-diff.csv`.

## Results (site code, veersec main 724497b8)

Status counts before -> after. "Code not confirmed" counts the site groups not-compared, commit-not-public and inferred.

| Protocol | functions | same code | earlier version | code not confirmed | no report | not checked |
|---|---|---|---|---|---|---|
| resolv | 427 | unchanged | | | | 0 |
| llamapay | 26 | 19 -> 26 | 0 | 0 | 7 -> 0 | 0 |
| swell | 216 | unchanged | | | | 0 |
| pooltogetherv5 | 274 | 162 | 85 -> 60 | 0 -> 25 | 27 | 0 |
| sablierlockup | 86 | 86 -> 68 | 0 -> 7 | 0 -> 11 | 0 | 0 |
| uma-oov3 | 26 | 0 | 23 -> 22 | 0 | 3 -> 4 | 0 |
| angletransmuter | 112 | unchanged | | | | 0 |
| entrypoint-v08 | 25 | 24 -> 3 | 1 -> 22 | 0 | 0 | 0 |
| uniswapx-v2 | 10 | unchanged | | | | 0 |
| pyth-core-evm | 124 | unchanged | | | | 0 |
| stargate-v2 | 633 | unchanged | | | | 0 |
| superformv1 | 15234 | 1 | 14624 -> 14448 | 0 -> 176 | 609 | 0 |
| usdt0 | 131 | 74 -> 61 | 19 -> 31 | 8 | 30 -> 31 | 0 |
| layerzero-v2 | 378 | 234 -> 186 | 24 -> 49 | 34 -> 57 | 86 | 0 |
| circle-cctp-v2 | 155 | 105 -> 69 | 0 -> 30 | 0 -> 6 | 50 | 0 |
| seaport-v16 | 67 | 14 | 23 -> 0 | 0 -> 23 | 30 | 0 |
| polygon-pos-bridge | 428 | unchanged | | | | 0 |
| zerox-exchange-proxy | 512 | 91 | 100 -> 99 | 33 -> 34 | 288 | 0 |
| silo | 20994 | 17085 -> 16845 | 991 -> 941 | 1926 -> 2200 | 992 -> 1008 | 0 |

887 functions change status (`function-diff.csv`: protocolId, contractId, function, sourcePath, old, new, rule). The
other 61 protocols have a byte-identical `buildStatusMap` (sha256 compared with main). `npm run manifest`, `check`
and `verify` pass (80 builds, 98,968 callables).

## Corrections per protocol

Counts are bindings and credit rulings on main for the protocol (all supplement files), then violations by rule
(one per file and contract set).

- **llamapay** (1 binding): rule 3 x1. PeckShield's credit cited a finding listing; re-cited to the report's
  repository scope (page 4, LlamaPay/llamapay at 527ece9). The same scope covers LlamaPayFactory.sol and
  BoringBatchable.sol, identical at 527ece9: 2 "No report" misses, now same code (7 functions).
- **sablierlockup** (18 bindings): rule 5 x3 (Comptrollerable, LockupMath: changed after 7c9d5d4b in Cyfrin fix
  commits, compared with 7c9d5d4b -> earlier version); rule 6+2 x1 (ERC721: OZ 5.1 Phase 1 is a diff; OZ 5.0 Phase 3
  commit b027c35 does not descend to the release -> code not confirmed).
- **uma-oov3** (2 bindings): rule 3 x1 (MultiCaller.sol linked only inside a finding -> no report, audit-search entry).
- **entrypoint-v08** (5 bindings): rule 3 x4 (finding context lines re-cited to the Summary table, page 6); rule 5 x3
  (EntryPoint, StakeManager, SenderCreator changed between ed8a5c79 and the fix-check commit 57f9a8d7 in PRs the report
  names as fixes of no finding -> compared with ed8a5c79, earlier version).
- **uniswapx-v2** (2), **angletransmuter** (18), **pooltogetherv5** booster (2): rule 3 re-citations to the report's
  scope statement; status unchanged. Angle Swapper.sol: rule 5 checked (changes 9707ee4e..66bba3f5 are the listed
  mitigations).
- **pooltogetherv5** (64): rule 2 x2 (OZ 5.0 Phase 1 ERC20/ERC4626 at 99a4cfc: diverged, no main-line equivalent ->
  code not confirmed, 25 functions).
- **seaport-v16** (4): rule 2 x3 (Consideration and ReentrancyGuard 1.6 live in ProjectOpenSea/seaport-core, whose
  history does not contain 5de7302b; Conduit is Seaport 1.1, older than the reviewed 1.2 commit).
- **stargate-v2** (118): rule 1 x1 (CreditMessagingMintableBurnable: Zellic Patch Review is 'Only changes between
  1d37fcc...c2c9c7f'; same code now from UNH-IOL's full-scope review at c2c9c7fb); rule 2 x1 (TokenMessaging: the
  deployed version is older than the reviewed fecfeb2e). Status counts unchanged.
- **superformv1** (75): rule 3 x21 (Persoon and Friese credits cited finding pages; re-cited to their scope pages 1
  and 4, status unchanged); rule 2 x2 (OZ ERC20 declaration of the flattened aERC20.sol and lib ERC20.sol: OZ 5.0 Phase
  1 commit 99a4cfc diverged -> code not confirmed, 176 functions).
- **usdt0** (17): rule 3 x9 (Hexens finding contexts re-cited to the Scope, PR #934, which adds each file whole;
  Ackee Safe.sol re-cited to the Executive Summary scope); rule 4 x6 (Ackee lists five contracts 'with all imports
  (recursively)'; FallbackManager, GuardManager, ModuleManager, OwnerManager, StorageAccessible and
  NativeCurrencyPaymentFallback are not direct imports at eb93dbb -> Nethermind NM-0993 (Safe v1.3.0 line, 767ef36b)
  earlier version, NativeCurrencyPaymentFallback no report).
- **layerzero-v2** (32): rule 1 x4 (Paladin lzRead Differential Audit: 'All files ... compared between 80d5418 and
  main'; DVN.sol and MultiSig.sol fall back to Zellic EndpointV2 at 2d4d177d -> earlier version; ReadLib1002.sol and
  ReadLibBase.sol to Zellic's LZ Read assessment (added report, private monorepo commits) -> code not confirmed);
  rule 3 x2 (Level K per-file notes re-cited to the Introduction scope, page 2).
- **circle-cctp-v2** (17): rule 1 x7 (CCTP V2 scope marks seven files '(only diff with previously audited commit)';
  fallback ChainSecurity CCTP V1 assessment, added report, src folder at public 40111601: four same code, three
  earlier version); rule 6 x2 (OZ 5.6 diff audit; fallback OZ 5.0 Phase 2 at 8fff875: Proxy.sol earlier version,
  UUPSUpgradeable no descent -> code not confirmed).
- **zerox-exchange-proxy** (64): rule 2 x1 (Staking.sol: the deployed version is in neither 0x-monorepo nor
  0xProject/protocol). Consensys 0x v3 names files by SHA-1 instead of a commit; the rule-2 check resolved the reviewed
  commit from that hash and the other four credits descend.
- **silo** (207): rule 6 x3 (OZ 5.1 Phase 1 same-code credits withdrawn; the OZ 5.0 Phase 3 bindings remain:
  AccessControlEnumerable earlier version, ERC721 code not confirmed); rule 3 x2 (Nonces.sol named only in N-53
  'Typographical Errors' -> no report; Cantina Dynamic Kink Model re-cited to its Security Review Summary); rule 1 x3
  (Enigma Dark Silo V3 lists Silo.sol, SiloConfig.sol, SiloIncentivesControllerFactory.sol as 'Modified files' of the
  range d1827be...80ab80d); rule 5 x5 (Certora Defaulting and SiloCore v2 final commits carry release changes that fix
  no finding -> compared with the initial commits); rule 2 x7 (deployed versions older than, or diverged from, the
  reviewed commit). The rule-1 and rule-5 changes do not change any function's status (other same-code sources).
- **resolv** (18), **swell** (28), **pyth-core-evm** (15), **polygon-pos-bridge** (69): no violation. Polygon's
  flattened files were checked at declaration level (the Ownable declaration descends from dac5bccf).

## "No report" samples (5 largest files per protocol)

Each sample was searched in the protocol's held report texts and compared with its audit-search entry; Superform's
largest (ERC5115Form, ERC5115To4626Wrapper) also against the superform-core security-review folder and two further
public Superform reports (node.security v2, Macro A-1). Misses found: LlamaPayFactory.sol and BoringBatchable.sol (see
above). No other sample is named in a held report's scope.

## Completeness of deployment lists (`completeness.json`)

Scripted for every config's `deploymentSource`. Machine-readable Ethereum lists match the catalog plus `notIncluded`:
pooltogetherv5, stargate-v2, superformv1, zerox-exchange-proxy (chain 1), silo, pyth-core-evm (ethereum entries),
uma-oov3 (OptimisticOracleV3 entry), entrypoint-v08, angletransmuter, llamapay. seaport-v16, uniswapx-v2 and
polygon-pos-bridge leave only addresses that `notIncluded` names by category (earlier Seaport releases, Permit2 and
V1/V3 reactors, Polygon staking, tokens and FxPortal). sablierlockup: the one extra address is the comptroller passed
to the constructor. Checked by hand per chain section (`tools/rows.py`): resolv, usdt0 and circle-cctp-v2 (every
Ethereum row is in the catalog or in `notIncluded`); layerzero-v2 (every version-2 Ethereum entry of the LayerZero
metadata API is in the catalog; version 0/1 entries are LayerZero V1).

**Missed contract: swell.** The configured source (a Pendle README) names only swETH. Swell's swETH system also has a
RepricingOracle: proxy `0x289d600447A74B952AD16F0BD53b8eaAac2d2D71` (Sourcify: TransparentUpgradeableProxy,
implementation `0x3334C0D1FdcD972A6Dd1Cc0D79E9A602805A25F7` RepricingOracle), the only REPRICER and one of two BOT role
members of the AccessControlManager at block 26,392,435 (`getRoleMember`, ethereum.drpc.org). Cyfrin's audit scope lists
contracts/implementations/RepricingOracle.sol. Adding it needs a catalog rebuild, which this review may not do; it is
left for a swell catalog PR.

## Open points for the owner (not decided by the rules)

1. Zellic EndpointV2 (LayerZero): the full review was followed by 'a final review of all changes up to commit
   2d4d177d ... to ensure that the code of the deployed contracts was fully audited' (page 5). Kept as reviewed at
   2d4d177d (the same-code credits of 17 files stand).
2. Hexens (USDT0, PR #934) and Certora Aggregator and Manageable Oracle (Silo, PR-1746/PR-1748) name pull requests as
   their scope commits. Kept as whole-file reviews: every Hexens file is added whole by PR #934, and Certora lists the
   files and states 'a manual audit of all the files in scope'.
3. Enigma Dark 'Best-Efforts Security Review: Silo v2 Core' (c6eb7cc7) says it 'focused on validating recent fixes and
   updates' while also doing 'an in-depth pass over critical components'. Kept as full scope.
4. Sablier Cantina: f9c14e2f is treated as the fix check (rule 5) although the report says the team 'reviewed ...
   holistically on commit hash f9c14e2f'.
5. Rule 2 when the deployed version is older than the reviewed commit (Silo ShareCollateralToken on 107 contracts,
   Stargate TokenMessaging, Seaport Conduit): treated as no descent (code not confirmed).
6. OpenZeppelin PR-branch audit commits (5.0 phases at 8fff875, b027c35) that are not ancestors of a release: treated
   as descent when a main-line ancestor of the deployed version holds the reviewed file unchanged
   ("descends-equivalent"); otherwise no descent.
7. Release audits of a later OpenZeppelin major version naming an older deployed file (PoolTogether ERC20.sol and
   ERC20Permit.sol 4.9.x vs the OZ 5.0 audit; USDT0 hardhat-deploy OZ 4.x proxies vs OZ 5.0 Phase 2) are not bound;
   binding them would give "code not confirmed". This is a convention across all groups.
8. Resolv MixBytes stUSR: the reviewed commit 29416880 is read from a third-party public copy
   (kevinkuo0320/resolv-contracts-public); kept, since the commit id fixes the content.
