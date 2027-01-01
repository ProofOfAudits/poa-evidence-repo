# Aera V2 Ethereum vault factories

The [pinned DefiLlama adapter](registry-references.json) identifies five Ethereum V2 factory addresses. The [creation-event receipt](deployment-discovery.json) records 84 indexed vault creations through block 26,392,435, with each returned log checked against receipts from two providers. The [inventory](inventory-addresses.json) includes all five factories and the vaults, registries and hooks named in those events. An independent full log-range reconciliation and downstream protocol dependency inventory remain open.

The [runtime screen](runtime-screen.json) found code at all 257 addresses. [Verified source-bundle ABIs](callables.json) provide 2,466 direct callable entries at 101 addresses. The [identical-runtime family review](runtime-families.json) supports another 1,058 direct entries at 46 addresses, for **3,524 total**. The initial source screen left 110 deployments for reconstruction.

The [Spearbit and OpenZeppelin receipts](report-source-comparisons.json) preserve the original PDF checksums, scope and cited revisions. The named reviewed trees could not be retrieved. The public source snapshot comparisons are separate from the audit revision evidence. Callable-level audit binding and release checks remain open.

The [compiler declaration receipt](representative-declarations.json) maps 1,771 entries from the existing callable inventory to their defining Solidity declarations. A full runtime rebuild supports 1,771 of these entries. Configuration and reviewed dependency scope still require separate evidence.

The [immutable rebuilds](immutable-rebuilds.json) reproduced 94 additional pinned runtimes using their compiler-declared immutable slots. They add 2,418 direct entries, for **5,942 source-backed direct entries**. One more hook contract yielded 23 executable-matched entries with metadata differences. The remaining 15 deployments required a separate source search.

The [additional source search](additional-source-rebuilds.json) checked the remaining 15 deployments. Exact rebuilds at 3 more addresses add 57 entries, bringing the direct callable evidence to **5,999**. Another 4 runtimes match the executable bytes with metadata differences. 8 still lack matched executable source. The two reviewed GitHub revisions remain unavailable.

The [source-registry recheck](source-registry-recheck.json) matched the pinned runtime at 3 more addresses and added 104 direct ABI entries, bringing the total to **6,103**. 5 addresses retain executable-only rebuild evidence. 5 still lack matched executable source.

The [draft status bindings](draft-status-bindings.json) assign **Audit found, code not confirmed** to **1,386 address–selector pairs** whose defining contract is explicitly named in the report. The reviewed GitHub tree remains unavailable. Other defining files and the formal status and release checks remain open.

The four scoped checks reproduced all 34 baseline report–revision roles. The not-confirmed check passed each of the 1,386 assigned address–callable pairs. The other three categories had zero assigned entries. Other deployment and callable evidence remains open. See the [four-check receipt](draft-status-checks.json).
