# #64 Superform V1

Ethereum mainnet block 26,392,435.

The current checkpoint has 5,052 evidence-backed callable statuses. Full deployment and callable reconciliation is in progress. The draft remains open until every callable has an evidence-backed status and review is complete.

The callable checkpoint is under `data/drafts/64/`. `checkpoint.json` records the four status counts and evidence-file digests. `callables.ndjson` contains the per-function records. Evidence files with a `.gz` suffix are gzip-compressed JSON. This checkpoint has separate scope and release checks pending.

## Callable scope index

The scope index covers 15,234 classified callable rows. 14,625 rows link to quoted report scope. The other rows link to the underlying source and report-search receipt. See [the scope index](data/drafts/64/scope/README.md) for the callable list, report citations and counts. This section includes callable scope work added after the earlier checkpoint.

## Deployment completeness and source verification

Every configured address on the [official Ethereum V1 deployment list](https://github.com/superform-xyz/superform-core/blob/a006e14479ebd60ff538760a44ecdaa65bbfe070/script/deployments/v1_deployment/1/Ethereum-latest.json) is in the callable inventory. The official file has 30 configured addresses and two unconfigured zero entries. The [deployment reconciliation](data/drafts/64/closure/deployment-completeness.json) records the disposition for every named entry and the count reconciliation for 503 clones, 22 aERC20 tokens and nine wrappers.

All 15,234 callable rows of the reconciled inventory have scope evidence. A fresh check of the seven aERC20 addresses and nine wrapper addresses returned no direct Sourcify match or full Blockscout verification. These 16 deployments cover 363 callable rows with exact factory-source, creation and runtime evidence. The direct source registry gate and the protocol-specific release and review checks remain open.

## Direct source verification closed

Sourcify now reports exact creation and runtime matches for all 16 previously outstanding addresses, covering 363 callable rows. Each returned runtime was hashed and checked against the retained pinned runtime. The [direct source receipts](data/drafts/64/closure/sourcify-direct-match.json) supersede the negative registry probes above. The callable audit statuses are unchanged. Canonical catalog integration, status gates and independent review are still pending.

## Native clone catalog reconciliation

The native catalog verifier accepted a candidate with all 15,234 callable rows at 564 addresses. The 503 minimal proxies account for 14,174 rows. Each clone points to the template that its pinned runtime encodes, while the Solidity definition comes from the verified template bundle. The [reconciliation receipt](data/drafts/64/closure/native-catalog-reconciliation.json) records the split by template and the preserved baseline. The website export needs the native scope supplement before any of these rows can pass the release status gate.

## Native audit status export

The scratch website candidate classifies all 15,234 Superform callables with zero unchecked and preserves 50,666 earlier export rows exactly. It records one same-code row, 14,624 earlier-version rows, and 609 no-report rows. All four checks pass when Superform is included in the existing file-by-file library phase rule. The stock earlier-version check flags nine rows because it compares their OpenZeppelin files at commits of phases that did not name those files. [Canonical replay and stock differences](data/drafts/64/closure/native-status/latest-statuses.json)

The candidate supplements and reports' source citations are in [native status evidence](data/drafts/64/closure/native-status/). The stock phase-policy difference, the historical Cantina artifact replay, canonical release integration, and independent approval remain review items.

Independent source review confirmed that the OpenZeppelin 5.0 report names `AccessControl.sol` and `AccessControlEnumerable.sol` in Phase 3 at `b027c3541c03348767b62d45721eaa7d50f02b65`. Both deployed files differ from this scoped revision. The same code appears at Phase 5 commit `adbb8c9d27e77452bc2253397908d3d044808e62`. The Phase 5 scope names other files. The same review confirmed that the held and returned Cantina pages contain the same relevant scope quotes despite their differing whole-document SHA-256 values.

The [native catalog archive](docs/protocol-status/superformv1/native-catalog-candidate.tar.gz) and [verifier patch](docs/protocol-status/superformv1/NATIVE-CATALOG.md) preserve the catalog inputs for final integration.
