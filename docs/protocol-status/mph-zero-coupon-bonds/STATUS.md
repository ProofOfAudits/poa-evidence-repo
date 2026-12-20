# 88mph Zero Coupon Bonds

This entry covers the four Ethereum bond series in the official 88mph address registry and their shared factory and implementation. Two independent Ethereum providers returned the same bytecode for all six addresses at block 26,392,435. Each series uses a canonical ERC-1167 runtime that embeds the verified bond implementation. The catalog has 109 callable entries across the six addresses.

| Explorer status | Entries |
| --- | ---: |
| Audited, same code | 69 |
| Audited earlier version, code changed | 40 |
| Audit found, code not confirmed | 0 |
| No report found yet | 0 |

PeckShield names the reviewed revision on page 5 and expressly scopes the bond and factory files. CertiK names the same revision on page 3 and scopes the same two files on page 4. The deployed defining files match the reviewed revision byte for byte. The 40 inherited ERC20 entries use OpenZeppelin 2.5.1. Their defining file differs from the file named in Level K's OpenZeppelin 2.0 review.

[Official deployment registry](https://github.com/88mphapp/docs/blob/a728defe9e4c91951cdbe673dbdb4bf2af58ef96/docs/addresses.md) · [PeckShield report](https://raw.githubusercontent.com/peckshield/publications/eb2d63a95ea0e0de82dbcb9a751ed38b67df8c6b/audit_reports/peckshield-audit-report-88mph%20Zero%20Coupon%20Bonds-v1.0.pdf) · [CertiK report](https://files.safe.de.fi/safe/files/audit/pdf/REP_88mph_19_02_2021.pdf) · [Level K report](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/master/audits/2018-10.pdf)
