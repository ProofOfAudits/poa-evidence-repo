# Set Protocol on Ethereum

The [expanded audit review](expanded-audit-review.json) is the current status record. The earlier OpenZeppelin-only assignments are preserved below as historical receipts and have been reopened for reconciliation against additional applicable reports. Five PriceOracle storage reads currently have [same-code evidence](price-oracle-same-code.json).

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

The [third SetToken compiler receipt](third-settoken-declarations.json) verifies the defining declarations for all 50 ABI entries and reproduces the pinned executable with a metadata difference. This covers 177 additional SetToken deployments. Across the three families and six separately checked contracts named by the audit, the scoped checks passed **185 not-confirmed representatives** and **33 no-report representatives**. All **773 SetTokens** now have status evidence for their complete direct ABI inventory. The updated [four-check receipt](draft-status-checks.json) reconciles **38,718 assigned** and **355 unassigned** pairs across the full 39,073-entry direct inventory. Same-code and code-changed had zero assigned pairs. The remaining modules, historical boundaries, independent release review and website export still require work.

The expanded check recovered a public Sherlock contest scope revision. One SetToken runtime family has a matching normalized defining body at that revision, and the other two differ. Those comparisons remain open for per-callable scope, code dependencies and chronology. The 0x52 final report explicitly names PriceOracle.sol at the public reviewed GitHub revision. Five local storage reads passed the true-positive and same-code checkers. The remaining 39,068 direct pairs have no current accepted status in this draft while the expanded report corpus is reconciled.

The expanded receipt also records a source snapshot from the ABDK August 2020 report’s SetToken PDF annotation. The original linked source differs from all three deployed SetToken bodies. This proves a difference from that review snapshot. Other applicable review revisions and the direction of the version comparison still require resolution before assigning the changed-code status.

The ABDK Index Coop Aave V3 report provides a separate control on scope: its reviewed repository contains SetToken, but the original report lists three Aave V3 files. That report supplies no SetToken credit.

Independent review reproduced the final 0x52 report and scope, the reviewed GitHub source, the deployed defining body comparison, and the storage-only behavior. It approved the five PriceOracle draft grades. Release review remains open.
