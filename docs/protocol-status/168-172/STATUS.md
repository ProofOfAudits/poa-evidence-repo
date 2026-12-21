# Ethereum protocol evidence 168–172

DeFiLlama lists these five products. The screening snapshot used catalog `20adccac207363ec5cf2e5039fc62ee9ef38bdde` and 13 open evidence PRs. The five product names and aliases do not match active catalog builds or listed pending products. Address-level overlap, deployment closure at Ethereum block 26,392,435, and callable audit status are being verified.

| DeFiLlama | Proposed deployment boundary | Primary records |
| --- | --- | --- |
| [Interest Protocol](https://defillama.com/protocol/interest-protocol) | GFX Labs Ethereum lending system and USDI | [Official contracts and governance proposals](https://github.com/gfx-labs/ip-contracts), [Dedaub report](https://github.com/gfx-labs/ip-contracts/blob/master/audit/GFX_IP_Protocol_Audit_Report.pdf) |
| [Tokenlon AMM](https://defillama.com/protocol/tokenlon-amm) | Ethereum V5 settlement and routing product | [Official mainnet list](https://github.com/consenlabs/tokenlon-contracts/tree/v5#deployed-contracts-mainnet), [official report archive](https://github.com/consenlabs/tokenlon-contracts/tree/v5/audits) |
| [Amphor](https://defillama.com/protocol/amphor) | Ethereum synthetic vault product | [Official deployment broadcasts and audit archive](https://github.com/AmphorProtocol/synthetic-vault) |
| [Bunni V1](https://defillama.com/protocol/bunni-v1) | Ethereum V1 position-wrapper product | [Official deployment list](https://github.com/ZeframLou/bunni/blob/main/deployments/mainnet.json), [yAudit report](https://reports.yaudit.dev/reports/08-2022-Bunni/) |
| [Sense](https://defillama.com/protocol/sense) | Ethereum V1 yield-tokenization product | [Official mainnet deployments](https://github.com/sense-finance/sense-v1/tree/dev/pkg/deployments/deployed/mainnet), [official report archive](https://github.com/sense-finance/sense-v1/tree/dev/audits) |

## Deployment census checkpoint

The attached census records a first pass against MEV Blocker and Tenderly at the catalog pin. This stage records provider agreement and exact address-level Sourcify runtime linkage. Build generation, report scope, and the four status checks are pending.

| Product | Registry addresses checked | Runtime linked to Sourcify |
| --- | ---: | ---: |
| Interest Protocol | 13 | 13 |
| Tokenlon V5 | 11 settlement and token addresses | 11 |
| Amphor synthetic vaults | 3 | 3 |
| Bunni V1 | 3 | 3 |
| Sense V1.2 | 9 | 4 |

The census also follows three unique proxy slot addresses outside those initial rows. Interest's current VaultController and USDI implementations have matching deployed bytes from the RPC providers, while Sourcify's lookup returns 404. Sense V1.2 has five registry deployments awaiting a verified source channel. These are open source proofs. Bunni's official factory emitted 244 distinct token deployment events in the indexed range through the pin. Runtime class and supported source checks for those members are pending.

## Reproducible build checkpoint

The draft build includes 537 compiler-derived callable entries across the four products below. It remains outside the active catalog while the remaining deployment closure and report binding are verified.

- Interest Protocol Governance has 97 entries. Paired `implementation()` reads resolve the current Governor Charlie and token delegates. The governance product has its own deployment boundary. The lending and stablecoin contracts remain outside it.
- Tokenlon V5 Settlement has 247 entries in the initial compiler build. Dependency and audit reconciliation are in progress.
- Amphor Synthetic Vaults has 153 entries in the initial compiler build. The official zapper's runtime is source verified and needs to be added to the build.
- Bunni V1 Position Wrappers has 40 entries. The two providers matched all 244 `getBunniToken` lookups and complete runtimes. The compiler-declared immutable ranges are the only differences from the verified representative. Both providers returned zero EIP-1967 implementation slots for every member.

Sense's source inventory remains incomplete. The initial overlap scan found zero matching addresses across `main` and the 13 pending PRs for the 291-address input. It must be rerun against the final batch.
