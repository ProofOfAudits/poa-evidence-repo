# Yearn SSB strategy on Ethereum

The MixBytes deployment list names four Ethereum addresses. The strategy implementation is `0x9cff0533972da48ac05a00a375cc1a65e87da7ec`. The other three addresses are direct EIP-1167 clones with their own storage, and both Ethereum providers reproduced the canonical forwarding runtime of each clone. The implementation has an exact Sourcify match. The catalog includes 60 callable entries per address, for 240 callable rows.

[The MixBytes SSB deployment list](https://raw.githubusercontent.com/yearn/yearn-security/5926ebdd9a441a47d334ba31a43f0b3565931144/audits/20220123_Mixbytes_yearn_strategy_ssb/Mixbytes_-_Yearn_Strategy_SSB_Security_Audit_Report.pdf#page=7) · [Pinned read evidence](../../../data/catalog/pinned-state-yearn-ssb-2026-12-20.json)

## Audit scope

MixBytes names Strategy.sol at `e49d07a` in its SSB scope. The deployed defining Strategy body matches that revision after normalization. The 28 Strategy selectors therefore contribute 112 **Audited, same code** rows across the four addresses. The report separately identifies `edbac16` as the final revision with fixes.

The inherited BaseStrategy code differs from the exact revisions named in the MixBytes Vault V2 Solidity assessment and Trail of Bits’ Yearn V2 assessment. Those 32 inherited selectors contribute 128 **Audited earlier version, code changed** rows across the same four addresses. Trail of Bits’ separate PR #273 review covered a Vault.vy change.

[SSB MixBytes report](https://raw.githubusercontent.com/yearn/yearn-security/5926ebdd9a441a47d334ba31a43f0b3565931144/audits/20220123_Mixbytes_yearn_strategy_ssb/Mixbytes_-_Yearn_Strategy_SSB_Security_Audit_Report.pdf) · [MixBytes BaseStrategy review](https://raw.githubusercontent.com/yearn/yearn-security/5926ebdd9a441a47d334ba31a43f0b3565931144/audits/202012_MixBytes_yearn-vaults/MixBytes_Yearn_Vault_v_2_Smart_Contract_Audit_Report_Solidity_part.pdf) · [Trail of Bits Yearn V2 review](https://raw.githubusercontent.com/yearn/yearn-security/5926ebdd9a441a47d334ba31a43f0b3565931144/audits/20210719_ToB_yearn_vaultsv2/ToB_-_Yearn_Vault_v_2_Smart_Contracts_Audit_Report.pdf)
