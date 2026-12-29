# Aster Deposit Bridge on Ethereum

The scope is the Aster Deposit Bridge product on Ethereum at block 26,392,435. Aster lists the proxy under [Smart Contracts](https://docs.asterdexcorp.com/overview/smart-contracts.md#aster-deposit-bridge).

| Role | Pinned Ethereum address | Sourcify |
| --- | --- | --- |
| ERC-1967 vault proxy | `0x604DD02d620633Ae427888d41bfd15e38483736E` | Exact match |
| AstherusVault implementation | `0x2CC878ac49C3BF8B0f2B053af7845BA6590eEc4f` | Match |
| AstherusTimelock | `0x20f4e8cbf7c0062464e1496164b6847112ec41bf` | Exact match |
| AsterWithdrawValidator | `0x1006511304aada32ea80a259dcf140a6ecbd30dc` | Exact match |

Two RPC providers agreed on the implementation slot and on the vault's pinned timelock and withdrawal validator getters. Their pinned runtime bytes agree with all four Sourcify records. The verified ABIs contain 106 function, fallback and receive entries across the four sources. This inventory precedes proxy routing and source-level audit binding. [Pinned runtime receipt](pinned-runtime-check.json).

Dedaub's [immutable monitoring reference](https://github.com/Dedaub/monitoring-cli/blob/24bc9b1b617b857d8bc55bacba96c87b5c83b9c4/packages/dedaub-skills/dedaub_skills/skills/dedaub-monitoring/references/protocols/aster/bridge.md#4-addresses--ethereum-mainnet-chain-id-1) corroborates the four addresses and identifies the administrative Safe and legacy ApolloX treasury for scope reconciliation. The reference provides deployment provenance and contains no reviewed revision.

Aster lists an AsterVault report under [Audit Reports](https://docs.asterdexcorp.com/overview/audit-reports.md). The linked file endpoint returned a Page Not Found document. A canonical report with a cited reviewed revision, full deployment reconciliation and the four status checks remain open.
