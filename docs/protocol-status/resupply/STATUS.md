# Resupply on Ethereum

The catalog uses Ethereum block 26,392,435, hash `0xb91f33be3eab6abc885f2ef8adfb404f72a328fb053c4a68180b635415222a54`. Tenderly and Blast agreed on the pinned runtime, proxy and beacon slot reads. The 79-address protocol manifest and the active Voter in the address guide were reconciled with live code. [Manifest](https://github.com/resupplyfi/resupply/blob/main/deployment/contracts.json) · [Address guide](https://docs.resupply.finance/faq/contract-addresses)

The catalog contains 75 code addresses and 2,623 callable entries, including EIP-1967 implementations and the multisig's Safe singleton. Three receiver clones share the verified SimpleReceiver template. Their pinned addresses and exact runtime routes are in the accompanying clone record. Six registry entries are external Curve pools and gauges with Vyper source.

The Treasury Manager shell at `0x4cf97a55d58aad14c493a46c8151a0bfffb10403` now has a Sourcify creation and runtime match. Public compiler inputs reproduced the full runtime and the compiled creation code matched the deployment transaction prefix. [Sourcify record](https://sourcify.dev/server/v2/contract/1/0x4cf97a55d58aad14c493a46c8151a0bfffb10403) · [Deployment](https://etherscan.io/tx/0x237328831813a728efa77e5b633e93eef71c1e291926f80f74d4c6c0bb334f24)

Report bindings retain scope differences between the original core review, the later inflation and sreUSD reviews, and the CurveLend Operator reviews. Files found only in later, fix-labelled revisions do not inherit the earlier scope. The same source path may have different deployed contents across contracts, so comparisons apply to the listed contract IDs. [Protocol audit archive](https://github.com/resupplyfi/resupply/tree/main/audits) · [Publisher report archive](https://reports.yaudit.dev/)

| Audit status | Callable entries |
| --- | ---: |
| Audited, same code | 1,509 |
| Audited earlier version, code changed | 591 |
| Audit found, code not confirmed | 82 |
| No report found yet | 441 |

The OpenZeppelin 5.0 release review names the canonical repository's UUPS file. The separately transpiled UUPS file in four deployed builds matches the upgradeable repository at v5.3.0 and v5.4.0. The repository boundary applies to 12 callable entries. The six external Curve deployments remain outside this Solidity catalog.
