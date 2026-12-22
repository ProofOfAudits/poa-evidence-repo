# #9 Euler V2 (Ethereum): review and completion

Ethereum mainnet block 26,392,435. Draft, work in progress.

## Scope of this PR

1. Completeness: every contract the included Euler code calls at the pinned block (oracle adapters behind the
   EulerRouters, hook targets, IRMs outside the factory classes, vault oracles that are not routers), checked against
   the address book (euler-interfaces addresses/1) and Euler's own deployed-code reports (euler-interfaces verify/1.md).
2. The owner-approved rules of 2026-12-09 (rule 1 diff-only reviews, rule 2 descent, rule 3 scope section only,
   rule 4 direct imports, rule 5 fix-review commits, rule 6 library diff audits) applied to the existing Euler
   bindings, which date from 2026-11-21 and were not yet reviewed under them.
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

## Open

- Part 1, build (in progress): `completeness/gen_config.py` adds 74 entries (455 contracts of Euler code, rule D1) to
  `scripts/catalog-sources/euler.json`; 49 third-party and 152 unverified contracts go to notIncluded (D2). Prepare and
  compile pass; the two-provider capture is running. Oracle and hook reports to bind: `completeness/new-reports.json`.
- (was) add the 108 classes to the catalog (catalog-sources/euler.json instance classes with static member
  lists, prepare, compile, two-provider capture, build) and bind the euler-price-oracle reports to the adapter files.
  Decision needed: third-party adapters and hooks (not Euler code) in the build, or listed in notIncluded.
- Part 3: missed-report check against docs.euler.finance/security/audits.
- Independent review.
- Owner points in docs/reviews/2026-12-21-euler/README.md.
