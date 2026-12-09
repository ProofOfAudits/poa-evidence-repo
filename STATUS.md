# Tokemak Autopilot (#59): status

Ethereum block 26,392,435. Instance-class build (option B, Kiro's decision of 2026-12-09). One sample contract per implementation; every docs and registry address is an instance of its class, and each instance's runtime is read on two providers.

## Result

- Catalog `data/catalog/tokemak-9e8f346edf39677f.json`: 146 contracts, 3,220 callables, 7,527 source nodes.
- Statuses, from the website's `explorerSummaries()` (site check, 2026-12-09):

| Status | Callables |
|---|---|
| Audited, same code | 953 |
| Audited earlier version, code changed | 1,589 |
| Audit found, code not confirmed | 17 |
| No report found yet | 661 |
| Not checked | 0 |

- `npm run manifest`, `npm run check` and `npm run verify` pass. The verifier now covers 75 protocols and 79 pinned-state extensions.

## Official list and completeness

Official list: Auto Finance (formerly Tokemak) docs, "Contract Addresses", Eth Mainnet tab, https://docs.auto.finance/developer-docs/contracts-overview/contract-addresses.md (read 2026-12-09, sha256 299632258f4761d39b875080af0f65d956cbce3e0a3fbb86e2ebf07ef353dec6). It has 157 unique addresses. The build also enumerates DestinationVaultRegistry.listVaults() (177) and AutopoolRegistry.listVaults() (11) at the pinned block. Together that is 311 unique addresses. `docs/protocol-status/tokemak/inventory/accounting.json` gives each address with how it is accounted for:

| List | Catalog contract | Clone instance (EIP-1167) | Enumerated instance | notIncluded |
|---|---|---|---|---|
| Docs, 157 | 68 | 81 | 3 (rewarders) | 5 |
| Destinations, 177 | 0 | 157 | 0 | 20 |
| Autopools, 11 | 0 | 4 | 0 | 7 |

Instance representation:
- **EIP-1167 clones (224).** `pinned-state-tokemak-2026-12-09-clones.json` has `eth_getCode` of every clone on mainnet.gateway.tenderly.co and rpc.mevblocker.io. That covers the docs entries, the registry destinations and autopools, each destination's getStats() and each autopool's autoPoolStrategy(). `tools/add-clone-instances.mjs` records each clone under its template's `eip1167Instances`; no callables are duplicated. `scripts/verify-function-catalog.mjs` checks each member: the two-provider read, the canonical EIP-1167 runtime naming the template, the recorded hash, and that no clone is listed twice.
- **Rewarders.** Instance classes over enumerations with maps: 177 destination rewarders (rewarder() of each DestinationVaultRegistry member) and the autopool rewarders. Every member matches a Sourcify-verified sample outside its immutable ranges; capture checks this on two providers.
- **Contracts the included code reads** are included. These are the current SystemRegistry systemSecurity() and swapRouter() (both differ from the docs entries), TOKE, the strategy templates, the factories and the destination stats contracts.

Left out (`notIncluded` in `scripts/catalog-sources/tokemak.json`, each with its reason):
- **No verified source.** Sourcify 404 and Blockscout partial or none; source submissions are not allowed. This covers:
  - the SiloMainnetDestinationVault template 0x679d6fa2… (5 clones)
  - the HoldTokenCalculator template 0x076f94ef… (4 clones)
  - UpgradeableAutopoolFactory 0x90f74abb…, 0x866cf49b… and 0x2567c995…
  - the four ProxyAdmins
  - three stats contracts (ZeroCalculator 0x3818d369…, used by 57 destinations; WrapZeroCalculator 0x35d30581…; 0x8cccdb90…)
  - 23 linked libraries
- **Calls a library without verified source.** The shared builder requires every library a callable reaches to be a verified catalog contract. The following contracts have verified source but reach one of those libraries, so they are left out with the library named:
  - the four AutopoolETH proxy implementations, and with them the seven TransparentUpgradeableProxy autopools (autoUSD, autoDOLA, siloUSD, anchrgUSD and three registry-only autopools)
  - the destination templates BalancerAuraDestinationVault 0x5f134958…, BalancerV3AuraDestinationVault 0x04697655… and 0x34d81fc5…, and ERC20DestinationVault 0x8b025dd2… (15 clones)
  - UpgradeableAutopoolFactory 0x2b2ca9b7…
  - five library versions, plus 20 libraries that only those contracts linked
- **Not Tokemak code:** the SystemRegistry owner Safe, WETH and the external pools and feeds.
- **Outside the version boundary:** registry calculators that are neither on the docs list nor a destination's getStats(), and the extra rewarders of destination rewarders.

## Audit evidence (`data/supplements/full-version-tokemak.v1.json`, `full-version-tokemak-audit-search.v1.json`)

Reports were downloaded from the Auto Finance "Security and Audits" page and hashed:

| Report | sha256 | Scope (page, quote) | Reviewed commit |
|---|---|---|---|
| Hexens, May 2024 | e47583b4… | p.6 "The analyzed resources are located on: https://github.com/tokemak/v2-core/tree/4a5746b9…"; p.5 "This audit covered all core smart contracts of Tokemak Autopilot" | p.6 fixes at 7e29c070, validated (p.5). Public in Tokemak/v2-core-pub. |
| Hexens, July 2024 | f6a87e19… | p.5, v2-core 4138bd22 | Review of the changes only. Not used for credit. |
| Hexens, December 2024 | 65dd4cbd… | p.5, v2-core b1c44a19 | Not public |
| Hexens, March 2025 (autoUSD) | f31ec383… | p.5, v2-core 9e3ce2fd | Not public |
| Halborn, September 2023 | 30dfa73f… | p.21 "Every smart contract under /src folder is considered in scope" (eight exceptions) | 62445b8e (public) |
| Sherlock, contest 101 (Jul 17 - Aug 29, 2023) | 943e73ae… | p.2: repository and commit 62445b8e; detailed scope in the contest details | 62445b8e |
| Certora, LMPStrategy | 251c6996… | LMPStrategy only | — |
| Halborn, November 2022 (accTOKE) | 3ced1be6… | p.10: AccToke.sol and Staking.sol only | 7dd64ad9 / 414ad20d |

Hats.Finance: the docs page for the Hats competition embeds the Certora FV report (github.com/Certora/tokemak-v2-core-fv). No Hats report document was found, so none is credited.

Rules applied, per defining file (path plus deployed sha256); `tools/gen-supplements.py` applies them and `inventory/compare.json` holds the comparisons:
- **src/ files present at 7e29c070.** They are credited to Hexens May 2024 at that commit.
  - Identical file, or identical statements: Audited, same code.
  - Otherwise: Audited earlier version (creditRuling weak/earlier-version).
- **Files Hexens December 2024 or March 2025 refer to in a finding.** These are src/swapper/SwapRouterV2.sol (Dec 2024, p.10) and src/stats/calculators/base/BalancerV3StablePoolCalculatorBase.sol (Mar 2025, p.10). The repository is in scope but the commit is not public, so they are "Audit found, code not confirmed".
- **No report found yet** (47 search entries, each listing the 9 reports checked):
  - src/ files not present at any public reviewed commit and not named by the later reports
  - the flattened AutopoolMainRewarder.sol (0.8.26)
  - the OpenZeppelin 4.8.x and 3.4.0 files, for which OpenZeppelin published no release audit of these versions, and which the Tokemak reports exclude
  - TOKE (contracts/token/Toke.sol, Tokemak v1)

## For Kiro (re-running)

- `scripts/catalog-sources/tokemak.json`. The order to regenerate it is `docs/protocol-status/tokemak/tools/gen-config.py`, then `exclude-unlinked.py` with the build log, then `fix-links.py`. It is committed as used.
- **Pipeline.**
  1. `prepare-catalog-collection.mjs --only tokemak`, then compile (180 snapshots, or 146 after exclusions).
  2. `capture-catalog-state.mjs --only tokemak --endpoint https://mainnet.gateway.tenderly.co --batch 3 --concurrency 1`. drpc refuses batches above 3 and was rate-limited; one capture at batch 5 hit transient Tenderly internal errors, and a retry passed.
  3. `build-function-catalog.mjs --only tokemak`.
  4. `docs/protocol-status/tokemak/tools/capture-clones.mjs <col> inventory/clones.json`, then `add-clone-instances.mjs <catalogDir>` run from the frontend scripts folder. It recomputes buildId, index and manifest.
- The verifier change in `scripts/verify-function-catalog.mjs` adds the `eip1167Instances` check and the `tokemak` id. The website builder itself is unchanged.
