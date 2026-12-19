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

CCIP remains at the screening stage. The public Trail of Bits report titled [Chainlink Custom Senders and Receivers Security Assessment](https://github.com/trailofbits/publications/blob/master/reviews/2025-02-chainlink-customsendersreceivers-securityreview.pdf) covers a separate CCIP application codebase. The [DeFiLlama listing](https://defillama.com/protocol/ccip), the public Chainlink repositories, and the auditor indexes searched did not establish an independently citable public reviewed revision for the deployed Ethereum core infrastructure. The four function-level audit checks await applicable report evidence.
