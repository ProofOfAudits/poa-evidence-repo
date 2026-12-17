# ERC-4337 EntryPoint v0.6 core

Draft #49 builds on #48 at f97f7f6. The [inventory](functions.csv) lists all 22 callable entries and their defining lines.

## Mainnet deployment

The [official v0.6.0 mainnet directory](https://github.com/eth-infinitism/account-abstraction/tree/abff2aca61a8f0934e533d0d352978055fddbd96/deployments/mainnet) lists two deployments. The product boundary is the shared EntryPoint core.

| Contract | Ethereum address | Decision |
|---|---|---|
| EntryPoint | 0x5FF137D4b0FDCD49DcA30c7CF57E578a026d2789 | Included, 21 entries |
| SenderCreator | 0x7fc98430eAEdbb6070B35B39D798725049088348 | Included, one entry. Created by EntryPoint at nonce 1 and referenced by its immutable field. |
| SimpleAccountFactory | 0x9406Cc6185a346906296840746125a0E44976454 | Excluded. This sample wallet factory is optional and supplied by a user operation. |

At block 26,392,435, eth.drpc.org and rpc.mevblocker.io agreed on chain ID, block hash, both runtimes and four empty proxy slots. Both contracts have exact Sourcify runtime matches. The checksum-verified Solidity 0.8.17 compiler produced the ABI and AST. The source bundles preserve compiler inputs and runtime hashes.

## Audit scope

OpenZeppelin's [February 23, 2023 incremental audit](https://raw.githubusercontent.com/eth-infinitism/account-abstraction/1c6b669d0eea734e09a87e095ba15e076151718a/audits/EIP_4337_%E2%80%93_Ethereum_Account_Abstraction_Incremental_Audit_Feb_2023.pdf) has SHA-256 `78c717f97e9a129c836d17992117a02eecd5b3b4a46010cd4234ceadf6f7f379`. Page 5 names the files at 6dea6d8. Page 6 confirms review of changes to in-scope contracts through f3b5f79.

| Site status | Count | Basis |
|---|---:|---|
| Same code | 10 | StakeManager.sol and SenderCreator.sol match the fix review revision byte for byte. |
| Earlier version | 9 | EntryPoint.sol changed after the review, including nonce handling and reentrancy protection. The reviewed commit is an ancestor of the deployment tag. |
| No report found yet | 3 | NonceManager.sol entered at 19918cd after the review. The 2024 v0.7 review names a later, abstract contract at 9879c93. No v0.6 scope reference was found for this file. |

## Checks and handoff

Release `ff5187a5` passed npm run manifest, npm run check and npm run verify with 86 builds and 99,190 entries. All prior 85 index records and 4,988 prior data files outside the shared catalog index and manifest match #48. The new supplement is scoped to entrypoint-v06.

For the scoped website checks use [veersec cda502e4](https://github.com/ProofOfAudits/veersec/tree/cda502e49a1b2e970a2a850e88434ee5dc8b2adf) and the [Part 2 procedure](../81-85/CHECKS.md) with this directory's patch and commit roles on a fresh checkout. Restrict the export and checker IDs to entrypoint-v06. Both positive file checks passed. All four status checks passed with zero failed or unavailable rows, zero unchecked and 34 of 34 historical role fixtures passing.

Independent review, the full website export comparison and the historical all-protocol audit recheck remain open. This draft does not resolve the historical report availability issue tracked in #48.
