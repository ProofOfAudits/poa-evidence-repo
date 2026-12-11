# Review 2026-12-10: Aave V3 status corrections

Owner-approved rules of 2026-12-09 applied to `aave` (first protocol of the remaining review, done one protocol at a
time). Base: main 922a117. Tools: `tools/run.py aave` (with `fixes.py`; framework from the g4 review), `tools/missed.py`.

## Result (site code, veersec main)

| Protocol | functions | same code | earlier version | code not confirmed | no report | not checked |
|---|---|---|---|---|---|---|
| aave | 1640 | 376 -> 362 | 566 -> 560 | 89 -> 109 | 609 | 0 |

34 functions change (`function-diff.csv`). The other 79 protocols have a byte-identical `buildStatusMap`.
`npm run manifest`, `check` and `verify` pass.

## Checks and corrections

About 60 reports and 950 bindings. The release reviews v3.3 to v3.7 and Certora's V3.8 list whole files in their scope
sections (full scope).
- Rule 1: ChainSecurity V3.8 ('the change between v3.7 release and Version 1', 'the delta on top of Version 1') and Tomer
  V3.8 ('the reviewed change is limited to the guard addition') are diff reviews: their same-code credits on Pool.sol and
  PoolInstance.sol are withdrawn. No status changes: Certora's V3.8 assessment lists both files.
- Rule 3: DefaultReserveInterestRateStrategyV2.sol is named only in findings of Certora v3.3 (page 10) and Sherlock v3.3
  (L-1); neither scope list has it. Same code -> earlier version (14 functions). GHO Sigma Prime GhoToken credit re-cited
  from finding GHO-03 to the Security Assessment Summary (aave/gho at the listed commits).
- Rule 5: same-code credits at a later commit than the report's first reviewed commit, where the file also changed in a
  commit the report does not name as a fix: MixBytes v3.5 MathUtils.sol (a1ef7c31, 05b185f9), Certora and MixBytes v3.6
  VariableDebtToken.sol (0e4bedf6). VariableDebtToken stays same code through Savant v3.6: its only change after
  Savant's commit e34aaaa8 is 0e4bedf6, the fix of Savant's Issue 6.
- Rule 2: no descent for StataTokenFactory, BaseImmutableAdminUpgradeabilityProxy, VariableDebtTokenMainnetInstanceGHO,
  BaseParaSwapAdapter, ParaSwapRepayAdapter (deployed version not in public history) and for 4 of 8 contracts of
  IncentivizedERC20. Certora's CAPO Precision report (8770fa91) is newer than the deployed CAPO adapters; its no-descent
  credit is withdrawn because the CAPO 02/24 report (aa4b9cae) gives a descending earlier version.

## Missed contracts and reports

- Deployment list (bgd-labs/aave-address-book AaveV3Ethereum.sol): every address is in the catalog or covered by a
  `notIncluded` category (reserve token, stata and legacy static aToken proxies as proxy classes, underlyings, oracles).
- Missed-report check over the 133 files not at same code: no held report names one of them in its scope. The
  candidates were files of the same name in another repository (aave-token-v3 AToken and EIP712Base, GHO's
  ScaledBalanceTokenBase, Certora v3.3's aave-v3-origin BaseParaSwapAdapter versus the deployed debt-swap adapter, 58
  statements apart and not in its history).

## Open points

1. MixBytes "Re-audit Commit" entries are treated as fix checks (rule 5), like Spearbit's fix-review commit in g4.
2. OpenZeppelin 5.0 scope lists are not bound to Aave's vendored OpenZeppelin 2.x/3.x files (convention, see g4).
