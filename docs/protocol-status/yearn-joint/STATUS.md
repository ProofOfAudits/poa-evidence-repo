# Yearn Joint Strategy on Ethereum

The MixBytes deployment table lists SushiJoint at `0x997f3e5cae4455cfd225b5e43d2382c7f6b7c6e4`, ProviderWeth at `0x26244f5b4a933c6e595665f08f8c76108195b755`, and ProviderUsdc at `0xb1bc173c2bcc98e8eede8af0443ace29b8fa2992`. The first two have 71 and 48 callable rows. ProviderUsdc has 48 rows and stores its state separately while its EIP-1167 runtime delegates to ProviderWeth. Two Ethereum providers agreed on the pinned runtime reads, and Sourcify identifies both code-bearing deployments.

[MixBytes deployment table](https://raw.githubusercontent.com/yearn/yearn-security/5926ebdd9a441a47d334ba31a43f0b3565931144/audits/20220409_Mixbytes_Yearn_Joint_Strategy/Mixbytes_-_Yearn_Joint_Strategy_Security_Audit_Report.pdf#page=7) · [Pinned runtime evidence](../../../data/catalog/pinned-state-yearn-joint-2026-12-19.json)

## Audit scope

MixBytes names five source files at Joint Strategy revision `035fd2d1d7bf30e79093675fa64a61267c566f49`. The defining code matches the deployed source for 93 callable rows across SushiJoint, HegicJoint, Joint, and ProviderStrategy. The fifth reviewed file, LPHedgingLib.sol, adds no separately callable rows to the scoped ABI inventory.

The separate MixBytes and Trail of Bits Yearn Vault V2 reports establish earlier BaseStrategy reviews. Source comparisons support **Audited earlier version, code changed** for 66 inherited BaseStrategy rows across ProviderWeth and ProviderUsdc. The eight inherited BaseStrategyInitializable rows have **No report found yet**. The reviewed MixBytes vault revisions lack this declaration. Trail of Bits names BaseStrategy in its review scope, and its revised source contains BaseStrategyInitializable as a separate declaration.

[Reviewed file comparisons](../../../data/supplements/full-version-yearn-joint.v1.json) · [Inherited source audit search](../../../data/supplements/full-version-yearn-joint-audit-search.v1.json)
