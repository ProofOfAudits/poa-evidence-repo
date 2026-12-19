# CIAN Yield Layer strategy deployments

This intake adds all 23 source-matched CIAN implementations that remained in the discovery census, along with their 23 Ethereum proxy addresses. It adds 895 callable entries. Both providers agreed on 182 pinned reads for the expanded CIAN catalog at block 26,392,435. They also reproduced all 46 added runtime hashes and each EIP-1967 route at block 26,662,764. [Live receipt](cian-yield-layer-follow-on-live.json) · [Official addresses](https://docs.cian.app/yieldlayer/for-builders-developer-documentation/yield-layer-contracts.md)

| Scope | Same code | Earlier version | Code not confirmed | No report found yet | Entries |
| --- | ---: | ---: | ---: | ---: | ---: |
| New CIAN entries | 0 | 23 | 253 | 619 | 895 |
| All CIAN entries | 0 | 30 | 814 | 619 | 1,463 |
| All five protocols after this intake | 126 | 797 | 1,219 | 756 | 2,898 |

Ackee excludes strategies on PDF page 9. Shared non-strategy source retains the report’s scope where applicable, including the named OneInchCallerV6 file. The report’s reviewed revision remains unavailable for source comparison. Pausable and ownership credit depends on the defining source, and the OpenZeppelin proxy status comes from a separate comparison at the Phase 2 revision. [Ackee report](https://github.com/Ackee-Blockchain/public-audit-reports/blob/master/2025/ackee-blockchain-cian-yield-layer-report.pdf) · [CIAN audit register](https://docs.cian.app/yieldlayer/for-users-quick-start/audit-report)

All four status checks passed. The 2,003 prior exported rows remained unchanged. The repository verifier passed for 100 builds and 102,950 callable entries. Four other CIAN implementations in the census still need a qualifying source match. [Function inventory](functions.csv) · [Source coverage](implementation-source-coverage.csv)
