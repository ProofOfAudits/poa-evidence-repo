# Ethereum protocol evidence, slots 133–137

This draft records deployment and reviewed-source evidence for five new Functions Explorer candidates. It adds zero protocols to the published catalog. The reference block is Ethereum mainnet 26,392,435. DefiLlama Ethereum TVL was retrieved on 20 December 2026 for candidate ordering.

| Slot | Protocol | Ethereum TVL | Verified progress | Open coverage work |
| --- | --- | ---: | --- | --- |
| 133 | [xDai Stake Bridge](https://defillama.com/protocol/xdai-stake-bridge) | $163,373,196 | The standard builder resolves all 228 callable entries of the 11 captured contracts to defining source nodes. All 37 standard pinned reads agreed across Tenderly and MEV Blocker. Against the Gnosis scope at the reviewed revision, 57 rows have identical normalized defining source, 35 differ, and 136 are outside that report’s scope. Including the earlier Gnosis and Omega reports, 82 rows match at least one compared revision and 10 differ from every scoped revision compared. | Complete report searches for the 136 remaining rows and reconcile inherited and external dependency coverage. Confirm earlier-version credit across all applicable reports. |
| 134 | [Axis](https://defillama.com/protocol/axis) | $46,555,544 | Both providers agree on Ethereum registry rows, the four V2 implementation slots and the Safe singleton. Sourcify exactly matches all four Axis application implementations. All four proxy runtimes are identical outside the compiler-declared admin immutable. All 217 implementation functions resolve to defining source paths. The Axis report names the defining file of 168. | Integrate the verified proxy class and obtain a full source match for the timelock. Verify the reviewed source revision if access becomes available. |
| 135 | [Fira](https://defillama.com/protocol/fira) | $36,786,761 | Both providers agree on all 60 unique Ethereum registry addresses extracted from the deployment tables, covering 55 addresses with runtime code and five without. Sourcify matches 50 of the runtimes individually. The May 27 coupon token and another oracle match verified runtime families outside compiler-declared immutables. | Resolve split-code contracts and router facets, distinguish dependencies from protocol contracts, and verify exact report scopes and reviewed revisions. |
| 136 | [Aera V2](https://defillama.com/protocol/aera-v2) | $27,973,957 | Both providers agree on deployed runtime code for the five Ethereum addresses grouped as factories by the DefiLlama adapter. Sourcify identifies two as V1 vaults and two as V2 factories. The fifth source remains unverified. The three V2 factory candidates emitted 84 distinct vault creations. Two providers agree on code at the 252 vault, registry and hook addresses named by those events. The Spearbit report records an abbreviated V2 revision and OpenZeppelin published the scope of a separate periphery review. | Reconcile factories and all instances with an official V2 deployment inventory. Resolve the abbreviated report revision and bind it to reviewed source paths. |
| 137 | [Twyne](https://defillama.com/protocol/twyne) | $9,194,131 | Both providers agree on the two Ethereum factory runtimes from the DefiLlama adapter and on the ERC-1967 route of the collateral factory. Sourcify exactly matches that proxy and its implementation. A complete two-factory log sweep found 190 distinct vault creations. Two providers agree on the 190 vault runtimes, their six beacon addresses and all six current implementation addresses. One implementation has a Sourcify match. The active collateral factory file differs from the file in the yAudit reviewed revision. | Reconcile the official Ethereum deployment manifest and verify the pinned runtime and implementation routes of the enumerated instances. Five current implementations and the intermediary factory still lack a verified source match. Map all public report scopes. |

## Evidence

- [Pinned runtime and routing receipts](deployment-receipts.json)
- [xDai reviewed-source comparisons and report citation](xdai-reviewed-source.json)
- [xDai callable inventory](xdai-callable-inventory.json) and [228 callable source comparisons](xdai-callable-comparisons.csv)
- [xDai alternate reviewed-scope comparisons](xdai-alternate-scope-comparisons.json)
- [Axis proxy runtime equivalence](axis-proxy-runtime-class.json) and [217 callable scope checks](axis-callable-inventory.json)
- [Fira runtime family matches](fira-runtime-classes.json)
- [Aera factory event census](aera-factory-events.json) and [252 address runtime receipts](aera-vault-runtime-receipts.json)
- [Twyne factory event census](twyne-factory-events.json) and [reviewed factory comparison](twyne-factory-reviewed-source.json)
- [Twyne vault runtime receipts](twyne-vault-runtime-receipts.json) and [six beacon routes](twyne-beacon-receipts.json)
- [Gnosis Ethereum bridge registry](https://docs.gnosischain.com/bridges/About%20Token%20Bridges/xdai-bridge)
- [Axis deployment registry](https://docs.axis.to/reference/contract-addresses) and [OpenZeppelin audit scope](https://www.openzeppelin.com/news/axis-coordinate-v2-contracts-audit)
- [Fira deployment registry](https://docs.fira.money/developers/deployment) and [Fira audit index](https://docs.fira.money/security-and-risk/audits)
- [Aera TVL adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/main/projects/aera/index.js) and [Spearbit report](https://github.com/aera-finance/aera-contracts-public/blob/main/v2/audits/spearbit/2023-09-22.pdf)
- [Twyne TVL adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/main/projects/twyne/index.js) and [Twyne contract repository](https://github.com/0xTwyne/twyne-contracts-v1)

The receipt records observed runtimes and explicitly distinguishes source identity from report scope. Catalog generation, per-callable status checks, regression comparisons and independent review are pending. Keep this draft open until they pass.
