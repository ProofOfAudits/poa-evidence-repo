# Balancer V3 (#61)

Ethereum mainnet block 26,392,435.

## Final state (2026-12-09, Kiro)

Catalog build `data/catalog/balancerv3-9525e82b12b7fc67.json`: 93 entries (67 direct contracts and 26 instance classes), 2,363 callables, 0 unchecked.

Official list: Balancer's [balancer-deployments addresses/mainnet.json at b55dc2b8](https://github.com/balancer/balancer-deployments/blob/b55dc2b8a46bce8f27aed5a3b03f719f662f860a/addresses/mainnet.json). All 92 V3 entries are included, plus the shared V2 Authorizer that `Vault.getAuthorizer()` returns. The 190 V2 entries and pools from third-party factories are in `notIncluded` with reasons. The 26 instance classes enumerate 2,412 factory-created pools and oracles. Both providers (drpc and MEV Blocker) agree on every read, and every member matches its class sample outside immutables (`data/catalog/pinned-state-balancerv3-2026-12-09.json`, 5,105 reads).

| Status | Callables | Defining files (path + deployed content) |
| --- | ---: | ---: |
| Audited, same code | 1,408 | 68 |
| Audited earlier version, code changed | 763 | 56 |
| Audit found, code not confirmed | 166 | 19 |
| No report found yet | 26 | 3 |
| Not checked | 0 | 0 |

How each status was decided (`docs/protocol-status/balancerv3/tools/build.py`). Every credit quotes a scope section of the report (Project Scope, Project Overview, Project Targets, Scope, or Security Review Summary) with its page, names the reviewed commit, and compares the file at that commit with the deployed Sourcify file using git:
- **Same code**: the file at a reviewed commit equals the deployed file. Equal means byte-identical, or different only in comments, whitespace, pragma, licence, or imports.
- **Earlier version**: the file at the reviewed commit differs from the deployed file, and that commit is an ancestor of the first commit that has the deployed version.
- **Code not confirmed** (164 callables): the deployed version is older than the only reviewed commit. Most of these are Certora fd1c3712, where the deployed file is an ancestor version: PoolHelperCommon, CowSwapFeeBurner, WrappedBalancerPoolToken, ProtocolFeeSweeper, the LBP v1/v2 files, and others. The rest are OpenZeppelin release files (Ownable and ERC20 v5.0.x) whose audited phase commit is not an ancestor of the release. No report reviewed the exact older version.
- **Code not confirmed, inferred** (2 callables): WeightedLPOracle v1. Certora LP Oracles lists `WeightedLPOracleBase.sol`, a name that does not exist at d32067a7.
- **No report found yet**: AggregatorRouter and AggregatorBatchRouter (added January 2025, removed from the monorepo by #1562 before fd1c3712), and the V2 copy `contracts/lib/openzeppelin/AccessControl.sol`. The searches are in `full-version-balancerv3-audit-search.v1.json`.

Credits rejected from the draft: the Cantina competition finding location (CompositeLiquidityRouter), the Spearbit finding context (IRouterCommon), the Certora "Notes on PRs (1601 and 1607)" (StablePool), and Certora V2's Vault-only scope for AccessControl. Each is a finding note, not a scope section. CompositeLiquidityRouter is credited as an earlier version through Cantina's post-competition review, whose Security Review Summary states commit 73708b75. StablePool rows are credited by comparing against reviewed commits.

Reports used (12, in `data/supplements/full-version-balancerv3.v1.json` with candidates in `data/supplements/candidates/balancerv3-*.json`):
- Certora: January 2026, September 2024, Gyro (December 2024), Surge (January 2025), LP Oracles (August 2025), and ReCLAMM (June 2025 and April 2026).
- Cantina: post-competition (December 2024).
- OpenZeppelin: Contracts 5.0, 5.3, 5.4 and 5.6.
- OpenZeppelin: Balancer V2 (March 2021), for the Authorizer.

Checks: `npm run manifest`, `npm run check` and `npm run verify` pass. In the site check, `explorerSummaries()` gives balancerv3 the groups same-code 1408, earlier-version 763, not-compared 164, inferred 2, no-report 26, and not-checked 0.

Capture tool: `capture-catalog-state.mjs` gained a resumable read cache. The website patch is `docs/protocol-status/balancerv3/capture-resumable.patch`. It was tested with a stub provider: an uncached run and a run killed twice and then resumed write the same capture (apart from `capturedAt`).

Open: nothing for the catalog gate. For a later improvement, the 164 "code not confirmed" rows would move only if a report reviewed those exact older versions.

## Catalog scope analysis (2026-12-09)

The draft scope index has 82,011 callable rows on 2,245 addresses. The live site has 89,322 functions across 73 protocols, so a catalog with one row per pool instance would almost double the site build. Measured from `data/drafts/61` (scope index joined with the `contracts` records of both function inventories):

| Group | Addresses | Callable rows |
| --- | ---: | ---: |
| Official registry entries (92 V3 entries plus the shared V2 Authorizer) | 93 | 2,120 classified, plus 322 identified and awaiting status |
| Factory-created pool and LP-oracle instances (not listed in the registry) | 2,152 | 79,891 |

Of the 2,164 instance contract records, none has the same runtime bytecode as another: there are 2,164 distinct `runtimeSha256` values and 2,164 distinct verification artifacts. Every instance carries its own constructor immutables (tokens, weights, curve parameters, pause window). Listing instances in `notIncluded` as "identical runtime to <sample>" would therefore be false. The draft's one masked comparison (`closure/factory-class-result.json`, WeightedPoolFactory v2 child `0xfe1a…ad61` against `0xcdf0…acc2`) shows the real relation: 16,995 bytes each, equal after zeroing the 64 compiler-defined immutable ranges.

The catalog pipeline already supports that relation. `capture-catalog-state.mjs` reads every member of an `instanceEnumerations` entry on two providers and assigns it to the `instance class` whose sample runtime equals the member's runtime outside the sample's immutable ranges (`compare: "outside-immutables"`). A member that matches no class fails the capture. `verify-function-catalog.mjs` recomputes the masked sample hash. Existing catalogs use it this way:

- Pendle (12,012 functions, 396 contracts): one `instance class` entry per market, PT and YT code, each a verified sample, with every factory-created instance listed in the `pendle-markets` enumeration and matched outside immutables. Instances add no function rows.
- Balancer V2: one `instance class` entry for WeightedPool v4 (sample `MockWeightedPool`), with instances counted from the factory's `PoolCreated` events.
- Uniswap V3: one `instance class` entry for UniswapV3Pool with two sample pools.
- Aave: reserve token proxies are proxy classes with their instances enumerated at the pinned block.

### Proposed scope

- Core contracts as their own entries: every V3 entry of the official registry (Vault, VaultExtension, VaultAdmin, the Routers, BatchRouter, BufferRouter, CompositeLiquidityRouters, Aggregator routers, ProtocolFeeControllers, hooks, helpers, fee burners and sweepers, VaultExplorer, the contract registry and every pool and LP-oracle factory), plus the shared V2 Authorizer that `Vault.getAuthorizer()` names.
- One `instance class` entry per pool or LP-oracle factory. Its sample is the factory's official `Mock…` entry in the registry (already a verified, listed address). Its members are the factory's creation events, compared outside immutables on two providers.
- `notIncluded`: the 190 V2 registry entries (another catalog's boundary), the 20 Vault registrations that the draft could not map to an official factory, and any instance whose masked runtime matches no class, each with its reason.

Expected size: about 2,442 function rows (2,120 classified plus 322 awaiting status) on 93 entries, instead of 82,011. The 222 instances without Sourcify or Blockscout verification no longer need their own source: as class members they are matched by masked runtime against a verified sample, which is what the pipeline checks. If a member does not match, it goes in `notIncluded` with that reason. No Sourcify submission is needed for this scope.

The instance rows in `data/drafts/61` stay as draft evidence; they are not published as catalog rows.

### Progress on the reduced scope (resume here)

Done:
1. Scope measured and proposed (above). The branch is merged with `origin/main`. `STATUS.md` kept this protocol's text; `release.json` took `main`'s copy and must be regenerated with `npm run manifest` after the build.
2. Pipeline support confirmed: `instance class` with `instanceEnumerations` (`list.static`, `compare: "outside-immutables"`) in `capture-catalog-state.mjs`. Member instances add no function rows.

3. Factory creation events scanned (`data/drafts/61/closure/factory-creation-events.json`). 26 factories created 2,412 contracts: 2,368 `PoolCreated` pools, 43 LP oracles and 1 wrapped BPT. Every factory's registry `Mock…` entry is among its own creations.
4. `scripts/catalog-sources/balancerv3.json` committed. It has 93 entries: 67 direct contracts and 26 instance classes, each sampled by its registry `Mock…` entry, with one static-list enumeration per factory compared outside immutables. 92 entries are Sourcify exact matches. VaultExplorer v2 `0xfc29…5832` is not on Sourcify (HTTP 404) and uses Blockscout's full verification.
5. Prepare and compile passed for all 93 entries. A local `$W/col` collection exists, but it is not committed.

6. Capture done (2026-12-09) with a resumable read cache added to `capture-catalog-state.mjs` (website patch, see the PR comment). Three runs of under 23 minutes: 5,105 reads, drpc and MEV Blocker agree, and all 2,412 enumerated members match their class outside immutables (`data/catalog/pinned-state-balancerv3-2026-12-09.json`).
7. Build `data/catalog/balancerv3-9525e82b12b7fc67.json`: 2,363 callable entries, 6,082 source nodes. Primary report: Certora, January 2026 (`data/catalog/reports/balancerv3-certora-2026-01.summary.json`). `verify-function-catalog`, `npm run manifest` and `npm run check` pass. All 2,363 callables are unchecked until the supplements land.

8. Supplements written by `gen/build.py` (in the session workspace, summarised in the PR comment): `data/supplements/full-version-balancerv3.v1.json` (12 reports, 143 bindings, 57 credit rulings), `full-version-balancerv3-audit-search.v1.json` (3 searches), candidates under `data/supplements/candidates/balancerv3-*.json`. Manifest, check and verify pass.

Resume here: run the site check (explorerSummaries for balancerv3, not-checked must be 0), then update the counts below and comment READY FOR KIRO.

Not started (after capture):
1. Build and verify.
2. Supplements: convert the per-defining-file evidence in `data/drafts/61/scope/audit-scope-proofs.json` and `deployment/official-mainnet-defining-file-bindings.json` into `data/supplements/full-version-balancerv3.v1.json` bindings (schema `poa-scope-supplement-v1`). Then add the audit-search file and report candidates.
3. The 33 version-order rows. The website status code has no later-version rule. The true-negative checker admits only nexusmutual, mellow and veda (`tnlib.py` `PROTOCOL_LATER_VERSION_PROTOCOLS`). The reviewed commit `fd1c3712` holds a later version than the deployed code, so "Audited earlier version, code changed" would not describe these rows correctly. The planned status is a binding with `codeMatch.state: "source-differs"` and no weak ruling. This shows as "Audit found, code not confirmed", with a note that the deployed file matches an ancestor of the reviewed commit. The rows move only if the owner admits Balancer V3 to the later-version rule.

## Earlier checkpoint

The initial checkpoint had 7,695 evidence-backed callable statuses. Full deployment, instance, and selector reconciliation is in progress. The draft remains open until the zero-unchecked gate, repository verifiers, and independent review are complete.

The callable checkpoint is under `data/drafts/61/`. `checkpoint.json` records the four status counts and evidence-file digests. `callables.ndjson` contains the per-function records. Evidence files with a `.gz` suffix are gzip-compressed JSON. This checkpoint has separate scope and release checks pending.

## Callable scope index

The scope index covers 82,011 classified callable rows. 81,993 rows link to quoted report scope. The other rows link to the underlying source and report-search receipt. See [the scope index](data/drafts/61/scope/README.md) for the callable list, report citations and counts. This section includes callable scope work added after the earlier checkpoint.

Twenty-one callables now have reviewed earlier versions. The recovered WeightedPool class adds 37 callable rows with direct registry verification pending. The scope index preserves the 81,745 previous rows and adds 266 defining-file bindings for newly inventoried official deployments. There are 322 enumerated callables awaiting status decisions and 222 previously discovered factory addresses awaiting inventories.

## Defining-file version order

The 33 open callable keys span WrappedBalancerPoolToken (5), CowSwapFeeBurner (13), and PoolHelperCommon (15). Certora's January 26, 2026 report states on page 4, “All contracts in the balancer-v3-monorepo are considered in scope.” The reviewed commit is `fd1c3712d8681e35caaf8a2691ca36d351c436ea`. Each deployed defining file exactly matches a Git blob at an ancestor of that commit and differs after normalization from the reviewed file. Neither of the two PRs separately cited on page 4 modified those paths.

[The version-order receipt](data/drafts/61/closure/defining-file-version-order.json) records the source URLs, report digest, file hashes, Git blobs, normalized comparisons and callable signatures. The reviewed files are later versions. All 33 callable keys remain unresolved pending Balancer V3 admission to the website checker's owner-scoped later-version rule.

## Official deployment coverage

The source is Balancer's [Ethereum mainnet deployment registry](https://github.com/balancer/balancer-deployments/blob/b55dc2b8a46bce8f27aed5a3b03f719f662f860a/addresses/mainnet.json) at commit `b55dc2b8a46bce8f27aed5a3b03f719f662f860a` (August 12, 2026). The [address-by-address ledger](data/drafts/61/deployment/official-mainnet-coverage.json) accounts for all 283 entries. dRPC and MEV Blocker agreed on nonempty runtime at the pinned block for all 92 V3 entries, including deprecated deployments and the migration script. See the [pinned runtime receipt](data/drafts/61/deployment/official-mainnet-runtime.json).

| Official entries | Count | Draft coverage |
| --- | ---: | --- |
| V3 | 64 | Callable rows in draft scope index with no recorded open status decisions |
| V3 | 24 | Callable rows in draft scope index with open status decisions |
| V3 | 4 | Direct callable inventory with report bindings pending |
| Shared V2 Authorizer | 1 | Pinned V3 Vault dependency, with 13 direct callables newly enumerated and awaiting report binding |
| Other V2 entries | 190 | Outside the V3 deployment list. Any fixed dependency discovered through routing requires separate inclusion. |

The [source and compiler receipt](data/drafts/61/deployment/official-mainnet-source-inventory.json) records 542 newly enumerated V3 direct callables and 13 for the shared Authorizer. The [defining-file binding receipt](data/drafts/61/deployment/official-mainnet-defining-file-bindings.json) binds 266 V3 rows after rechecking the cited report, reviewed role and code comparison. Of those rows, 221 are same code and 45 are changed from an earlier reviewed version. The remaining gaps are 276 V3 direct callables, 13 Authorizer callables and the 33 original version-order decisions. Release integration and dependency closure for the new inventories are open.

The [shared Authorizer report receipt](data/drafts/61/deployment/shared-authorizer-report-scope.json) records the OpenZeppelin, Trail of Bits and Certora V2 comparisons. Certora’s reviewed snapshot matches both defining files, while the report states Vault formal-verification scope. Its fix note and library recommendation require a separate file-scope decision for the shared Authorizer.

The 222 previously discovered factory addresses still lack callable inventories. Deprecation is a registry label and the ledger retains their blockers. The separate WeightedPool child with 37 scope rows still has the direct verification gate open. A fresh Sourcify lookup returned HTTP 404 and Blockscout supplied no full verification. Factory discovery and fixed dependency reconciliation remain open beyond the static registry.
