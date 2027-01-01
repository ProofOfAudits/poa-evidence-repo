# #230 Aura Finance on Ethereum

The [official deployment registry and DefiLlama adapter](registry-references.json) identify the Ethereum contracts to check. The two Ethereum Booster contracts returned 341 pool records. The pool receipts identify reward pools, gauges, deposit tokens and stashes for scope reconciliation. [Pinned registry reads](onchain-registry.json)

Tenderly and Alchemy corroborated deployed bytecode at 71 screened addresses at Ethereum block 26,392,435. Sourcify matched the pinned runtime at 65 addresses, providing 1,064 direct ABI candidate address/function pairs. This first screen still needs deployment scope, proxy and implementation reconciliation, and callable declaration mapping. [Runtime and ABI evidence](runtime-screen.json)

The Code4rena report identifies 37 unique revision and Solidity file combinations. The draft records primary-file comparisons for 27 matching runtime groups. Final report scope, commit roles and per-function audit status remain open. [Audit and GitHub evidence](audit-source-leads.json)

Release is pending an integrated website export, complete callable classifications and passing results from all four status checkers, and an independent review.

The follow-up [compiler declaration map](callable-provenance.json) resolved all 67 distinct runtime groups for the 71 screened addresses. It maps **1,183 direct address/function pairs** by including deployments that share an identical runtime. The 1,131 grouped declarations include 524 whose defining files have a GitHub path cited by the contest report. The comparisons preserve the cited revisions and differences for review. The Booster pool inventory still needs full runtime and dependency reconciliation.

## Pool dependencies and callable evidence

The [two-provider dependency reads](pool-dependency-runtimes.json) corroborate deployed code at **1,023 additional addresses** from the two Booster registries. These comprise 341 deposit tokens, 341 reward contracts and 341 stashes. The 266 LP tokens and 277 gauges are separately recorded for scope reconciliation.

The [source receipts](pool-dependency-sources.json) and [compiler declarations](pool-callable-provenance.json) resolve 5,444 address/function pairs at 92 reward contracts. The [runtime rebuilds](pool-dependency-rebuilds.json) resolve another 19,507 pairs across the remaining 249 reward contracts and all 341 deposit tokens. Those rebuilt runtimes match exactly after materializing only compiler-declared immutable fields. Each rebuild points to the corresponding declaration group.

The [stash routes](pool-stash-routing.json) verify 341 canonical EIP-1167 shells and their three distinct implementation targets, with **7,055 delegated candidates**. Those candidates and the direct declarations bring the screened address/function total to **33,189**. The [stash and deposit-token comparisons](pool-stash-deposit-audit-comparisons.json) preserve the report's cited GitHub file revisions and byte comparisons. Reachable dependencies, audit scope and role decisions, and the integrated four-status export remain open. Nothing has been released.

The [venue reads](pool-venue-references.json) match all 277 recorded gauges to the LP tokens in their Booster entries. Of 266 distinct LP tokens, 263 returned a Balancer V2 or V3 Vault address. The scope of these venue dependencies still needs a final disposition. The [AuraToken audit comparison](aura-token-audit-roles.json) finds normalized same code at the revision named in the Halborn report. The role checker classifies that revision citation as ambiguous. The local AuraToken website sample therefore keeps all 22 rows unchecked.

The [Halborn scope and deployed-source links](halborne-reviewed-source-links.json) reconcile the in-scope table on physical pages 10–11 to the stated reviewed revision. The comparison found 303 address-and-signature candidates whose defining source matches that revision byte for byte. Independent review reproduced the source joins and confirmed the Aura.sol scope. The targeted website same-code checker passed 11 AuraToken rows with verified scope and commit role. The other 11 AuraToken preview rows remain unchecked, and the complete Aura catalog remains in draft.
