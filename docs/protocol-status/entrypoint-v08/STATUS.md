# ERC-4337 EntryPoint v0.8

Slot #77. Ethereum mainnet only. Verification block 26,392,435.

- Official starting registry: https://github.com/eth-infinitism/account-abstraction/releases/tag/v0.8.0
- Review in progress. Catalog publication requires a complete address and function inventory, pinned source, audit evidence, all four gates, and zero unchecked rows.

## Pinned deployment inventory

Official registry: https://github.com/eth-infinitism/account-abstraction/tree/4cbc06072cdc19fd60f285c5997f4f7f57a588de/deployments/ethereum

- The tagged registry lists EntryPoint and two sample account deployments. All three were read. The EntryPoint-created SenderCreator also has a pinned address and runtime. The sample account addresses remain in the inventory for disposition.
- Checksum-verified solc 0.8.28 rebuilt EntryPoint and SenderCreator from the official deployment input. Executable bytes match after masking compiler-reported immutable spans and stripping recognized compiler metadata. The accompanying source map covers all 24 compiler method identifiers across these two contracts. The Simple7702Account official artifact matched the raw runtime. A separate verified-source rebuild matched the SimpleAccountFactory executable and its on-chain accountImplementation address is recorded. The resulting SimpleAccount still needs full verification and inventory disposition.
- The March 2025 Spearbit report identifies the original account-abstraction review commit `ed8a5c79b50361b2f1742ee9efecd45f494df597` on PDF page 6. PDF file-level references include page 7, “Context: EntryPoint.sol#L258-L263, EntryPoint.sol#L602-L629”, page 10, “Context: StakeManager.sol#L42-L44”, and page 22, “Context: SenderCreator.sol#L33”.
- The same report identifies `57f9a8d7b352d9e18d217513ad4592d36ee9ce11` in its follow-up review statement. The tag is one commit ahead of that follow-up; the comparison lists zero changed paths under contracts/. Commit roles, the qualifying review scope and status decisions still require review.
- Report SHA-256: `47e6cf7c536320575b97d51064305a40004f5824740a96e2b117b12f8cdbf558`.
- Report: https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf

The two RPC providers returned identical runtime for every address in this table. [The receipt](./pinned-deployments.json) records SHA-256 of the decoded runtime, route reads, and signatures obtained where the explorer provided an ABI. ABI counts are for each listed address and can include overlapping or delegated surfaces. They are not catalog totals.

| Contract or observed route | Address | Runtime bytes | Explorer ABI functions |
| --- | --- | ---: | ---: |
| Simple7702Account | `0x4Cd241E8d1510e30b2076397afc7508Ae59C66c9` | 3639 | 10 |
| SimpleAccountFactory | `0x13E9ed32155810FDbd067D4522C492D6f68E5944` | 2173 | 4 |
| EntryPoint | `0x4337084D9E255Ff0702461CF8895CE9E3b5Ff108` | 21738 | 21 |
| EntryPoint senderCreator | `0x449ed7c3e6fee6a97311d4b55475df59c44add33` | 1217 | 3 |

The function catalog and active release are unchanged. No four-status classification or independent sign-off is claimed for this draft.

The four protocol-owned defining files for EntryPoint and SenderCreator are byte-identical to the report’s follow-up commit and differ in raw content from the initial review commit. The inherited OpenZeppelin EIP712 file needs a separate audit comparison. The file-level evidence and special ABI entries live alongside the deployment receipt.

## Audit scope for publication

The [audit scope map](./audit-scope.json) covers EntryPoint and its SenderCreator. It maps 25 callable entries, including receive. The four protocol files account for 24 entries and match the March 2025 report’s follow-up commit. The OpenZeppelin EIP712 entry is cited by the separate v5.0 report on PDF page 7. Its deployed file matches the v5.1.0 and v5.2.0 release files, and differs after normalization from the v5.0 reviewed commit.

The sample account deployments do not carry over into this EntryPoint audit scope without independent scope evidence. Their addresses remain documented in the deployment inventory. The scope map is pre-classification evidence and still requires gate results and approval.

[Callable audit scope by contract, signature and selector](./CALLABLE-AUDIT-SCOPE.md).

## Generated catalog checkpoint

The isolated catalog build contains two core contracts, 25 callable entries, 86 source nodes and 49 Spearbit file-scope references. Nine read-only calls agreed on two providers at block 26,392,435. The release checks for the new rows, including the independent review, are pending. Keep this change in draft until the status gates and unchanged-baseline comparison pass.

## Defining-file classifications

The scope supplement links all 25 core callable entries to five defining files. The four account-abstraction files match the follow-up review commit. The inherited EIP712 source differs from the earlier OpenZeppelin reviewed commit. The preliminary source comparisons are complete. The production status export and four independent checkers still need to run on these files.

## Independent review

The reviewer approved the 25 core rows and independently checked both runtimes, the SenderCreator getter, the report hashes and cited pages, and the source comparisons. The [exact quote for the commit-role override](./commit-role-override.json) records how the report assigns 57f9a8d7 to account-abstraction. The report also names BaseAccount.sol, an inherited source for the separate sample-account deployment.

The OpenZeppelin v5.4 audit at e4f70216d759d8e6a64144a9e1f7bbeed78e7079...f6fea85717b1a09300c7a783554696a0d6f3df12 limits its review of existing files to changes. In EIP712.sol that range changes an inherited documentation comment only. See PDF pages 5–6, SHA-256 7bd915d77258f17a3d098eadf703294c8ee49955bc4f27d6cc3d1da5389c6289. [OpenZeppelin v5.4 report](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/efaa6f78ab1dde05416246e801c0baaf4f900d49/audits/2025-07-v5.4.pdf)

The OpenZeppelin v5.6 audit covers changes in c64a1edb67b6e3f4a15cca8909c9482ad33a02b0...68e4095c1de9853ae264852178c4466a3046323e. Its EIP712.sol changes affect the version header and compiler pragma. See PDF pages 5 and 7, SHA-256 15249a5439c42a2e4805d742bbc462a61ddfe579c6dbf18abb4f543505f8e80b. [OpenZeppelin v5.6 report](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/efaa6f78ab1dde05416246e801c0baaf4f900d49/audits/2026-02-v5.6.pdf)

## Release verification

The production status exporter returned 24 same-code and one earlier-version callable, with zero unchecked. The full export preserved all 50,631 earlier entries exactly. All four checkers passed for the new protocol. The [release-check receipt](./release-checks.json) records the gate counts and export hashes.
