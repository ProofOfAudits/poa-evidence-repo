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

- Part 2: the owner rules of 2026-12-09 applied to the existing 1,234 functions (docs/reviews/2026-12-21-euler):
  218 functions change status; same code 243 -> 215, earlier version 635 -> 659, code not confirmed 80 -> 89,
  no report 276 -> 271, not checked 0. Other protocols byte-identical. Commit-roles overrides for 20 commits are on
  veersec branch kiro/euler-review-2026-12-21.

## Open

- Part 1: add the missing contracts (oracle adapters, hook targets, IRMs outside the factory classes) to the build.
- Part 3: missed-report check against docs.euler.finance/security/audits.
- Independent review.
