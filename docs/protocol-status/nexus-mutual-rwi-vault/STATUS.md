# Nexus Mutual RWI Vault on Ethereum

The [official GitHub Ignition registry](https://github.com/NexusMutual/rwi-vault/blob/c59807df35f63ed46d8e970c7b4e643831df2f1d/ignition/deployments/mainnet-1/deployed_addresses.json) and [release 1.2.0 config](https://github.com/NexusMutual/rwi-vault/blob/c59807df35f63ed46d8e970c7b4e643831df2f1d/release/1.2.0/config/deployments.json) identify the nine distinct Ethereum addresses below. Two providers agreed on all 30 catalog queries at block 26,392,435. This covers the three proxy addresses, their corresponding routes, and the independently callable bootstrap and replacement deployments.

| Deployment | Ethereum address |
| --- | --- |
| Vault proxy | `0xcAFeAA466736ac01e0AC9Ca72644beF348694731` |
| Vault implementation | `0xcafEA69A6a99F590701FD22e900712601bD82aca` |
| Locks proxy | `0xCAfea9Fdd3697990ae9E004182C4F89C05BCcAa2` |
| Locks implementation | `0xcafEa8B3109C9c6b764525466bB6da9FE2aFb56D` |
| Registry proxy and registry administrator alias | `0xcafeA3066fcB2050871630F76e894959223e1F56` |
| Registry implementation | `0xCAfEa926B15B367477Aa0fb9aC29D81608387085` |
| Temporary Registry implementation | `0x59Ec96568BD4d46eCEEf4815e790A764200c15A2` |
| Deterministic deployment helper | `0xfac7011663910F75CbE1E25539ec2D7529f93C3F` |
| Release 1.2.0 replacement Registry | `0xCafeA67428e42490f8cd567dbb18bde8311E149d` |

The three proxy shells have identical pinned runtime bytecode. The Registry shell uses the Sourcify-verified Vault shell as its code representative, with a separate runtime and implementation-slot receipt at the Registry address. Locks and Vault both point to the original Registry proxy. Locks also points to the Vault proxy. The replacement Registry was already deployed at the pin. The Vault's Circle USDC asset and the Governor and operator Safe accounts are external infrastructure. The [Ignition module](https://github.com/NexusMutual/rwi-vault/blob/c59807df35f63ed46d8e970c7b4e643831df2f1d/ignition/modules/MainnetDeployment.ts#L19-L21) identifies the Safe authorities.

The [iosiro report](https://iosiro.com/audits/nexus-mutual-rwi-vault-smart-contract-audit#scope) names initial reviewed revision `ce47d1e0e7e59ebf3104fc76606a771497e2390e` and final reviewed revision `326d4ab0b75acfbc0500a1bd021beee17955fa2a`. The held original HTML response has SHA-256 `40b536379588fc40f31d21ecd1f8643a301dad8972c3658c946342208eee5f38`. The scope lists six defining files and expressly excludes the rest. The report accounts for proxy test coverage separately. The Vault and Locks defining files match at the final reviewed revision. The active, bootstrap and replacement Registry defining files differ from both reviewed versions.

| Status | Callable entries |
| --- | ---: |
| Audited, same code | 65 |
| Audited earlier version, code changed | 76 |
| Audit found, code not confirmed | 0 |
| No report found yet | 9 |
