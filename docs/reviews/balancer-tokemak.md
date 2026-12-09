# Independent review: Balancer V3 and Tokemak Autopilot

Reviewed on main at `da6140c` (release `469dcaee…`, 80 protocols), read-only. No evidence edited, nothing pushed to main, no Sourcify submissions.
Scripts and raw results are in `docs/reviews/balancer-tokemak-data/` (`scripts/check_bindings.py`, `scripts/check_catalog.py`, `scripts/corrections.py`).
The per-function list of every status change proposed here is `balancer-tokemak-data/status-corrections.csv` (1,381 rows, all Tokemak).

Method, both protocols:

1. Downloaded every report from its recorded URL, checked sha256, extracted text with pypdf 7.3.1 and checked each citation quote (whitespace-insensitive) on the cited page, and read the page to confirm it is a scope section.
2. For every binding: fetched `repoPath` at `reviewedCommit` from the public repo (full clones), compared it with the deployed file in `data/catalog/sources` for every listed contract, using the site rule (comments, whitespace, pragma, licence; then imports). For "differs", searched the whole repo history for the deployed version and checked whether the reviewed commit is its ancestor.
3. Reconciled every published function status (`/explorer/functions/status/<id>/<contract>`, all 93 + 146 contracts) with the binding that the site cites for it.
4. Searched for reports naming the "No report found yet" files.
5. `eth_getCode` at block 26,392,435 (`0x192b773`) on eth.drpc.org and Tenderly for 10 seeded-random contracts per protocol, plus 10 EIP-1167 instance members (Tokemak).

---

## Balancer V3 — verdict: CORRECT (evidence notes only)

**Bindings checked 143/143. Credit rulings 57/57. Published function statuses reconciled 2,363/2,363** (1,408 same code, 763 earlier version, 166 not confirmed, 26 no report).

### Reports (12/12 verified)

All 12 sha256 match the recorded value; no re-rendering. All 143 citation quotes are on the cited page, in a scope section (Project Scope / Project Overview contract list, Security Review Summary, Scope Phase N). Every recorded reviewed commit is printed in its report (Cantina `73708b75` p.4, Certora `fd1c3712` p.4, `2d6ae6a` / `68cc540` / `d32067a7` / `06b7d84` / `cff1803` + `1726262` p.3, OZ phases `99a4cfc` p.6, `8fff875`/`b027c35` p.7, `b5a3e69` p.9, OZ `d4b2e98` p.4, `f6fea857` p.5, `68e4095` p.5, OZ Balancer V2 `1cb36eb…` p.4).

### Bindings

My independent comparison agrees with every recorded `codeMatch` state and every resulting status. One apparent mismatch was a limit of my checker: `contracts/vault/Authorizer.sol` was renamed from `contracts/authorizer/Authorizer.sol`; I verified by hand that the deployed file is identical to `contracts/vault/Authorizer.sol` at `47825b3b` and that `1cb36eb5` is its ancestor, so "Audited earlier version" is right.

### Wrong statuses

None found.

### Evidence notes (no status change)

- **Reports in the monorepo `audits/` folder that the build did not use**: Certora 2025-02-07 (MEV Tax Hook, `767a6a1`), Certora 2025-02-17 (LBP, `12f2c3d`), Certora 2025-09-08 (nested-pool functions of CompositeLiquidityRouter, `64ed31e`), Certora 2025-09-10 (EclpLPOracle, `64ed31e`), Spearbit 2024-10-04 (`ed437cf6`), Cantina 2024-12-17 (competition, `14782366`), Trail of Bits 2024-12-11 and Certora 2024-09-04. I compared every non-"same code" binding with the file at each of these commits, restricted to each report's own scope list. None changes a status.
  - Certora LBP lists `pkg/pool-weighted/contracts/lbp/LBPool.sol` and `LBPoolFactory.sol` (p.3). `12f2c3d` exists only as a PR-branch commit (fetchable by SHA, not on any branch). For LBP v1 the deployed files differ by 18 (LBPool) and 2 (LBPoolFactory) statements, and `12f2c3d` is not an ancestor of the deployed version (squash merge #1260). "Audit found, code not confirmed" stays. The note for bindings 66, 67, 110 and 111 would be more accurate if it cited Certora LBP rather than only the later Certora 2026-01 review.
- **OpenZeppelin diff audits used for same-code credit.** `ERC165.sol` (OZ v5.4, bindings 139–141), `ERC20Permit.sol` (OZ v5.4, binding 90) and `EIP712.sol` (OZ v5.6, bindings 91–95) are credited from diff audits. In those diffs the files changed only in comments or pragma (`git diff e4f7021 f6fea857`, `c64a1ed 68e4095`), so the diff audit reviewed no code in them. The status is still supported:
  - ERC165 is also same code as OZ v5.0 Phase 3 at `b027c35`, a full audit. Cite that instead.
  - ERC20Permit and EIP712 differ from the v5.0 phase commits only by renamed constants and errors. OZ v5.0 p.12 says these naming changes were made "during the fix review". I suggest adding that sentence to the note.
- `@openzeppelin/contracts/access/Ownable.sol` and `ERC20.sol` show "Audit found, code not confirmed". That is correct: the OZ v5.0 phase commits were squash-merged and are not ancestors of v5.0.0.

### No report found yet (3 files exist, all 3 checked; there are not 10)

`contracts/lib/openzeppelin/AccessControl.sol` (V2 Authorizer, 8 fns), `AggregatorRouter.sol` (8), `AggregatorBatchRouter.sol` (10). I searched the text of all 11 Balancer V2 reports, all 16 V3 monorepo reports, both ReCLAMM reports and the OZ releases for these names. The only hit is Certora V2 2021-04-22 p.9, which names `AccessControl.sol` inside a finding ("Unused functions in helper libraries"). Its stated scope is the Vault (p.1). No misses found. I did not search firm websites beyond these repos.

### Catalog

Block hash at 26,392,435 equals `snapshotHash`. 10/10 sampled contracts: `keccak(eth_getCode)` from two providers equals both `runtimeHash` and `onchain.runtimeHash`. The catalog has no instance classes for Balancer V3. Results are in `catalog-onchain.json`.

---

## Tokemak Autopilot — verdict: FIXES NEEDED

**Bindings checked 113/113. Credit rulings 46/46. Published function statuses reconciled 3,220/3,220.** Of these, 1,381 function statuses should change (CSV). Totals now and after the fixes below:

| status | now | after fixes |
|---|---|---|
| Audited, same code | 953 | 901 |
| Audited earlier version, code changed | 1,589 | 573 |
| Audit found, code not confirmed | 17 | 1,079 |
| No report found yet | 661 | 667 |

### Reports (3/3 verified, plus 4 not in the evidence)

- All three sha256 match (Hexens May 2024 `e47583b4…`, Dec 2024 `65dd4cbd…`, Mar 2025 `f31ec383…`); no re-rendering. The Google Drive files were fetched through `drive.usercontent.google.com`.
- The scope quotes are on the cited pages (May p.6, Dec p.5, Mar p.5, each in the SCOPE section). The PDF text layer splits each sentence from its URL ("The analyzed resources are located on: / The issues … fixed in the following commit: / URL / URL"), so the recorded quote is a reassembly of two runs on the page, not a contiguous string. The content is correct.
- **The Hexens fix commit `7e29c070`.** The May 2024 report covers May 6 – July 22, 2024 (p.7). It names `4a5746b9` as the analysed commit, which is not public, and `7e29c070` as the commit where the issues were fixed (p.6). p.5 says all issues were "fixed or acknowledged by the development team and consequently validated by us". That validates fixes. It does not say Hexens re-reviewed the whole tree at `7e29c070`. Three facts limit how far `7e29c070` can be trusted as "reviewed":
  1. Hexens' July 2024 follow-up report (not in the evidence; sha `f6a87e19…`, p.5) reviewed the updates at `4138bd22` (28 Jul 2024; review 29 Jul – 20 Aug), with fixes at `41922dfe`. `4138bd22` → `7e29c070` → `41922dfe` is one ancestor chain.
  2. Between `4138bd22` and `7e29c070`, 51 files under `src/` changed (+1,069/−386). New files were added: `SystemSecurityL1.sol`, `SystemSecurityL2.sol`, `PointsHook.sol`, `SequencerChecker.sol`, `AuraL2Calculator.sol`. `SystemRegistryBase.sol` gained `setContract` and the unique-contract registry. Neither Hexens report names any of these.
  3. Hexens' own Sep 2024 report (not in the evidence; sha `0aa4cbdd…`, p.11, finding toke3-16, **Critical**) says the `getReward` access-control bug in `DestinationVaultMainRewarder` "was erroneously added … in commit c5c1cf1 … on July 30 2024", and that the issue "was outside the main audit scope". `c5c1cf19` lies inside `4138bd22..7e29c070`.

  **Judgement:** `7e29c070` is a valid reviewed commit only for files that are unchanged since `4138bd22` or whose changes are fixes. It is not valid for files whose changes came from feature commits or from `c5c1cf19`.

### Wrong statuses (all in `status-corrections.csv`; binding numbers index `bindings[]` in `full-version-tokemak.v1.json`)

**T1. A false "same code": DestinationVaultMainRewarder at `0xaa617b6a58b5c33d49041d9d856c396c7d1eb967`** (binding 51; also bindings 8 and 12 for the same contract). The deployed `getReward` contains `if (msg.sender != account && msg.sender != recipient)`. That is the exact line Hexens reported as Critical toke3-16 in Sep 2024, introduced by `c5c1cf19` after the reviewed commits. The site shows "Audited, same code".
- Correct status: "Audited earlier version, code changed", relative to `4138bd22`.
- The note should state that Hexens later reported this code as vulnerable.

**T2. Files changed between the Hexens July review commit `4138bd22` and `7e29c070` by non-fix commits** (180 functions, "Audited, same code" → "Audited earlier version, code changed"). The deployed file equals `7e29c070`, which descends from `4138bd22`.

| binding | file | fns | commits after `4138bd22` |
|---|---|---|---|
| 51, 49, 8, 12, 92 | DestinationVaultMainRewarder, AutopoolMainRewarder, MainRewarder, AbstractRewarder, AutopoolDebt | 5, 5, 27, 72, 1 | `c5c1cf19` (+ `ca074be4`, `68ba4115` chores) |
| 4 | SystemRegistryBase.sol | 46 | `1d8a508a`, `65e654b3` (new `setContract` / unique contracts), `7daee9ac`, `dd78e8ba` |
| 68, 95 | SystemSecurity.sol, Pausable.sol | 5, 3 | `b20bdbdd` "feat: L2 System Security", `d11a509f` |
| 77, 82, 63 | ChainlinkOracle, BaseAggregatorV3OracleInformation, BaseOracleDenominations | 2, 6, 4 | `b20bdbdd` (errors moved to `Errors`) |
| 32 | AuraCalculator.sol | 4 | `519b5a57` (function made `virtual`) |

I kept "same code" for LiquidationRow, PriceReturn, DestinationVault (binding 24), IncentiveCalculatorBase, AutopoolETH and AutopoolFees. Their changes after `4138bd22` are fixes for named findings (toke-13, toke-25..31, safe-total-supply, positive-price recoup) plus mutability or natspec tweaks. If you want the strict rule (credit only files unchanged since `4138bd22`), those six move to "earlier version" too (291 more functions).

**T3. Files that exist at no public review commit** (6 functions → "No report found yet", which is the existing generator rule for the private Dec 2024 / Mar 2025 commits):
- `PointsHook.sol` (binding 64): 4 fns, now "same code".
- `SystemSecurityL1.sol`: binding 90 (1 fn, now "same code") and binding 91 (1 fn, now "earlier version").

Neither file exists at `4138bd22`, and both were added by feature commits (`6d1eed48`, `b20bdbdd`).

**T4. Under-credited by the comparator** (133 functions, "earlier version" → "Audited, same code"). Bindings 0, 2, 3 (SecurityBase), 17 (PeripheryPayments), 20 (AutopoolETHStrategy, 51 fns), 67 (EthPerTokenSender), 84 and 86 (SystemComponent), 88 (BalancerUtilities), 94 (Multicall) and 107 (BaseStatsCalculator) differ from `7e29c070` only by `pragma 0.8.17` → `^0.8.24` and line-wrapped signatures. `gen-supplements.py compare()` diffs stripped lines, so a wrapped signature counts as changed statements. Under the site rule they are same code, and all 11 files are unchanged between `4138bd22` and `7e29c070`.
- Fix: compare with the shared `norm.py` (comments, whitespace, pragma, licence, imports), as the Balancer build does.

**T5. "Earlier version" with no provable lineage** (1,062 functions → "Audit found, code not confirmed"). In 16 bindings the deployed file differs from `7e29c070` and the deployed version exists nowhere in the public `Tokemak/v2-core-pub` history (last public commit `de163d5a`, 2024-10-16):
- binding 5 AutopilotRouter
- bindings 7, 11, 22, 48: MainRewarder, AbstractRewarder, ExtraRewarder, AutopoolMainRewarder
- binding 9 MessageProxy
- binding 18 BalancerAuraDestinationVault
- bindings 23, 25, 26, 27, 28: DestinationVault, 842 fns
- binding 52 AutopilotRouterBase
- binding 53 SystemSecurity
- binding 83 Lens
- binding 101 SwapRouter

`gen-supplements.py` marks every differing file "earlier version" without an ancestry check. 14 of the 16 use `pragma ^0.8.24`, which never appears in the public repo. That strongly suggests later private development, but descent from `7e29c070` cannot be shown. The closest public commits are in `tokemak-unmatched.txt`. This is a strict-definition fix with low risk: the label does not claim the deployed code was audited. If you prefer to keep "earlier version" by inference, the notes should say the lineage is inferred.

### "No report found yet" sample (10 files)

MorphoDestinationVault, FluidDestinationVault, SiloMainnetDestinationVault, BalancerV3GaugeDestinationVault, CurveConvexDestinationVaultV2, AaveV3StataDestinationVault, AutopoolStrategyHooks, PxETHEthOracle, OZ `AccessControlEnumerable.sol` (identical v4.5–v4.9.x) and `contracts/token/Toke.sol`.

- None of these names appears in any Hexens report (May, July, Sep 2024, Dec 2024, Mar 2025, Jun 2026), in OZ's v4.9 audit scope (pp.5–6), or in the OZ 2022 ERC4626/Checkpoints audits. The OZ v4.8 and v3.4 claims hold. Tokemak v1 has no public audit of `Toke.sol`. A Dec 2021 Tokemak post mentions Trail of Bits and Omniscia audits of the newer reactor contracts; I found no public report.
- **Reports missing from the audit-search `reports` list:** Hexens July 2024 follow-up (`4138bd22`/`41922dfe`, public commits, scope "changes to existing smart contracts and the newly introduced smart contracts"); Hexens Sep 2024 AccToke migration + oracles (`340875a6`/`6e1c032b`); Hexens Jun 2026 ExitDestinations (`ae903f4e`, PR #1076; names AutopoolETH, AutopoolFees, AutopoolDebt); and the Hats.finance / Certora FV page (Feb–Mar 2024). The first two are in `Hexens/Smart-Contract-Review-Public-Reports@31c3241e`. None names a sampled file, but they should be listed.
- **Possible miss, owner decision:** Hexens Mar 2025 (autoUSD, 3–25 Mar 2025, repo `v2-core` at private `9e3ce2fd`) says it "introduced … new destination vaults" and has findings on the hooks framework (toke5-8, toke5-9: `MinTimeGapHook`, `NavLookbackHook`, `LstPriceHook` `_onUnregistered`). These contracts were deployed on 11–12 Mar 2025, during that review: AutopoolStrategyHooks `0x88e91d0a…`, BalancerV3GaugeDestinationVault `0x68442442…`, CurveConvexDestinationVaultV2 `0x10b45936…`, CurveGaugeDestinationVault `0x3c5be46e…`, ERC20DestinationVault `0xb6b90d60…` and ZeroCalculator `0x88761cc8…` (`tokemak-noreport-dates.txt`). The May 2024 credit uses the same repository-level scope, so "Audit found, code not confirmed" (Hexens Mar 2025) is the consistent status for at least AutopoolStrategyHooks. The current rule (file must be named in a finding) is stricter and leaves them as "No report found yet".

### Catalog

Block hash matches `snapshotHash`. 10/10 sampled contracts match `runtimeHash` on two providers. 10/10 sampled EIP-1167 members (from 224 members of 51 classes) hash to the recorded member `runtimeHash`, and the implementation address embedded in the clone equals the class sample address. No catalog problems found.

### Exact fixes (Tokemak)

1. `gen-supplements.py`: replace `compare()` with `norm.compare` (T4).
2. Add the Hexens July 2024 follow-up (`f6a87e19…`, scope p.5, reviewed `4138bd22`) as a report. Credit "same code" from `7e29c070` only if the file is unchanged since `4138bd22` or the delta is fix-only (allow-list: LiquidationRow, PriceReturn, DestinationVault, IncentiveCalculatorBase, AutopoolETH, AutopoolFees). Otherwise bind to `4138bd22` with weak/earlier-version (T1, T2).
3. Files absent at `4138bd22` that no report names (PointsHook, SystemSecurityL1) get an audit-search entry instead of a binding (T3).
4. For the 16 bindings in T5, require an ancestry check before writing weak/earlier-version. Where the deployed version is not in the public repo, drop the earlier-version ruling so the status becomes "Audit found, code not confirmed".
5. Add the four missing reports to `SEARCHED`, decide on the Mar 2025 repository-level scope, and add a known-issue note on `0xaa617b6a…` (toke3-16).
