# Chainlink CCIP Ethereum screening

The census uses the [Chainlink CCIP directory](https://docs.chain.link/ccip/directory/mainnet), the production router getters, the Risk Management Network proxy, and static and dynamic config getters exposed by matched ramp source. All runtime and getter results in the receipts were reconciled between PublicNode and Blast at the recorded Ethereum blocks.

| Inventory | Count |
| --- | ---: |
| Distinct live infrastructure addresses | 131 |
| Infrastructure addresses with matched Sourcify runtime | 108 |
| Registry pool addresses with deployed code | 592 |
| Pool addresses with Sourcify runtime match or exact match | 213 |
| Pool addresses with no Sourcify record | 379 |

The callable census contains 2,422 ABI entries across the 108 source-matched infrastructure addresses, with every entry linked to a defining Solidity AST node. The ABI selectors were rechecked against the verified compilation inputs, and the paired capture at block 26,667,149 agreed on all 326 reads.

The pool metadata census records the registry status. A secondary Blockscout probe covered the 379 addresses without a Sourcify record. It returned one full-verification record, four responses without full verification, 324 HTTP 500 responses, and 50 timeouts. Registry availability errors leave the source status unresolved. The fully verified BurnMintTokenPool compiled with the checksum-pinned compiler and reproduced the paired runtime outside compiler-declared immutable ranges. Its 30 callable entries are recorded separately. It does not establish all pool proxy routes, the relationship between each pool's linked libraries and deployed code, or audit scope. The 131 infrastructure addresses include live directory entries, router targets, and ramp dependencies. Pools are enumerated separately from the infrastructure inventory.

## Audit scope

The May 2023 Code4rena contest explicitly scoped the CCIP Router, ARM, commit store, ramps, and several token pools. Its public repository introduced the contest Solidity sources at commit [`ef4b753daed10bd91712456552a0f5a441c60d56`](https://github.com/code-423n4/2023-05-chainlink/commit/ef4b753daed10bd91712456552a0f5a441c60d56). The contest page states that, outside the automated findings output, the findings and audit report remain private to the sponsor. The public contest snapshot establishes the submitted scope. A public report identifying the assessed revision is still needed for function-level audit bindings. [Contest scope and publication policy](https://github.com/code-423n4/2023-05-chainlink/blob/1356dc818241bc3f3bf395a33f5ea1c8b38b1625/README.md)

The current Ethereum router at `0x80226fc0Ee2b096224EeAc085Bb9a8cba1146f7D` has a Sourcify runtime match. Its verified `src/v0.8/ccip/Router.sol` has SHA-256 `040473b535eab77432c9e43fb84f0cb4e93391d77b87a8e22695cf999c9ef653`. The contest version of `contracts/Router.sol` has SHA-256 `2f0e2dc2a2f5f1c8fab14502e621bab86a470e92d1aad25d4d084922385dfc8b`. This file comparison does not establish the reports or scope required to classify any live function. [Live router source](https://sourcify.dev/server/v2/contract/1/0x80226fc0Ee2b096224EeAc085Bb9a8cba1146f7D?fields=sources,compilation) · [Contest router source](https://github.com/code-423n4/2023-05-chainlink/blob/ef4b753daed10bd91712456552a0f5a441c60d56/contracts/Router.sol)

The July 2023 Code4rena contest lists four administration contracts in scope: ARMProxy, CallProxy, ManyChainMultiSig, and RBACTimelock. The public Trail of Bits assessment scopes a separate CCIP application codebase for custom senders and receivers. No public report stating an applicable reviewed revision for the deployed Ethereum core was found. The four function-level audit checks await applicable report evidence. [Administration scope](https://github.com/code-423n4/2023-07-chainlink#scope) · [Trail of Bits report](https://github.com/trailofbits/publications/blob/master/reviews/2025-02-chainlink-customsendersreceivers-securityreview.pdf) · [DeFiLlama listing](https://defillama.com/protocol/ccip)
