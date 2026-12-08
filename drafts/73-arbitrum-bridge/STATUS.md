# 73 Arbitrum Bridge

Snapshot: Ethereum mainnet block 26,392,435.

The inventory records 513 callable definitions across 31 code addresses. The report receipts cover 15 definitions whose deployed defining file or flattened contract body matches a reviewed revision.

Complete the audit scope bindings for the Ethereum gateway, Nitro bridge, dual-route rollup, and L1 Teleporter.

All 16 reviewed gateway file comparisons were checked against the source hashes in the ConsenSys scope appendix.

The reconciliation adds the bridge and rollup administration routes, the active challenge manager, rollup event inbox, validator wallet creator, and stake escrow. UpgradeExecutor recompiled to exactly the pinned runtime. Factory-created instances and further dependency routes still need reconciliation.

Release requirements pending: full audit-status coverage, zero unchecked, all four status checks, and second review.
