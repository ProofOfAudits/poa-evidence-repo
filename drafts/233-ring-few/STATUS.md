# Ring Few wrapped-token registry on Ethereum

The [DefiLlama adapter and primary references](registry-references.json) identify the Few Ethereum wrapper factory. The [pinned factory reads](deployment-discovery.json) returned its 84 indexed wrapper addresses on both providers at Ethereum block 26,392,435. The [inventory](inventory-addresses.json) contains those wrappers and their factory. The underlying assets and other Ring products have separate scopes.

The [two-provider runtime screen](runtime-screen.json) confirms deployed code at all 85 addresses. The [verified ABIs](callables.json) contain 1,396 direct callable entries across 64 addresses. The other 21 wrappers have the identical full pinned runtime hash as a source-backed wrapper. The [runtime family evidence](runtime-families.json) adds 462 direct address–callable entries for **1,858 total**.

The [original SlowMist report and revision receipts](report-source-comparisons.json) identify the Few core review commit and a separate fixed commit. The audited GitHub revision could not be inspected publicly. File-level binding, inherited scope and the release checks remain open.

The [compiler declaration receipt](representative-declarations.json) maps 1,848 entries from the existing callable inventory to their defining Solidity declarations. A full runtime rebuild supports 1,848 of these entries. Configuration and reviewed dependency scope still require separate evidence.

The [factory core getter](core-read.json) also identifies a deployed Core dependency. Its [pinned runtime](core-runtime.json) matches a verified bundle containing [31 direct callable entries](core-callables.json). This brings the factory, wrappers and discovered Core dependency to **86 deployed addresses and 1,889 direct entries**. The [review revision recheck](review-revision-recheck.json) records the unavailable original revision and publisher-mirror probe. Core's own report scope remains open.

The [factory compiler receipt](factory-declarations.json) reproduces its pinned runtime and identifies the declarations for all 10 factory ABI entries. The direct compiler mapping now covers the factory and its 84 wrappers.

The [draft status bindings](draft-status-bindings.json) classify 1,858 wrapper and factory address–selector pairs as **Audit found, code not confirmed**. SlowMist names the defining contracts on physical page 7 and identifies the audit-version commit on page 6. The original repository and publisher-mirror checks did not recover that commit. The [Core compiler receipt](core-declarations.json) maps all 31 remaining entries to defining source. The SlowMist tables name CoreRef and the wrapper and factory contracts. The separate Core deployment's defining files still need report-scope proof. This receipt has not passed independent release review or the catalog status gates.

A second retained SlowMist report names the deployed Core and Permissions defining paths in its finding locations. Its audit-version revision is the same unavailable repository commit. The draft status bindings now record **1,881 address–selector pairs** as **Audit found, code not confirmed**, including 23 Core and Permissions entries. The [OpenZeppelin source comparison](core-github-comparisons.json) matches the last eight entries' defining AccessControl source byte-for-byte to v3.4.0 through v3.4.2. Their audit status remains open pending the library report search and formal checks.

The [four-check receipt](draft-status-checks.json) records 1,881 passing not-confirmed checks and eight unassigned address–selector pairs. The same-code checker exited with 34 missing baseline report–revision pairs in this scoped run. The changed-code and no-report checks had zero assigned entries. The catalog release remains blocked.
