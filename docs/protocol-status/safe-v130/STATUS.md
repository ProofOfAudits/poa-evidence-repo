# Safe 1.3.0 on Ethereum

The [pinned deployment registry](https://github.com/safe-global/safe-deployments/tree/2ff2d1614ceae62cd443ac507d522308cf9a68d3/src/assets/v1.3.0) lists 18 Ethereum addresses across nine contract families. The catalog covers all 18 addresses and two factory-created proxy examples at Ethereum block 26,392,435. Two independent providers agreed on 66 reads, including the samples' runtime, slot zero and explicit `masterCopy()` behavior.

The 14 catalog entries include 12 official deployment records and two proxy examples plus six official byte-identical aliases. The canonical GnosisSafe singleton already appears as an EigenLayer governance dependency. Its runtime and all 33 callable statuses agree across the two catalog views. The factory samples describe the release's verified shell and singleton routes. Individual Safe accounts have their own live configuration.

The [G0 audit index](https://github.com/safe-global/safe-smart-account/blob/186a21a74b327f17fc41217a927dea7064f74604/docs/audit_1_3_0.md) names initial reviewed revision `4bfc0c8519f1893015d7edfd2c2780fca163c364` and final reviewed revision `ad6c7355d5bdf4f7fa348fbfcb9f07431769a3c9`. The final report hashes to `743c4cb5d76d8eccc68c82d2596cd4d2ad6b5e7bd0c7074535a45a63fda6c899`. The defining source of the relocated SignMessageLib matches after normalizing its import path. The storage dependency has a changed nonce type and a renamed slot at the same positions; the signedMessages declaration matches the reviewed tree. Scope is assigned to each callable's defining code.

| Status | Callable entries |
| --- | ---: |
| Audited, same code | 131 |
| Audited earlier version, code changed | 0 |
| Audit found, code not confirmed | 0 |
| No report found yet | 0 |
