# UNCX Token Vesting on Ethereum

UNCX lists the legacy TokenVesting contract at `0xdba68f07d1b7ca219f78ae8582c213d975c25caf` and the V2 VestingManager at `0xa98f06312b7614523d0f5e725e15fd20fb1b99f5`. Their ABIs contribute 44 and 47 callable entries. The manager’s pinned getter reads identify VestingCalculator at `0xa878f580cca386dcee5226b7c3d455e35f62aac4` and VestingSVGGenerator at `0x2e697f70369218c361cef54cbbac492d512c1745`, each with two callable rows. All four direct deployments match their Sourcify sources and the runtime reads from two Ethereum providers.

[Official Ethereum registry](https://docs.uncx.network/guides/for-developers/token-vesting/contracts/) · [Pinned runtime and helper evidence](../../../data/catalog/pinned-state-uncx-vesting-2026-12-20.json)

## Audit scope

Chainsulting identifies the legacy Ethereum address and scopes the TokenVesting contract. Its published reviewed fingerprint differs from the verified main file. Its 41 defining rows therefore show **Audit found, code not confirmed**. The three inherited legacy Ownable rows compare to the report’s explicitly cited OpenZeppelin v4.0.0 dependency, with only the relative Context import changed.

OpenZeppelin’s Contracts 5.0 Release audit names the defining Ownable, Ownable2Step and ERC721 files in Phase 3 at `b027c3541c03348767b62d45721eaa7d50f02b65`. Three V2 Ownable2Step rows match that revision. The 14 Ownable and ERC721 rows differ from the scoped revision and show **Audited earlier version, code changed**. The 34 rows defined by VestingManager, VestingCalculator and VestingSVGGenerator display **No report found yet**.

[Report citations and comparisons](../../../data/supplements/full-version-uncx-vesting.v1.json) · [V2 audit search](../../../data/supplements/full-version-uncx-vesting-audit-search.v1.json)
