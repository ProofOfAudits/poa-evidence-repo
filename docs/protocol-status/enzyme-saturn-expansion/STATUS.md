# Enzyme and Saturn deployment expansion

This release updates the existing Ethereum builds for Enzyme Finance and Saturn. It adds 151 deployment records and 1,510 callable entries. Each function is derived from the verified ABI and tied to a defining Solidity source span. The catalog totals 105 builds and 107,078 callable entries.

| Protocol | Addresses before → after | New callable entries | Same code | Earlier version | Audit found, code not confirmed | No report found |
|---|---:|---:|---:|---:|---:|---:|
| Enzyme Finance | 5 → 139 | 1,105 | 692 | 267 | 64 | 82 |
| Saturn | 5 → 22 | 405 | 74 | 48 | 0 | 283 |

## Verified deployment boundary

- **Enzyme Finance.** The build adds Sulu v4 adapters, policies, price feeds, position components, persistent contracts, and resolved proxy implementations. Both providers agreed on 427 reads at Ethereum block 26,665,630. The seven live SDK entries in the source-gap inventory still lack the required verification evidence. Individually deployed funds and third-party integrations have separate inventories. [Pinned capture](../../../data/catalog/pinned-state-enzyme-finance-expansion-2026-12-19.json) · [Source gaps](enzyme-source-gaps.json)
- **Saturn.** The build adds StakedUSDat, the withdrawal queue, the current V2 implementations and modules, STRN and sSTRN, their administrative contracts, and the associated oracle and timelock. Both providers agreed on 68 reads at Ethereum block 26,665,628. The catalog uses the observed proxy targets. The older StakedUSDat and WithdrawalQueueERC721 implementations and external M0 dependencies are outside this expansion. [Pinned capture](../../../data/catalog/pinned-state-saturn-usdat-expansion-2026-12-19.json)

## Audit evidence

The Enzyme supplement identifies each defining source and the audited revision or unavailable revision that supports its status. Formatting-only sections and explicit fix revisions do not establish same-code credit. The January 2022 and subsequent extension reports are read at their stated phase boundaries. The 2024 Paymaster comparison uses the report’s separate v4 Paymaster revision. [Enzyme scope bindings](../../../data/supplements/full-version-enzyme-finance.v1.json)

The Saturn supplement distinguishes the original yield-dollar scope from the separate V2 files. The STRN seizure-removal report describes a differential review. The sSTRN comparison uses the September Pashov repository-wide source scope. Shared library records identify the audited release and its applicable review boundary. [Saturn scope bindings](../../../data/supplements/full-version-saturn-usdat-pr53.v1.json)

The four status checkers cover both updated builds. All 330 existing Enzyme and Saturn function IDs retain their previous status. Public deployment, RPC, and report sources were used. Paid search and RPC cost was $0. [Reviewed-commit roles](commit-roles.json)
