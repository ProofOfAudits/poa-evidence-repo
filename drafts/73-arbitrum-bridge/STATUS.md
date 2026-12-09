# 73 Arbitrum Bridge

Snapshot: Ethereum mainnet block 26,392,435.

## Checkpoint 2026-12-09 (Kiro): real catalog build in progress

Done:
- Official list: https://docs.arbitrum.io/arbitrum-essentials/reference/contract-addresses, Arbitrum One column of the
  Ethereum (L1) tables, read 2026-12-09; page source OffchainLabs/arbitrum-docs
  `content/partials/_reference-arbitrum-contract-addresses-partial.mdx` at d02a3fc67acf4c3c1f49b0fa028672b25e1a47f9
  (2026-11-27, sha256 05974fb1...). L1Teleporter from OffchainLabs/l1-l3-teleport-contracts `deployments/mainnet.json` at cac2385f.
- Config `scripts/catalog-sources/arbitrum-bridge.json`: 43 entries (every L1 address on the list except WETH9, their
  implementations and proxy admins, the rollup's second implementation RollupUserLogic, UpgradeExecutor, rollup event inbox,
  validator wallet creator, loser stake escrow, L1Teleporter, the validator wallet template, 8 validator wallets and their
  8 ProxyAdmins as sameCode classes). `notIncluded`: WETH9, Reader4844 (unverified Yul, no Sourcify or Blockscout source),
  batch poster manager Safe, the L2-only forwarders, L2 contracts, Nova/Sepolia, DAO governance.
- UpgradeExecutor implementation 0x3d74... uses Blockscout full verification (Sourcify 404), recompiled to the onchain runtime.
- Sources prepared, compiled, two-provider capture passed (174 reads, drpc + mevblocker),
  `pinned-state-arbitrum-bridge-2026-12-09.json` and source bundles committed. Build: 610 callables, 93 defining groups;
  `verify-function-catalog.mjs` passed locally with the id added.
- All 51 reports on https://docs.arbitrum.io/audit-reports downloaded and hashed (local only, not committed).

Open (next session can resume from `drafts/73-arbitrum-bridge/gen/`):
- Statuses: 0 of 610 callables have a status yet (all unchecked). Report scope reading and source comparisons are in progress.
- The catalog build file, report summary and index/manifest entries are not committed yet (the report summary needs the
  chosen primary report first).

The inventory records 541 callable definitions across 37 code addresses. The report receipts cover 15 definitions whose deployed defining file or flattened contract body matches a reviewed revision.

Complete the audit scope bindings for the Ethereum gateway, Nitro bridge, dual-route rollup, and L1 Teleporter.

All 16 reviewed gateway file comparisons were checked against the source hashes in the ConsenSys scope appendix.

The reconciliation adds the bridge and rollup administration routes, the active challenge manager, rollup event inbox, validator wallet creator, and stake escrow. UpgradeExecutor recompiled to exactly the pinned runtime. Factory-created instances and further dependency routes still need reconciliation.

Two providers and matching verified sources confirmed the proof entry, four prover contracts and the validator wallet template. This adds 28 callable definitions to the inventory.

[Callable audit scope](callable-audit-scope.csv) lists 541 mapped definitions. 15 match reviewed defining code, 110 differ from a cited revision selected for comparison, 0 have a cited scope with unavailable reviewed code, and 416 have scope verification open. A comparison with one reviewed revision records a finding for that revision. The protocol release status checks are pending.

The Trail of Bits BoLD and Delay Buffer report names EdgeChallengeManager on PDF page 11 and its reviewed commit on page 6. The deployed file differs from this reviewed revision. The comparison covers all 32 callable rows defined there. Its final scope status depends on checking the other applicable reviewed versions.

Release requirements pending: full audit-status coverage, zero unchecked, all four status checks, and second review.

## Four-status classification

[Status candidates by callable](status-candidates.csv) records the current candidate labels and the evidence for each row. [Report scan findings](status-review-findings.json) records the held document hashes and the pages that name defining files. Candidates still need the published catalog checks and independent review. A blank candidate means the evidence does not yet support a label.

| Candidate status | Callables |
|---|---:|
| Audited, same code | 59 |
| Audited earlier version, code changed | 124 |
| Audit found, code not confirmed | 0 |
| No report found yet | 276 |
| Pending | 82 |

## Live contract coverage

The validator wallet factory has eight matching WalletCreated events before the pinned block. All eight wallet addresses and eight distinct event admin addresses are outside the draft inventory. The validator wallet implementation template is already present. The runtime receipts identify verified code and any unavailable read separately. [On-chain route and event receipts](live-contract-coverage.json).

## Defining-source status checks

The [held-report naming check](no-report-naming-check.json) passed for 204 no-report candidates in the original draft inventory.

The [new callable evidence](new-live-callable-status-evidence.json) records 120 definitions with matching pinned runtime and compiler-derived source attribution.

| Status candidate for the new callables | Count |
|---|---:|
| Audited, same code | 120 |
| Audited earlier version, code changed | 0 |
| Audit found, code not confirmed | 0 |
| No report found yet | 0 |
| Pending | 0 |

The isolated [true-positive scope gate](same-code-scope-gate.json) passed for 120 callable rows.

The isolated [pinned library scope gate](pinned-library-same-code-check.json) passed for 44 additional rows in the original inventory. Their defining OpenZeppelin files are byte-identical to the vendored sources in the ChainSecurity Comet review.

The full explorer export and per-protocol release gates remain open.

The [isolated earlier-version check](edge-earlier-version-check.json) passed for all 32 EdgeChallengeManager callables. It compared their defining source to the version named by Trail of Bits and checked the held reports for other scope leads.

The [isolated gateway and inbox earlier-version check](gateway-inbox-earlier-version-check.json) passed for 92 more callables. It verified the ConsenSys gateway scope against the cited revision and the scoped Nitro AbsInbox review against the immutable PR #100 audit head and base.

The [isolated library version-line check](pinned-library-version-line-check.json) passed for 62 additional callables after matching their pinned defining sources to upstream OpenZeppelin release tags and checking the held report corpus. A later OpenZeppelin audit names the transparent proxy file used by ten more callables. The [isolated later-version check](pinned-proxy-later-version-check.json) passed all ten after release ancestry and the audit-stated revision established that the audit reviewed changed code. The run enabled Arbitrum for the existing later-version rule as described by the protocol intake skill.

The [RollupCore review boundary](rollupcore-review-boundary.json) records the competing audit leads for the 82 remaining rows. The October audit scopes a diff whose stated baseline did not resolve. The December audit scopes PR #262, whose public head matches the pinned file, but does not state an immutable reviewed commit. The official PR base-to-head difference in this defining file is imports-only after normalization. The release gate remains open.
