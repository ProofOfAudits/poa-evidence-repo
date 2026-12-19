# Enzyme Sulu source follow-up

Seven previously deferred Ethereum deployments now have independently reproduced runtimes and 54 callable entries. Enzyme’s Sulu catalog grows from 139 to 146 addresses and from 1,278 to 1,332 callable entries. The complete catalog contains 105 builds and 107,132 callable entries.

| New callable entries | Same code | Earlier version | Audit found, code not confirmed | No report found |
|---:|---:|---:|---:|---:|
| 54 | 25 | 15 | 0 | 14 |

The source gate for these seven uses exact local reproduction of public inputs. The checksum-pinned Solidity builds and constructor values reproduced the full deployed runtimes on two independent Ethereum RPC providers, including immutable values. The public explorer submissions retain their original verification statuses. Two providers also agreed on all 449 reads in the expanded Enzyme snapshot, including the deposit-queue factory’s active implementation. [Reproduction receipt](runtime-reproduction.json) · [Pinned catalog reads](../../../data/catalog/pinned-state-enzyme-finance-source-followup-2026-12-19.json)

The two Aave V3 position contracts were compared with the September 2023 ChainSecurity initial review. Their deployed defining sources differ. The March 2025 ChainSecurity review matches the deposit-queue logic and limits its scope to the two named source files. The factory’s inherited beacon definitions use their own scope evidence. ParaSwap V6’s inherited AdapterBase is classified separately from the adapter’s own definitions. [Scope evidence](../../../data/supplements/full-version-enzyme-finance.v1.json) · [Reviewed-commit role](commit-roles.json)

All four status checkers passed for the expanded Enzyme build. The 1,278 previously published Enzyme function evidence records match the previous release. The historical Enzyme snapshot remains at its original path and is validated separately from the current capture.
