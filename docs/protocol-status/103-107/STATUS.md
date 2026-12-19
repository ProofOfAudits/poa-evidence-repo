# DeFiLlama Ethereum protocol candidates 103–107

This batch starts from `main` at `9d4269acd84ab58a4c2ef699e4e15cd426c7ac3f`. The baseline indexes 100 builds. Drafts #55 and #57 claim slots 101 and 102. This batch uses the next five slots.

The [DeFiLlama protocol API](https://api.llama.fi/protocols) supplied Ethereum TVL on 2026-12-19. The selections have distinct deployment registries and public audits. The deployment boundary is Ethereum block 26,392,435.

| Slot | Product | Ethereum TVL (USD, rounded) | Official registry | Public audit index |
| --- | --- | ---: | --- | --- |
| 103 | Tori Finance | 60,460,692 | [Ethereum contracts](https://docs.tori.finance/resources/contracts) | [Tori audits](https://docs.tori.finance/security/audits) |
| 104 | Treehouse tETH | 35,185,909 | [tAsset key addresses](https://docs.treehouse.finance/protocol/tasset/key-addresses) | [Treehouse reports](https://github.com/treehouse-gaia/audit-report) |
| 105 | Anvil | 10,228,592 | [Mainnet contracts](https://github.com/AcronymFoundation/anvil-contracts#mainnet-contract-addresses) | [Anvil audits](https://docs.anvil.xyz/audits) |
| 106 | Origin ARM | 9,159,241 | [ARM registry](https://docs.originprotocol.com/registry/contracts/arm-registry) | [Origin audits](https://docs.originprotocol.com/security-and-risk/audits) |
| 107 | Strata USDe tranches | 7,113,036 | [Strata contracts](https://docs.strata.markets/technical-documentation/contracts-details) | [Strata audits](https://docs.strata.markets/technical-documentation/audits) |

Treehouse covers tETH on Ethereum. Strata covers the original srUSDe and jrUSDe deployment and its dependencies. The TVL uses the parent DeFiLlama listing in both cases. Fira and Resupply remain alternatives. Fira’s address registry includes a selector-routed contract system. Resupply’s official registry includes a separate set of lending markets.

## Build checkpoint

The [deployment census](../../../drafts/103-107/census.json) records 59 registered or historically identified addresses and 21 addresses discovered through implementation and beacon routes. Two providers agreed on runtime bytecode at 79 addresses. Sourcify source records reproduced the pinned runtime for 63 addresses, including the third-party Curve pool in the Treehouse registry. The [audit evidence](../../../drafts/103-107/audit-evidence.json) records eight report hashes and 24 scoped file comparisons. Eleven comparisons found differences and 13 reviewed files were unavailable at the cited revisions. These are per-file observations.

The [draft catalog](../../../drafts/103-107/catalog/index.json) passed the repository catalog validator using the five draft protocol IDs in its expected set. The check covered 50 contracts, 1,244 callables and 2,809 source nodes. None of the draft catalog or separately compiled implementation addresses overlap the active catalog on main or the activation candidate in PR #56.

| Product | Draft contracts | Draft callables | Evidence still needed |
| --- | ---: | ---: | --- |
| Tori Finance | 8 | 249 | Scope the callable files. Two providers confirmed the strUSD implementation and the historical timelock that still held the trUSD role at the pinned block. The four CCIP pools and lockboxes are documented third-party deployments. |
| Treehouse tETH | 12 | 224 | Scope all callable files and reconcile strategy helpers. The listed tETH-wstETH LP is a third-party Curve Vyper deployment. |
| Anvil | 16 | 343 | Reconcile collateral pool instances and scope the current governance and lending code. |
| Origin ARM | 12 | 409 | Resolve the remaining market and implementation sources and reconcile all ARM registry routes. |
| Strata USDe tranches | 2 | 19 | Verify the pinned srUSDe implementation and obtain registry records for nine proxies. All nine matched the verified proxy representative byte for byte with the pinned administrator set in the compiler-declared immutable slot. [Proxy comparison](../../../drafts/103-107/strata-proxy-equivalence.json). The [separate implementation ABI inventory](../../../drafts/103-107/strata-implementation-abis.json) records nine verified implementations and 323 callable signatures pending inclusion of the corresponding routes. |

The [status checkpoint](../../../drafts/103-107/status-checkpoint.json) records 1,244 unchecked rows from the website export. The four status programs received zero eligible rows, so the classification gate is open. Independent review is pending. The draft does not activate these artifacts.

## Source verification follow-up

[Sourcify registered 12 source proofs](../../../drafts/103-107/registered-sources.json) and each registry runtime matched the two-provider bytecode recorded at Ethereum block 26,392,435. This includes the nine Strata proxies, the srUSDe implementation and both Origin ARM addresses in the source recheck. The full set of Strata implementations is now represented in its draft catalog.

The rebuilt draft passed the catalog verifier with **62 contracts, 1,698 callables and 3,856 source nodes**. The prior 1,244 callable entries are part of this expanded draft. The source integration is separate from callable audit classifications.

## Audit classification follow-up

The [draft supplements](../../../drafts/103-107/supplements) assign statuses to 955 of the original 1,244 callable rows. The expanded draft has 1,399 classified rows and 299 unchecked rows. The [website status checkpoint](../../../drafts/103-107/status-checkpoint.json) records the group counts and checker receipts. The [report inventory](../../../drafts/103-107/held-reports.json) records the collected document hashes and publisher URLs.

The remaining Treehouse rows include files named at a private audit revision. The public snapshot cited in the fix-review appendix includes changes made after the review. The audit credit for those files still needs a source comparison tied to its actual scope. Anvil’s older audit references a repository and revision that did not serve the audited source. The later repository migration record is held, and the earlier-version checker still requires proof for the older revision. The collateral-pool event scan needs complete paired archive responses.

The [library audit pass](../../../drafts/103-107/library-results.md) added 64 same-code classifications using quoted audit scope and matching library source. The four status checks passed on all 1,399 classified rows. Same code passed 142, earlier version passed 611, code unconfirmed passed 148, and no report found passed 498. The release gate requires zero unchecked rows and independent review. This evidence is in draft.

## Reviewed-source follow-up

The Treehouse report identifies a public copy of the audited codebase in its fix-review appendix. The draft compares four files named in the report against that copy and excludes NavHelper from this proof. The Anvil report explicitly confirms that its in-scope files match between the original and migrated repository revisions. The [checker patch](./checker-scope.patch) uses that documented equivalence when the original copy is unavailable.

All four checkers passed on **1,556 classified calls** after these changes. The expanded draft has 142 unchecked calls at this checkpoint.

## Release candidate

The candidate has 84 contract entries and 1,800 callable rows across the five builds. The scope supplements classify all 299 rows that were unchecked in the preceding 1,698-row checkpoint. They also classify the 102 callable rows added during deployment reconciliation. The [status checkpoint](../../../drafts/103-107/status-checkpoint.json) records the four checks, including reviewed-file comparisons for Treehouse, Anvil and inherited library code.

Treehouse’s registered Vault, Router, redemption and strategy deployments name six additional protocol contracts through pinned getters. The paired [dependency reads](../../../drafts/103-107/treehouse-dependency-routes.json) include the associated [strategy census](../../../drafts/103-107/additional-census.json) and the [executor](../../../drafts/103-107/executor-route.json). The catalog records the third-party Curve pool’s exclusion. Its matched Vyper source and pinned runtime appear in the census.

Anvil’s [pool census](../../../drafts/103-107/anvil-pool-catalog-proof.json) covers 70 approved pool instances at the pinned block. Two runtime classes account for all 70 addresses. The catalog contains a verified representative for each class and paired runtime and slot responses for its members.

Strata’s [clone census](../../../drafts/103-107/strata-cooldown-clone-census.json) contains 2,297 unique deployed addresses. Three Ethereum RPC providers confirmed the genuine log for an indexed duplicate that omitted event data. The two paired runtime captures tie every clone to the same [verified beacon proxy](../../../drafts/103-107/strata-beacon-source-receipt.json). The pinned beacon resolves that template to the cataloged sUSDe cooldown implementation. The catalog verifier checks the immutable beacon address in the template runtime.

The active catalog on main contains 105 builds. This batch appends five in catalog order. The earlier candidate numbers recorded above reflect the main branch and reservations at the time PR #58 was opened.

The independent Codex review approved the corrected scope at commit 3eddd686460527ce9a38cab2763e9d1e69c71b48. The four status checks passed on 274 same-code, 876 earlier-version, 158 code-unconfirmed and 492 no-report rows. The combined export retained all 107,078 published rows and reproduced the 1,800 checked rows without differences. [Export comparison](../../../drafts/103-107/activation-row-diff.json)

## Reconciliation with main

PR #63 published the same Treehouse build independently while this batch was under review. Its approved scope files, deployment evidence and catalog position stay as published. This PR activates Tori Finance, Anvil, Origin ARM and Strata USDe tranches. The earlier five-build receipt above records the work completed before the independent Treehouse release.

The reconciled four-build candidate passed all four status checks for 1,482 rows. The full export preserves all 109,150 previously published rows, including the 318 Treehouse rows, and adds no overlapping deployment addresses. Independent Codex review approved the reconciled activation. [Status checks](../../../drafts/103-107/reconciled-status-checkpoint.json) · [Published-row comparison](../../../drafts/103-107/reconciled-row-diff.json) · [Address comparison](../../../drafts/103-107/reconciled-address-overlap.json)
