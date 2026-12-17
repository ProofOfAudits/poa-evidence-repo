# Ethereum deployments 87–89

Draft on #49 at e586534. [Contracts and runtime hashes](contracts.csv) lists each address once. [Function evidence](functions.csv) maps every signature to its defining file, lines, comparison revision and report page. Counts are per contract. Seven Bob share tokens expose the same interface.

| Deployment | Contracts | Callable | Same code | Earlier version | Code unconfirmed | No report found yet |
|---|---:|---:|---:|---:|---:|---:|
| #87 Sablier Bob and Escrow v1.0 | 10 | 168 | 44 | 124 | 0 | 0 |
| #88 Sablier Airdrops v3.0 factories | 5 | 36 | 36 | 0 | 0 | 0 |
| #89 ERC-4337 SimpleAccount and Simple7702Account v0.8 | 3 | 34 | 16 | 18 | 0 | 0 |
| **Total** | **18** | **238** | **96** | **142** | **0** | **0** |

## Deployment boundaries

- [Bob SDK broadcast](https://github.com/sablier-labs/sdk/blob/a50297525394a41e0d261c6bbae5db179b42412d/deployments/bob/v1.0/broadcasts/mainnet.json) lists Bob, Escrow and the Lido adapter. The adapter points to Bob. At block 26,392,435, nextVaultId() returned 8. Calling getShareToken for IDs 1 through 7 gave the seven deployed share contracts. Their runtime recompilations use the verified Bob compilation sources, including BobVaultShare.sol.
- [Airdrops SDK broadcast](https://github.com/sablier-labs/sdk/blob/a50297525394a41e0d261c6bbae5db179b42412d/deployments/airdrops/v3.0/broadcasts/mainnet.json) lists Execute, Instant, LL, LT and VCA factories. All five are included. User-created campaigns have separate deployments outside this factory inventory. All eight SDK roots returned the same comptroller, 0x0000008ABbFf7a84a2fE09f9A9b74D3BC2072399. Its proxy and implementation are already covered by Sablier Flow in #48.
- [ERC-4337 v0.8 deployment directory](https://github.com/eth-infinitism/account-abstraction/tree/4cbc06072cdc19fd60f285c5997f4f7f57a588de/deployments/ethereum) lists EntryPoint, SimpleAccountFactory and Simple7702Account. EntryPoint and its SenderCreator are already in entrypoint-v08. This build includes both wallet roots plus the factory's accountImplementation() result. Recompiling SimpleAccount from the verified factory inputs matched its deployed runtime outside compiler-declared immutable fields. Delegated externally owned accounts and user-created proxy instances are separate from this code inventory.

At the pinned block, eth.drpc.org and rpc.mevblocker.io agreed on 78 reads across three extensions. These include code, implementation and beacon slots, and getter results. A [second comparison at block 26,649,004](live-check.json) found all 18 runtimes unchanged. Both reference accounts returned the v0.8 EntryPoint address at that block.

Nine contracts have exact Sourcify matches. Eight use checksum-pinned compiler rebuilds with only compiler-declared immutable ranges excluded. The LT factory uses a separate evidence path. A local compile from the metadata source subset produced different bytecode (22,496 bytes versus 20,682). The official [SDK artifact](https://github.com/sablier-labs/sdk/blob/a50297525394a41e0d261c6bbae5db179b42412d/deployments/airdrops/v3.0/artifacts/SablierFactoryMerkleLT.json) matches the on-chain runtime byte for byte. Its embedded IPFS digest authenticates the compiler metadata, which authenticates the ABI and every source file by hash. Run `node verify-lt.mjs /path/to/SablierFactoryMerkleLT.json` here to repeat this check. Review this exception to the usual registry workflow before handoff.

## ERC-4337 wallet instances

The [wallet register](wallet-proxies.csv) covers 609 distinct factory-created proxies with deployed code and nonempty implementation slots at block 26,392,435. The [runtime evidence](proxy-evidence.json) includes the two proxy runtime byte strings and the storage slot. These addresses do not add separate copies of the reference functions to the catalog.

| Factory | Confirmed proxies | Reference implementation | Other implementation |
|---|---:|---:|---:|
| v0.6 | 591 | 590 | 1 |
| v0.8 | 18 | 18 | 0 |

Discovery used the [Blockscout internal transactions API](https://eth.blockscout.com/api) with module=account, action=txlistinternal, each factory address, startblock=0 and endblock=26392435. Filter successful creations by the factory, remove its own initial implementation, then group by created address. Where the index returned more than one trace for an address, both references are retained. Blockscout warned that some internal transactions were still being processed. These totals are lower bounds.

For each address, Blast and MEV Blocker agreed on eth_getCode and the ERC-1967 implementation slot via eth_getStorageAt. Proxy 0x397f2a590b6e943084594f202a61cf414cd64a42 points to 0x143267e334cc338eb22ac118747074b3cbf5ddf6. We confirmed code there but found no verified source on Sourcify or Blockscout. Its functions remain outside the catalog. No reference audit credit is assigned to this implementation.

## Scope decisions

- [Cyfrin, March 25, 2026](https://github.com/sablier-labs/audits/blob/930e5b6051212663031983be64753f24a72fe029/bob/v1.0/20260325_cyfrin.pdf) lists the Bob files on page 6 and distinguishes audit commit 9fbc34f8 from fix commit ffae958 on page 9. The additional review addresses enterWithNativeToken. The [formal verification report](https://github.com/sablier-labs/audits/blob/930e5b6051212663031983be64753f24a72fe029/bob/v1.0/20260327_cyfrin_fv.pdf) likewise separates audit and mitigation revisions. We use the initial revision for whole files. Earlier-version status on a file does not imply every function changed.
- [Cantina, March 18, 2026](https://github.com/sablier-labs/audits/blob/930e5b6051212663031983be64753f24a72fe029/airdrops/v3.0/20260318_cantina.pdf) explicitly confirms a holistic review at f9c14e2f. Pages 4–5 include the factories, their base and the shared Comptrollerable source.
- [Spearbit, March 25, 2025](https://github.com/eth-infinitism/account-abstraction/tree/4cbc06072cdc19fd60f285c5997f4f7f57a588de/audits) identifies the account-abstraction repository and ed8a5c79 in the page 6 summary. We apply the existing EntryPoint v0.8 repository scope rule and compare the initial review. The later follow-up describes fixes. Simple7702Account and BaseAccount differ from the initial revision.
- [OpenZeppelin Contracts 5.0](https://github.com/OpenZeppelin/openzeppelin-contracts/blob/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits/2023-10-v5.0.pdf) covers ERC20 and ERC1155Holder in phase 1, UUPSUpgradeable in phase 2 and ERC721Holder in phase 3. Only the defining file receives credit. Later diff reviews do not establish whole-file equivalence.

## Checks

Release 46743cfd passed npm run manifest, npm run check and npm run verify with 89 builds and 99,450 callable entries. All 86 prior index records and 4,998 existing data files outside the two shared catalog files retain their hashes or original values.

Use the [website check procedure](../81-85/CHECKS.md) with a fresh veersec checkout at cda502e4, this directory's checker-registration.patch and commit-roles.json, and a Part 2 export limited to sablierbob,sablierairdrops,simpleaccount-v08. Include the hash-matched report PDFs, OpenZeppelin library archive and role fixtures. All four checks passed with zero failures, zero unavailable rows and zero unchecked. All 29 positive contract/file comparisons passed tp_gate. All 34 historical commit-role fixtures passed.

Independent review, the full website export comparison and the historical all-protocol recheck remain pending. This draft does not resolve the historical report availability issue tracked on #48.
