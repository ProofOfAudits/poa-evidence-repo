# Public implementation sources

Public lookup covered all 98 implementation addresses in the [deployment census](implementation-census.csv). Sourcify supplied 91 verified records whose on-chain runtime matched the pinned hash. Blockscout supplied one additional fully verified record with the same runtime hash. Six addresses had no qualifying source record from those two registries. Two of those later reproduced exactly from the official stake.link deployment revision. Four CIAN addresses still need a qualifying implementation source. [Follow-up source checks](LIVE-REPLACEMENTS.md)

The table records the discovery results before the [seven deployments were added](ADDED-IMPLEMENTATIONS.md). The registry CSV marks their current coverage.

| Protocol | Implementations outside the catalog at discovery | Matched public source | ABI entries on those implementations |
| --- | ---: | ---: | ---: |
| CAP | 11 | 11 | 166 |
| 3Jane | 6 | 6 | 179 |
| CIAN | 33 | 29 | 1,336 |
| stake.link | 25 | 23 | 894 |
| Vesper | 16 | 16 | 671 |
| **Total** | **91** | **85** | **3,246** |

The ABI count is per verified implementation address. Shared signatures can appear at multiple addresses. The catalog now includes all 85 matched implementations, including the separate CAP governance build and the 54 added in the final intake. The coverage CSV retains the lookup outcome for each address. [Final implementation intake](FINAL-IMPLEMENTATION-INTAKE.md) The separate Yearn strategy is outside the original implementation census. [Follow-up deployments](FOLLOW-UP-DEPLOYMENTS.md) [Registry results](implementation-source-coverage.csv) · [Discovered ABI entries](discovered-implementation-abi.csv)

## Nine priority deployments

Two Ethereum providers agreed on the proxy runtime, implementation slot and implementation runtime for all nine at block 26,651,865. Each agreed with its earlier pinned evidence. [Live receipt with full addresses and source registry links](implementation-shortlist-live.json)

| Protocol | Product | Implementation ABI entries | Catalog coverage |
| --- | --- | ---: | --- |
| CAP | Debt USDC | 16 | Catalogued |
| 3Jane | USD3 | 40 | Catalogued |
| 3Jane | sUSD3 | 36 | Catalogued |
| CIAN | rsETH Yield Layer vault | 82 | Catalogued |
| CIAN | BTCLST Yield Layer vault | 76 | Catalogued |
| CIAN | uniBTC Yield Layer vault | 75 | Catalogued |
| stake.link | LINK Priority Pool | 51 | Catalogued |
| Vesper | vaETH | 72 | Catalogued |
| Vesper | vaSTETH | 67 | Catalogued |
| **Total** | | **515** | |

## Report leads

- CAP's Sherlock report names DebtToken.sol at the initial review revision 0a57fbf. The deployed defining file matches that Git file after normalization. Inherited definitions still need their own comparisons. [Sherlock report](https://github.com/cap-labs-dev/cap-audits/blob/996b94bd3cee2096b284cc49d8be9c20475a76b5/2025-09-03-Sherlock.pdf)
- 3Jane's May 2026 assessment lists USD3.sol and sUSD3.sol and limits the review to production changes in PR 116. Both deployed files differ from its initial revision b593f05. The reviewed diff and inherited dependencies need function-level mapping. [3Jane report](https://github.com/3jane-protocol/audits/blob/1a852c43fb6047a71fc772b23a09152dce9c5618/yaudit-usd3-susd3-may-2026-audit.pdf)
- CIAN's Ackee report includes non-strategy contracts and cites revision 54e9538. The report provides no public repository for that revision. The vaults have verified deployed source records. [CIAN assessment](https://github.com/Ackee-Blockchain/public-audit-reports/blob/master/2025/ackee-blockchain-cian-yield-layer-report.pdf)
- Trust Security names PriorityPool.sol and separates reviewed revision 38ee079 from mitigation revision f8ee1b5. An explicit fetch of 38ee079 from the public repo did not resolve. [stake.link audit archive](https://github.com/stakedotlink/contracts/tree/fea9c3db03524dd1777db1ef9ec6e0e718058a8d/audits)
- Coinspect's January 2022 table lists VETH.sol at revision 9aaa264. The public pool repository did not serve that revision in the prior round. The Vesper vaults need a digest-backed source comparison. [Vesper audit archive](https://github.com/vesperfi/doc/tree/main/audit/v3%2B)
