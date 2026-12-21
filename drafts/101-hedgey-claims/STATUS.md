# Hedgey ClaimCampaigns on Ethereum

The catalog covers two Ethereum ClaimCampaigns deployments. The retired deployment at `0xbc452fdc8f851d7c5b72e1fe74dfb63bb793d511` contributes 10 callable rows. The replacement at `0x8a2725a6f04816a5274ddd9feadd3bd0c253c1a6` contributes 22. Both are direct deployments with exact Sourcify matches and matching runtime observations from two Ethereum providers. The historical capture also establishes when each deployment had code. Separate vesting, lockup and delegated claims products have their own deployment scope.

[Historical registry](https://github.com/hedgey-finance/Locked_VestingTokenPlans/blob/506081ded84c794753faf06ec87bd37bb85a15e6/README.md) · [Replacement registry](https://github.com/hedgey-finance/ClaimCampaigns/blob/779a03f929d029f6d82f11acad93c7b11ffee9ce/README.md) · [Runtime evidence](historical-runtime.json)

## Audit scope

ConsenSys Diligence lists the legacy ClaimCampaigns file in the original scope at `6a5ff58`. The deployed file differs. The August update reviews changes addressing specific mitigations and adds PlanDelegator to the report scope. All ten legacy rows have **Audited earlier version, code changed**.

Resonance Security names `1518e2a` as the latest reviewed revision on page 6. The replacement ClaimCampaigns source matches the reviewed file after line-ending normalization. Resonance excludes external and standard libraries. OpenZeppelin Contracts 5.0 separately covers ERC721Holder with matching normalized statements and EIP712 with changed statements.

Across both deployments, 20 rows have **Audited, same code**, 11 have **Audited earlier version, code changed**, and one has **No report found yet** for its defining source. The four status checks and the independent scope review passed.

[Callable audit groups](functions.csv) · [Report scope and exclusions](report-scope.csv) · [Report bindings and source comparisons](../../data/supplements/full-version-hedgey-claims.v1.json)
