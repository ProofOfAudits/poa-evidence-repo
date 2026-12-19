# Ethereum candidates 114–118

DeFiLlama Ethereum TVL observed on 2026-12-19. Main at bed735c1434765d8dd6008ad3559ce0f349ef8e5 and the live catalog each listed 113 builds. The open PR review covered #69, #57, #56, #55, #47, #46, #45, #31 and #16. The proposed build IDs are unique. Final deployment address reconciliation is pending.

| Slot | Candidate | Ethereum TVL (USD) | Deployment registry | Audit index |
| --- | --- | ---: | --- | --- |
| 114 | [Aegis YUSD](https://defillama.com/protocol/aegis-yusd) | 33,027,451 | [Addresses](https://docs.aegis.im/smart-contracts) | [Reports](https://docs.aegis.im/audits) |
| 115 | [Noon](https://defillama.com/protocol/noon) | 26,961,931 | [Addresses](https://docs.noon.capital/6.-resources/contracts-and-oracles) | [Reports](https://docs.noon.capital/5.-the-security-framework/smart-contract-security-and-audits) |
| 116 | [StakeStone STONE](https://defillama.com/protocol/stakestone-stone) | 11,793,424 | [Addresses](https://docs.stakestone.io/stakestone/developers/smart-contracts-address_stone) | [Reports](https://docs.stakestone.io/stakestone/additionals/audits-and-security) |
| 117 | [YO Protocol](https://defillama.com/protocol/yo-protocol) | 14,321,422 | [Addresses](https://docs.yo.xyz/protocol/contract-addresses) | [Reports](https://docs.yo.xyz/protocol/security-audits) |
| 118 | [Circle xReserve Ethereum](https://defillama.com/protocol/usdcx) | 61,597,595 | [Addresses](https://docs.stacks.co/learn/bridging/usdcx/contracts) | [Reports](https://www.circle.com/xreserve) |

Circle xReserve covers the Ethereum reserve for the USDCx listing. Aegis covers YUSD and sYUSD. StakeStone covers the ETH-backed STONE product. The deployment boundary is Ethereum block 26,392,435.

Hold this draft until catalog completeness, callable classifications, the four status checks, published-row comparison and independent review are complete.

## Evidence checkpoint

The reference build and its paired pinned runtime receipts are in the draft catalog. The expanded draft includes newly registered proxy, administrator, registry, adapter and gateway sources. The audit-status receipts record the first checker findings, with open rows left unchecked while their report scope is verified.

Pinned read-only calls discovered two Aegis dependencies, a StakeStone strategy and five registered xReserve domains. The draft receipts preserve these paths for the completeness pass. No release has been activated.
