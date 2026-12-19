# ERC-4337 EntryPoint v0.6 core and SimpleAccount

Draft #49 builds on #48 at f97f7f6. The [inventory](functions.csv) lists all 44 callable entries and their defining lines.

## Mainnet deployment

The [official v0.6.0 mainnet directory](https://github.com/eth-infinitism/account-abstraction/tree/abff2aca61a8f0934e533d0d352978055fddbd96/deployments/mainnet) lists two deployments. Their constructors create two additional contracts. The inventory covers those four addresses.

| Contract | Ethereum address | Decision |
|---|---|---|
| EntryPoint | 0x5FF137D4b0FDCD49DcA30c7CF57E578a026d2789 | Included, 21 entries |
| SenderCreator | 0x7fc98430eAEdbb6070B35B39D798725049088348 | Included, one entry. Created by EntryPoint at nonce 1 and referenced by its immutable field. |
| SimpleAccountFactory | 0x9406Cc6185a346906296840746125a0E44976454 | Included, three entries. Its accountImplementation() getter identifies the initial implementation. |
| SimpleAccount | 0x8ABB13360b87Be5EEb1B98647A016adD927a136c | Included, 19 entries. Its entryPoint() getter returns the v0.6 address above. |

At block 26,392,435, eth.drpc.org and rpc.mevblocker.io agreed on all 16 reads, including four runtime hashes, eight empty proxy slots and both getters. The [second check at block 26,648,919](live-check.json) returned identical runtimes and address relationships. All four runtime bytecodes match Sourcify exactly. Checksum-verified Solidity compilers 0.8.17 (core) and 0.8.15 (wallet contracts) generated the ABI and AST.

[SimpleAccountFactory.sol](https://github.com/eth-infinitism/account-abstraction/blob/abff2aca61a8f0934e533d0d352978055fddbd96/contracts/samples/SimpleAccountFactory.sol) creates ERC1967 proxies on demand. The implementation row describes code at its own address. Individual wallets can upgrade independently. This inventory excludes those instances, third-party factories and paymasters.

## Audit scope

OpenZeppelin's [February 23, 2023 incremental audit](https://raw.githubusercontent.com/eth-infinitism/account-abstraction/1c6b669d0eea734e09a87e095ba15e076151718a/audits/EIP_4337_%E2%80%93_Ethereum_Account_Abstraction_Incremental_Audit_Feb_2023.pdf) has SHA-256 `78c717f97e9a129c836d17992117a02eecd5b3b4a46010cd4234ceadf6f7f379`. Page 5 names the files at 6dea6d8. Page 6 confirms review of changes to in-scope contracts through f3b5f79.

| Site status | Count | Basis |
|---|---:|---|
| Same code | 13 | StakeManager.sol (9), SenderCreator.sol (1) and SimpleAccountFactory.sol (3) match the fix review revision byte for byte. |
| Earlier version | 20 | EntryPoint.sol (9), SimpleAccount.sol (9) and BaseAccount.sol (2) changed after review. The deployment moves nonce handling to EntryPoint. The reviewed commit is an ancestor of v0.6.0. |
| Code unconfirmed | 0 | No unresolved file comparisons among the files in scope. |
| No report found yet | 11 | NonceManager.sol (3), TokenCallbackHandler.sol (5) and UUPSUpgradeable.sol (3) lack applicable scope evidence for this deployment. |

NonceManager and TokenCallbackHandler were added after the reviewed revision in 19918cd and cc14e69. The 2024 v0.7 review concerns a later NonceManager. The [v0.6.0 dependency lock](https://github.com/eth-infinitism/account-abstraction/blob/abff2aca61a8f0934e533d0d352978055fddbd96/yarn.lock) pins OpenZeppelin Contracts 4.8.0. The deployed UUPSUpgradeable source matches that tag. The [OpenZeppelin audit archive](https://github.com/OpenZeppelin/openzeppelin-contracts/tree/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits) names UUPSUpgradeable.sol in the 5.0 and 5.6 reports, which cover a different major version. No-report status describes the evidence search and makes no claim that a file was never reviewed.

## Checks and handoff

Release `d3710541` passed npm run manifest, npm run check and npm run verify with 86 builds and 99,212 entries. All prior 85 index records and 4,988 prior data files outside the shared catalog index and manifest match #48. The new supplement is scoped to entrypoint-v06.

For the scoped website checks use [veersec cda502e4](https://github.com/ProofOfAudits/veersec/tree/cda502e49a1b2e970a2a850e88434ee5dc8b2adf) and the [Part 2 procedure](../81-85/CHECKS.md) with this directory's patch and commit roles on a fresh checkout. Restrict the export and checker IDs to entrypoint-v06. The 22 original v0.6 records matched the earlier scoped export exactly. All three positive file checks passed. All four status checks passed with zero failed or unavailable rows, zero unchecked and 34 of 34 historical role fixtures passing.

Independent review, the full website export comparison and the historical all-protocol audit recheck remain open. This draft does not resolve the historical report availability issue tracked in #48.
