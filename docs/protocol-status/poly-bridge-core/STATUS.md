# Poly Network Ethereum bridge core

The official Ethereum documentation lists LockProxy. At Ethereum block 26,392,435, two providers agreed on the links from LockProxy to the manager registry, from that registry to the active manager, and from the active manager to the data contract. The same four runtimes match the Sourcify bundles. The catalog covers their 70 callable entries. Historical managers and separate swap deployments are outside this core entry.

BlockSec and PeckShield both identify reviewed commit 2b1cbe073e40a7bd26022d1cda9341b4780d07ee. BlockSec lists the reviewed contracts on pages 4–5 and PeckShield on pages 4–5. Compiler-defined bodies distinguish the named contracts from the inherited Ownable and Pausable bodies in the flattened deployed sources. The same-code evidence applies to the normalized LockProxy, EthCrossChainData, and UpgradableECCM bodies. The deployed EthCrossChainManager and EthCrossChainManagerProxy bodies differ from their reviewed counterparts. For the proxy, this comparison describes a differing reviewed source version. Its Ethereum deployment predates the audit commit.

BlockSec documents a limited fix check on page 4. PeckShield identifies the post-fix revision c6b86da on page 5. These follow-up references do not change the bridge-core comparisons.

| Explorer status | Entries |
| --- | ---: |
| Audited, same code | 33 |
| Audited earlier version, code changed | 18 |
| Audit found, code not confirmed | 0 |
| No report found yet | 19 |

[Official Ethereum deployment](https://github.com/polynetwork/dev-docs/blob/35a507308721001769fb4f13e7f42463427acda2/Core_Smart_Contract/Contract/LockProxy.md#ethereum) · [BlockSec report](https://raw.githubusercontent.com/polynetwork/audit-report/6c52e5516e4a23b44d0c252d2bedfbd5a347e12c/BlockSec/BlockSec-Audit-Report-PolyNetwork-final.pdf) · [PeckShield report](https://raw.githubusercontent.com/polynetwork/audit-report/6c52e5516e4a23b44d0c252d2bedfbd5a347e12c/PeckShield/PeckShield-Audit-Report-PolyNetwork-final.pdf)
