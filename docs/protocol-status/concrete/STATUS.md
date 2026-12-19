# Concrete Ethereum vault coverage

The release covers 35 of the 45 Ethereum vault addresses in Concrete's positive-TVL API response, plus 18 distinct implementation and support addresses. Forty-eight addresses have separate entries and five vaults are grouped with a source-backed proxy that has identical runtime and the same implementation route. PublicNode and Blast agreed on 53 runtime hashes and 35 implementation routes at Ethereum block 26,666,296. The catalog includes 1,183 callable entries.

Sources for the deployment census are the [Concrete vault API](https://apy.api.concrete.xyz/v1/vault:tvl/all) and the [official Ethereum deployment list](https://github.com/Blueprint-Finance/concrete-earn-v2-bug-bounty/blob/36a5408a3ed1e14a2fcd5e823eb7ca3d14760c2e/README.md#ethereum-mainnet-chain-id-1).

The ten vault omissions are the six legacy ERC-1167 vaults ctMorphoUSDC, ctTAClvlUSD, ctTACStone, ctTACezETH, ctMorphoWETH, and ctMorphoLBTC, plus ctUSDCyield, sEIGEN, ctBTCcx_Test, and ctDeltaWeETH. The legacy vault template and its six linked-library source matches are follow-up evidence. The release also leaves out the unverified live factory and timelock proxy surfaces and AllocateModule.

Halborn names the assessed short revisions `b1b7cec`, `c02454d` and `04b28ca`. Their public assessment files and quoted paths are held. The assessed revisions could not be fetched for source comparison. The repository's published snapshots are separate revisions. The OpenZeppelin proxy rows name the Contracts 5.0 report's reviewed Phase 2 source; those defining files differ after normalization.

| Audit status | Rows passing |
| --- | ---: |
| Same code | 0 |
| Earlier version | 30 |
| Code not confirmed | 690 |
| No report found | 463 |

All four status checkers reported zero failures and zero unavailable rows. Independent Codex review confirmed the audit hashes, scope citations, paired runtime and routing evidence, and the boundary of the deployment census.
