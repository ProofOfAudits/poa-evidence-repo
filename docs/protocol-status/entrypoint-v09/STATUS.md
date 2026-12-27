# ERC-4337 EntryPoint v0.9 on Ethereum

Ethereum block 26,392,435. The [official v0.9.0 release](https://github.com/eth-infinitism/account-abstraction/releases/tag/v0.9.0) lists both core contracts. Sample accounts and paymasters are outside this release's core deployment list.

| Contract | Release address | Runtime size |
| --- | --- | ---: |
| EntryPoint | `0x433709009B8330FDa32311DF1C2AFA402eD8D009` | 22,425 bytes |
| SenderCreator | `0x0A630a99Df908A81115A3022927Be82f9299987e` | 1,210 bytes |

Two independent Ethereum RPC providers agreed on nine reads, including both runtimes and EntryPoint's `senderCreator()` route. Both runtimes match the Sourcify exact-match records.

[Cantina's v0.9 report](https://raw.githubusercontent.com/eth-infinitism/account-abstraction/1c6b669d0eea734e09a87e095ba15e076151718a/audits/ERC-4337%20Account%20Abstraction%20v0.9%20Security%20Review%20-%20Cantina.pdf) identifies both reviewed revisions on PDF page 4. The deployed copies of `EntryPoint.sol`, `NonceManager.sol`, `StakeManager.sol`, and `SenderCreator.sol` are byte-identical to `f54584edd4c627e084d04c315dcabda48a6b9ea9`. The report cites the first two files individually and explicitly describes a holistic review of the repository at that revision. The SHA-256 is `853a12e5a7b925a34a60c2d54cb21a0d51752aa4634ed1cb750a901dd9850449`.

[OpenZeppelin's Contracts 5.0 audit](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/acd4ff74de833399287ed6b31b4debf6b2b35527/audits/2023-10-v5.0.pdf) names the inherited `EIP712.sol` on PDF page 7. The deployed file differs from the audited `8fff875589443c607ac4ef2d201a6d8bec5a43c8` by four normalized statement edits. It matches the file deployed in EntryPoint v0.8 byte for byte. Later OpenZeppelin reports either omit the file or review diffs in which the file has zero normalized statement edits. The SHA-256 is `681c82a5473517130c616b5868e42217c05c79f976327153c25d2f72cd4e639e`.

| Catalog status | Callable entries |
| --- | ---: |
| Audited, same code | 25 |
| Audited earlier version, code changed | 1 |
| Audit found, code not confirmed | 0 |
| No report found yet | 0 |

All four new-protocol status checks passed with zero unchecked entries. The production exporter produced identical evidence records for all 144,429 previous rows. The [verification receipt](release-checks.json) records the counts and export hashes.
