# 71 LayerZero V2

Snapshot: Ethereum mainnet block 26,392,435.

The inventory records 202 callable definitions across 14 code addresses. The report receipts cover 88 definitions whose deployed defining file or flattened contract body matches a reviewed revision.

The executor implementation at the snapshot has no published matching Ethereum source. Verified executors on five other chains differ from this runtime. Audit scope and release validation remain open.

The official April 2026 Executor package was recompiled with Solidity 0.8.22. The pinned Ethereum runtime differed in every tested configuration. A Zellic report names the defining files for 23 lzRead entries, with the stated reviewed revision unavailable in the public repositories checked.

Two proxy admins and the treasury were verified and added. All four libraries returned by the endpoint registry were already present. The Executor still needs matching source.

Release requirements pending: full audit-status coverage, zero unchecked, all four status checks, and second review.
