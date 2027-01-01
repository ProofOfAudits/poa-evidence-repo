# Ring Few wrapped-token registry on Ethereum

The [DefiLlama adapter and primary references](registry-references.json) identify the Few Ethereum wrapper factory. The [pinned factory reads](deployment-discovery.json) returned its 84 indexed wrapper addresses on both providers at Ethereum block 26,392,435. The [inventory](inventory-addresses.json) contains those wrappers and their factory. The underlying assets and other Ring products have separate scopes.

The [two-provider runtime screen](runtime-screen.json) confirms deployed code at all 85 addresses. The [verified ABIs](callables.json) contain 1,396 direct callable entries across 64 addresses. The other 21 wrappers have the identical full pinned runtime hash as a source-backed wrapper. The [runtime family evidence](runtime-families.json) adds 462 direct address–callable entries for **1,858 total**.

The [original SlowMist report and revision receipts](report-source-comparisons.json) identify the Few core review commit and a separate fixed commit. The audited GitHub revision could not be inspected publicly. The bindings and checker results are recorded below.

The [compiler declaration receipt](representative-declarations.json) maps 1,848 entries from the existing callable inventory to their defining Solidity declarations. A full runtime rebuild supports 1,848 of these entries. Configuration and reviewed dependency scope still require separate evidence.

The [factory core getter](core-read.json) also identifies a deployed Core dependency. Its [pinned runtime](core-runtime.json) matches a verified bundle containing [31 direct callable entries](core-callables.json). This brings the factory, wrappers and discovered Core dependency to **86 deployed addresses and 1,889 direct entries**. The [review revision recheck](review-revision-recheck.json) records the unavailable original revision and publisher-mirror probe.

The [factory compiler receipt](factory-declarations.json) reproduces its pinned runtime and identifies the declarations for all 10 factory ABI entries. The direct compiler mapping now covers the factory and its 84 wrappers.

The [draft status bindings](draft-status-bindings.json) classify 1,858 wrapper and factory address–selector pairs as **Audit found, code not confirmed**. SlowMist names the defining contracts on physical page 7 and identifies the audit-version commit on page 6. The original repository and publisher-mirror checks did not recover that commit. The [Core compiler receipt](core-declarations.json) maps all 31 remaining entries to defining source. The SlowMist tables name CoreRef and the wrapper and factory contracts. The follow-up below covers the separate Core deployment.

A second retained SlowMist report names the deployed Core and Permissions defining paths in its finding locations. Its audit-version revision is the same unavailable repository commit. The draft status bindings now record **1,881 address–selector pairs** as **Audit found, code not confirmed**, including 23 Core and Permissions entries. The [OpenZeppelin source comparison](core-github-comparisons.json) matches the last eight entries' defining AccessControl source byte-for-byte to v3.4.0 through v3.4.2. The [library report search](access-control-report-search.json) records their **No report found yet** classifications. It checks Ring’s published archive and the OpenZeppelin release records against the matching deployed source.

The [four-check receipt](draft-status-checks.json) records 1,881 passing not-confirmed checks and eight passing no-report checks. All 34 baseline report–revision roles reproduced. The same-code and changed-code categories had zero assigned entries. All **1,889** inventoried direct entries now have a draft status. The generated catalog, full release validation and independent review are still open.

The [website Core preview](core-website-status-preview.json) exported all 31 Ethereum Core callables. All four checker commands completed with zero failures and zero unavailable rows. The code-unconfirmed checker passed the 23 Core and Permissions entries. Their citations are finding locations in the expanded SlowMist report, which lists a Blast deployment. The referenced GitHub review source remains unavailable. The no-report checker passed the eight AccessControl entries after reading all 22 report records listed for this search and checking the library release line. The deployed file matches OpenZeppelin v3.4.0–v3.4.2 byte for byte. Certora's v4.4 reviewed source differs. Same-code and earlier-version had zero preview rows.

Independent review reproduced the report digests, scope quotes, GitHub availability, library version evidence and every address–selector binding in this draft. The expanded report identifies a Blast deployment. The 23 Ethereum Core and Permissions assignments use its named source locations and shared reviewed repository revision, whose code remains unavailable. The full website export and release approval remain open.

## Full website catalog

The [full catalog status check](registry-website-status-checks.json) exports 63 callable definitions. The complete on-chain deployment list contains 86 addresses and 1,889 address–selector pairs. The wrapper family shares one callable definition set across 84 addresses whose full pinned runtime bytes match.

All four checkers passed for the Ring Few catalog with zero unchecked definitions. The address-level results are 1,881 **Audit found, code not confirmed** and eight **No report found yet**. The two other statuses have zero applicable definitions. The Core and Permissions bindings now cite the formal SlowMist visibility tables on physical page 10. Independent review approved the semantic evidence after verifying those citations and the address-by-address reconciliation.

The full before and after website exports of all 183 existing catalog entries, covering 145,690 callable definitions, are byte-identical.
