# Set Protocol on Ethereum

The [DefiLlama and GitHub references](registry-references.json) identify the Set V1 custody anchor and Set V2 Controller. At block 26,392,435, the [two-provider registry reads](deployment-discovery.json) enumerate 773 Set V2 tokens, 18 enabled modules, one factory and four resources. The reads also inspect each returned SetToken's enabled modules. The [deduplicated inventory](inventory-addresses.json) contains 799 addresses. Full V1, historical controller-registration and dependency coverage remain open.

The [runtime screen](runtime-screen.json) confirms deployed code at all 799 addresses. [Verified source-bundle ABIs](callables.json) supply 23,376 callable entries across 475 deployments. The [identical-runtime family receipts](runtime-families.json) support 15,500 additional direct entries at 310 addresses, for **38,876 total**. The other 14 addresses required separate source recovery.

The [OpenZeppelin audit receipt](report-source-comparisons.json) records the auditor's stated scope and its replacement reviewed commit. The report warns that its cited GitHub repository was private at the time, and the reviewed tree could not be retrieved. Comparisons against the public repository snapshot are separate. Full audit classification and the release checks remain open.

The [source rebuilds](source-rebuilds.json) reproduced pinned runtime at 4 additional addresses and recovered 49 direct ABI entries for **38,925 direct entries**. Another 5 addresses have matching executable bytes with differing metadata and 65 separate candidates. 5 remain without a matched executable source. These rebuilds do not bind the deployed functions to a reviewed revision.

The [compiler declaration receipt](representative-declarations.json) maps 29,800 entries from the existing callable inventory to their defining Solidity declarations. For 29,800 entries, the rebuild matches the executable bytes with differing compiler metadata. Configuration and reviewed dependency scope still require separate evidence.

The [review revision recheck](review-revision-recheck.json) queried both OpenZeppelin-reviewed GitHub revisions and the public repository snapshot. Both reviewed revisions returned no matching public commit. The current repository snapshot resolved independently. Audit classification remains open.

The [source-registry recheck](source-registry-recheck.json) matched the pinned runtime at 10 more addresses and added 148 direct ABI entries, bringing the total to **39,073**. All 799 addresses in the current inventory now have a source-backed direct ABI. Historical V1 completeness and per-callable binding to the reviewed version remain open.

The [draft status bindings](draft-status-bindings.json) assign **Audit found, code not confirmed** to **23,244 address–selector pairs** whose defining contract is explicitly named in the report. The reviewed GitHub tree remains unavailable. Other defining files and the formal status and release checks remain open.

The four scoped checks reproduced all 34 baseline report–revision roles. The not-confirmed check passed 78 address–callable representatives, one for each of 39 entries in each of two runtime families. The bindings expand those representatives to 23,244 address–callable pairs. The other three categories had zero assigned entries. Historical deployments and inherited declarations keep the release gate open. See the [four-check receipt](draft-status-checks.json).

The [collector candidate](set-candidate.json) and its [validation](set-candidate-validation.json) confirm the publisher document hash and exact scope quotes. The stated reviewed revision remains unavailable. The original review, compilation, deployment linkage, complete scope and firm attestation gates stay open.

The [ERC-20 library receipt](erc20-status-bindings.json) identifies an OpenZeppelin Contracts v3.3.0 body match in both SetToken runtime families. The no-report checker read all ten applicable held documents for each of 22 family representatives and passed all 22. The assignments expand to **6,556 distinct ERC-20 address–selector pairs** as **No report found yet**. Together with the existing SetToken bindings, the draft has **29,800 assigned** and **9,273 unassigned** direct pairs. The full website export, remaining callable scope, and release checks remain open.
