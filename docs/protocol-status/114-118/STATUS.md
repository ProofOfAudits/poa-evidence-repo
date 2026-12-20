# Ethereum candidates 114–118

DeFiLlama Ethereum TVL observed on 2026-12-19. Main at bed735c1434765d8dd6008ad3559ce0f349ef8e5 and the live catalog each listed 113 builds. The open PR review covered #69, #57, #56, #55, #47, #46, #45, #31 and #16. The proposed build IDs are unique. Subsequent draft #71 covers five distinct builds. Final deployment address reconciliation found no overlaps.

| Slot | Candidate | Ethereum TVL (USD) | Deployment registry | Audit index |
| --- | --- | ---: | --- | --- |
| 114 | [Aegis YUSD](https://defillama.com/protocol/aegis-yusd) | 33,027,451 | [Addresses](https://docs.aegis.im/smart-contracts) | [Reports](https://docs.aegis.im/audits) |
| 115 | [Noon](https://defillama.com/protocol/noon) | 26,961,931 | [Addresses](https://docs.noon.capital/6.-resources/contracts-and-oracles) | [Reports](https://docs.noon.capital/5.-the-security-framework/smart-contract-security-and-audits) |
| 116 | [Bancor V3](https://defillama.com/protocol/bancor-v3) | 8,892,333 | [Addresses](https://docs.bancor.network/developer-guides/contracts) | [Reports](https://github.com/bancorprotocol/contracts-v3/tree/97d7905b8548470e79d40ce02e09b006f555aa11/docs/audits) |
| 117 | [YO Protocol](https://defillama.com/protocol/yo-protocol) | 14,321,422 | [Addresses](https://docs.yo.xyz/protocol/contract-addresses) | [Reports](https://docs.yo.xyz/protocol/security-audits) |
| 118 | [Circle xReserve Ethereum](https://defillama.com/protocol/usdcx) | 61,597,595 | [Addresses](https://docs.stacks.co/learn/bridging/usdcx/contracts) | [Reports](https://www.circle.com/xreserve) |

Circle xReserve covers the Ethereum reserve for the USDCx listing. Aegis covers YUSD and sYUSD. Bancor covers the V3 Ethereum release and its pool tokens. The deployment boundary is Ethereum block 26,392,435.

The release checks and independent evidence review have passed. Production activation remains blocked by the deployment account.

## Evidence checkpoint

The reference build and its paired pinned runtime receipts are in the draft catalog. The expanded draft includes newly registered proxy, administrator, registry, adapter and gateway sources. The final audit-status receipts record the completed checker runs.

Pinned read-only calls discovered two Aegis dependencies, a StakeStone strategy and five registered xReserve domains. StakeStone was replaced because verified source for its active strategy remained unavailable. The exclusion receipt records the pinned runtime match between providers. The Bancor deployment catalog passed the structural verifier, including 148 pool token members and their factory. Paired pinned reads verified the routes, runtimes, and empty implementation slots of all pool tokens. Each member has an exact runtime match to the Sourcify snapshot. The deployment class differs only at the compiler’s immutable ranges. This is a draft.

The latest catalog covers 265 distinct addresses and 1,839 callable entries. It overlaps with no address in the checked catalog and open pull requests. The local website candidate accounts for exact audit searches with documented scope exclusions, enabling a zero-unchecked export. Independent Codex semantic review approved the five builds and the corrected Solmate source citations. The candidate status receipt records the validated rows and the scope of the reruns.

The evidence branch was rebased on bb5352e1162facdfaebde12dfc306fcfa45b8587, the main revision that added Avant avETH. The exact-exclusion handling is implemented in [veersec#191](https://github.com/ProofOfAudits/veersec/pull/191). Its Proof of Audits deployment check reports “Account is blocked” from [Vercel](https://vercel.com/knowledge/why-is-my-account-deployment-blocked). The live catalog still serves 113 builds. Keep this candidate in draft until the production status handler and the matching evidence release can be activated.

The 119-build release candidate is 141f17ce627cf07a774ec6c9b8f1c03185e82144d7d3db904ad288cb9036b7ca. Its release manifest check passed. The five builds are appended after Avant avETH to preserve the current catalog order. The integrated export matched all 335 Avant rows and all 1,839 new rows exactly. The separate preservation receipt shows the earlier catalog entries and evidence assets remain identical. The current main and open PR comparison found zero deployment-address overlaps.

The full catalog verifier passed on 119 builds and 113,394 callable entries. The integrated export preserved all 111,555 prior rows and matched all 1,839 new rows. All four status checks passed with zero failures and zero unavailable rows. The changed-code rerun checked all 709 rows.

The latest candidate rebases on Resupply at 8e7d62e85b435bd6307eb4585faebbba7aa188bd. The released-data manifest and [full catalog verification](https://github.com/ProofOfAudits/poa-evidence-repo/actions/runs/50597128489) passed for release 89769fc7285de84e08c91d655af9fb0cead5e112e0e2c2f4082a77117e3026d7, with 120 builds and 116,017 callable entries. The comparison preserved all 114,178 prior rows, including 2,623 Resupply rows, and matched every new row. The refreshed main and open PR comparison found no address overlaps.
