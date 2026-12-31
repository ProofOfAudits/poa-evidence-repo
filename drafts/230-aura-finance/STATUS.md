# #230 Aura Finance on Ethereum

The [official deployment registry and DefiLlama adapter](registry-references.json) identify the Ethereum contracts to check. The two Ethereum Booster contracts returned 341 pool records. The pool receipts identify reward pools, gauges, deposit tokens and stashes for scope reconciliation. [Pinned registry reads](onchain-registry.json)

Tenderly and Alchemy corroborated deployed bytecode at 71 screened addresses at Ethereum block 26,392,435. Sourcify matched the pinned runtime at 65 addresses, providing 1,064 direct ABI candidate address/function pairs. This first screen still needs deployment scope, proxy and implementation reconciliation, and callable declaration mapping. [Runtime and ABI evidence](runtime-screen.json)

The Code4rena report identifies 37 unique revision and Solidity file combinations. The draft records primary-file comparisons for 27 matching runtime groups. Final report scope, commit roles and per-function audit status remain open. [Audit and GitHub evidence](audit-source-leads.json)

Release is pending an integrated website export, complete callable classifications and passing results from all four status checkers, and an independent review.

The follow-up [compiler declaration map](callable-provenance.json) resolved all 67 distinct runtime groups for the 71 screened addresses. It maps **1,183 direct address/function pairs** by including deployments that share an identical runtime. The 1,131 grouped declarations include 524 whose defining files have a GitHub path cited by the contest report. The comparisons preserve the cited revisions and differences for review. The Booster pool inventory still needs full runtime and dependency reconciliation.
