# Ethereum protocol evidence, slots 132–136

This draft records deployment and reviewed-source evidence for five new Functions Explorer candidates. It adds zero protocols to the published catalog. The reference block is Ethereum mainnet 26,392,435. DefiLlama Ethereum TVL was retrieved on 20 December 2026 for candidate ordering.

| Slot | Protocol | Ethereum TVL | Verified progress | Open coverage work |
| --- | --- | ---: | --- | --- |
| 132 | [xDai Stake Bridge](https://defillama.com/protocol/xdai-stake-bridge) | $163,373,196 | All three primary Ethereum registry addresses and implementations agreed on two RPC providers. Sourcify confirms the three implementation runtimes. The deployed `XDaiForeignBridge.sol` and `BridgeRouter.sol` files are byte-identical to the reviewed revision named by Gnosis Ltd. | Reconcile router peripherals, legacy contracts and external dependencies against the deployment records. Bind reviewed files to individual callable rows. |
| 133 | [Axis](https://defillama.com/protocol/axis) | $46,555,544 | Both providers agree on Ethereum registry rows, the four V2 implementation slots and the Safe singleton. Sourcify exactly matches all four Axis application implementations. | Obtain verified sources for the USDxMarket and MarketConfig proxy instances and the timelock. Verify the reviewed source revision if access becomes available. |
| 134 | [Fira](https://defillama.com/protocol/fira) | $36,786,761 | Both providers agree on all 60 unique Ethereum registry addresses extracted from the deployment tables, covering 55 addresses with runtime code and five without. Sourcify matches 50 of the runtimes. | Resolve split-code contracts and router facets, distinguish dependencies from protocol contracts, and verify exact report scopes and reviewed revisions. |
| 135 | [Aera V2](https://defillama.com/protocol/aera-v2) | $27,973,957 | Both providers agree on deployed runtime code for the five Ethereum addresses grouped as factories by the DefiLlama adapter. Sourcify identifies two as V1 vaults and two as V2 factories. The fifth source remains unverified. The public Spearbit report identifies a reviewed V2 revision. | Reconcile factories and all instances with an official V2 deployment inventory. Resolve the abbreviated report revision and bind it to reviewed source paths. |
| 136 | [Twyne](https://defillama.com/protocol/twyne) | $9,194,131 | Both providers agree on the two Ethereum factory runtimes from the DefiLlama adapter and on the ERC-1967 route of the collateral factory. Sourcify exactly matches that proxy and its implementation. | Reconcile the official Ethereum deployment manifest, enumerate factory instances, verify implementation sources, and map the public report scopes. |

## Evidence

- [Pinned runtime and routing receipts](deployment-receipts.json)
- [xDai reviewed-source comparisons and report citation](xdai-reviewed-source.json)
- [Gnosis Ethereum bridge registry](https://docs.gnosischain.com/bridges/About%20Token%20Bridges/xdai-bridge)
- [Axis deployment registry](https://docs.axis.to/reference/contract-addresses) and [OpenZeppelin audit scope](https://www.openzeppelin.com/news/axis-coordinate-v2-contracts-audit)
- [Fira deployment registry](https://docs.fira.money/developers/deployment) and [Fira audit index](https://docs.fira.money/security-and-risk/audits)
- [Aera TVL adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/main/projects/aera/index.js) and [Spearbit report](https://github.com/aera-finance/aera-contracts-public/blob/main/v2/audits/spearbit/2023-09-22.pdf)
- [Twyne TVL adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/main/projects/twyne/index.js) and [Twyne contract repository](https://github.com/0xTwyne/twyne-contracts-v1)

The receipt records observed runtimes and explicitly distinguishes source identity from report scope. Catalog generation, per-callable status checks, regression comparisons and independent review are pending. Keep this draft open until they pass.
