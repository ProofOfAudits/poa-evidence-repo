# #9 Euler V2 (Ethereum): review and completion

Ethereum mainnet block 26,392,435. Draft, work in progress.

## Scope of this PR

1. Completeness: every contract the included Euler code calls at the pinned block (oracle adapters behind the
   EulerRouters, hook targets, IRMs outside the factory classes, vault oracles that are not routers), checked against
   the address book (euler-interfaces addresses/1) and Euler's own deployed-code reports (euler-interfaces verify/1.md).
2. The consolidated rules of 2026-12-21 (veersec docs/evidence/rules-2026-12-21; they restate the owner-approved rules of 2026-12-09 (rule 1 diff-only reviews, rule 2 descent, rule 3 scope section only,
   rule 4 direct imports, rule 5 fix-review commits, rule 6 library diff audits) applied to the existing Euler
   bindings, which date from 2026-11-21 and were not yet reviewed under them).
3. Reports on docs.euler.finance/security/audits and /security/earn-audits checked against the held reports.

## Done

- Vault configuration read on drpc and mevblocker at the pinned block (897 BeaconProxy vaults, 0 disagreements).
- Router configuration: 187 EulerRouter emitters of ConfigSet/FallbackOracleSet, 1,262 state reads (0 disagreements);
  786 oracle addresses reached (172 routers, about 614 adapters of about 45 kinds).

- Part 2: the consolidated rules of 2026-12-21 (veersec docs/evidence/rules-2026-12-21) applied to the 1,234
  functions (docs/reviews/2026-12-21-euler): 209 functions change status; same code 243 -> 224, earlier version
  635 -> 661, code not confirmed 80 -> 87, no report 276 -> 262, not checked 0. Other protocols byte-identical. The
  four status checkers pass with FAIL 0 (veersec branch kiro/evidence-rules-2026-12-21).

- Part 1, enumeration (docs/protocol-status/euler/completeness/missing-contracts.json): the 897 vaults and 187 router
  emitters reach 1,058 contracts at the pinned block; 402 are in the build (routers, IRMs and vault classes), 656 are
  not. Of the 656: 298 are verified on Sourcify, 206 have the runtime of a verified sample outside its immutables
  (108 classes), 152 have no verified source and no verified twin. Most are euler-price-oracle adapters (CrossAdapter,
  PendleUniversalOracle, FixedRateOracle, ChainlinkOracle, PythOracle, RateProviderOracle, ...); the rest are
  third-party oracles and hook targets configured per vault (Pareto, InfiniFi, Rigoblock, Cork, Curve/Yearn wrappers,
  Keyring and Idle hooks, test and mock adapters).
- Address book (euler-interfaces addresses/1 at 0ea27dc, unchanged up to the pinned block) and Euler's deployed-code
  report (euler-interfaces verify/1.md, 23 contracts in scope): every listed address is in the build.

- Part 1, build: `completeness/gen_config.py` adds 74 entries to `scripts/catalog-sources/euler.json` (154 contracts and
  54 enumerations in total). Build euler-ddbd443b: 1,838 functions (1,234 before, 604 added in 74 contracts of Euler
  code, rule D1). Included: the 455 Euler-owned contracts of the 656 (euler-price-oracle adapters, Euler hook targets,
  IRMs). Left out (D2, in notIncluded): 49 third-party contracts (other projects' oracles and hooks configured per
  vault) and 152 contracts without verified source and without a verified same-code twin. `npm run check` and
  `verify` pass. The 1,234 earlier functions keep their status; the other 171 protocols are byte-identical.
- Statuses for the new functions (docs/reviews/2026-12-21-euler, section "Part 2"): same code 285, earlier version
  238, code not confirmed 21, no report 60 (each with an audit-search entry). Euler in total: same code 509, earlier
  version 899, code not confirmed 108, no report 322. The four status checkers pass with FAIL 0.
- Part 3: the reports of the euler-price-oracle and evk-periphery audits/ folders checked against the held reports (`completeness/new-reports.json`): 3 added; 5 cover no file in the build;
  Enigma Dark's PendleUniversalOracle review is a diff of a file that existed at its base (S4), so it is not linked.

## Open

- Second review (2026-12-22): its blocking and should-fix findings are fixed (review README, "Part 2"); approval of the
  fixed version is open.
- Owner points 1 to 5 in docs/reviews/2026-12-21-euler/README.md (new: RedStone's own audits for its vendored files).
