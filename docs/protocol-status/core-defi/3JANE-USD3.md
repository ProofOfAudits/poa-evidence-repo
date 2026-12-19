# 3Jane USD3 and sUSD3

The two Ethereum vaults and their shared Yearn TokenizedStrategy add five addresses and 134 callable entries to the draft. The existing MorphoCredit coverage brings 3Jane to 171 entries. [3Jane official deployments](https://docs.3jane.xyz/developers/addresses.md)

| Contract | Proxy | Implementation | New entries |
| --- | --- | --- | ---: |
| USD3 | `0x056b269eb1f75477a8666ae8c7fe01b64dd55ecc` | `0xd1f1c3f485063712873285bf4ef25ab068f13893` | 41 |
| sUSD3 | `0xf689555121e529ff0463e191f9bd9d1e496164a7` | `0x6093d95f6c102163d19f5681e7d84997060bbaed` | 37 |
| Yearn TokenizedStrategy | | `0xd377919fa87120584b21279a491f82d5265a139c` | 54 |

dRPC and Tenderly agreed on all 25 reads in the updated 3Jane snapshot at Ethereum block 26,392,435. Both EIP-1967 slots name their verified implementations. The getter called through each proxy returns the same Yearn address. The verified Solidity fallback delegates selectors its own implementation does not handle. Of the 64 Yearn signatures, 53 reach Yearn from both vaults, and `setProfitMaxUnlockTime(uint256)` reaches Yearn only from sUSD3. USD3 implements that signature itself. The 54 Yearn entries are counted once. [Pinned receipt](../../../data/catalog/pinned-state-3jane-lending-2026-12-17.json) · [Selector-by-selector routing](3jane-yearn-selectors.csv)

The [follow-up batch](FOLLOW-UP-DEPLOYMENTS.md) adds USD3l. It delegates the same 54 Yearn selectors as sUSD3.

## Audit scope and status

The totals below describe the USD3 and sUSD3 intake.

- Sherlock’s preliminary report names the three 3Jane defining files on page 2. At initial revision `0e57037`, the deployed BaseStrategyUpgradeable definition matches after normalization. USD3.sol and sUSD3.sol differ. The final revision `4f84d41` is a fix. [Sherlock preliminary report](https://github.com/3jane-protocol/audits/blob/1a852c43fb6047a71fc772b23a09152dce9c5618/sherlock-2-audit.pdf)
- Electisec’s May 2026 report limits its scope to production Solidity changes introduced by PR #116. The change to BaseHooksUpgradeable at the initial reviewed revision affects the reporting path. The file-level status remains code not confirmed because the report does not establish whole-file scope. [Electisec report](https://github.com/3jane-protocol/audits/blob/1a852c43fb6047a71fc772b23a09152dce9c5618/yaudit-usd3-susd3-may-2026-audit.pdf) · [PR #116](https://github.com/3jane-protocol/moneymarket-contracts/pull/116)
- Guardian’s August 2026 report references the BaseHooksUpgradeable deposit path in a finding on page 44. The live definition matches the reported main review revision, but page 6’s exact scope table omits this dependency. The finding does not establish review scope for the 17 callable definitions in that file. [Guardian report](https://github.com/3jane-protocol/audits/blob/1a852c43fb6047a71fc772b23a09152dce9c5618/guardian-lcc-august-2026-audit.pdf)
- The deployed Yearn TokenizedStrategy definition matches the upstream v3.0.4 contract body after normalization. It differs from the bodies at the reviewed ChainSecurity and Statemind revisions. Earlier-version credit covers the Yearn defining contract. [Yearn v3.0.4 source](https://github.com/yearn/tokenized-strategy/blob/82806289f967590c4efbf6bc3d237e4e7f0a0966/src/TokenizedStrategy.sol) · [Yearn reports](https://github.com/yearn/tokenized-strategy/tree/9b7a1811d8e63e28fc59f54aa0c1f98e6b2e307a/audits)
- The two vault proxy fallbacks resolve to the vendored OpenZeppelin Proxy.sol. Its defining source differs from the corresponding OpenZeppelin 5.0 audit phase. [OpenZeppelin report](https://github.com/OpenZeppelin/openzeppelin-contracts/blob/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits/2023-10-v5.0.pdf)

| Scope | Same code | Earlier version | Code not confirmed | No report found yet | Entries |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3Jane additions | 16 | 101 | 17 | 0 | 134 |
| 3Jane including MorphoCredit | 37 | 117 | 17 | 0 | 171 |
| All five protocols in PR #54 | 65 | 254 | 574 | 98 | 991 |

All four checks passed with zero failures and zero unavailable rows. The 857 previously exported rows are identical. The repository verifier passed for 100 protocol builds and 101,043 callable entries. [Function inventory](functions.csv) · [Checker patch](3jane-checker-registration.patch)
