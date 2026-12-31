# Alchemix V3 on Ethereum

The [registry references](registry-references.json) pin the official Ethereum deployment page and DefiLlama adapter. The [deployment discovery](deployment-discovery.json) confirms two factory creation logs on both providers. The [mainnet deployment broadcasts](broadcast-receipts.json) add first-party strategy and core-contract references. The [combined inventory](inventory-addresses.json) contains 40 addresses. At block 26,392,435, the [runtime screen](runtime-screen.json) confirms deployed code at 37 and no code at three.

The [verified ABIs](callables.json) contain **530 direct address–callable entries** across 16 runtime-matched addresses. The [targeted route receipts](proxy-routes.json) separately record 31 delegated selectors through the source-backed DAO Safe, plus 162 implementation ABI candidates reached through the two Alchemist storage-slot routes. The two Alchemist proxy shells required separate reconstruction. Additional deployment source checks follow below.

The [report comparisons](report-source-comparisons.json) record the original Nethermind and yAudit reports and their revision roles. The two deployed router primary files differ from the public yAudit reviewed strategy revision. Public repository head comparisons and report-specific dependencies still require callable-level audit binding.

The [source rebuilds](source-rebuilds.json) reproduced pinned runtime at 10 additional addresses and recovered 296 direct ABI entries for **826 direct entries**. Another 3 addresses have matching executable bytes with differing metadata and 70 separate candidates. 8 remain without a matched executable source. These rebuilds do not bind the deployed functions to a reviewed revision.

The [compiler declaration receipt](representative-declarations.json) maps 194 entries from the existing callable inventory to their defining Solidity declarations. A full runtime rebuild supports 194 of these entries. Configuration and reviewed dependency scope still require separate evidence.

The [Alchemist proxy rebuilds](alchemist-proxy-rebuilds.json) use the OpenZeppelin submodule pinned by the first-party deployment source. The executable bytes match both pinned proxy runtimes after binding their administrators, and both rebuilds differ in compiler metadata. This strengthens the evidence for the two routes and their 162 delegated ABI candidates. Full build identity and report coverage remain open.

The [proxy administrator runtime checks](admin-runtime.json) record two additional deployed admin contracts identified from the paired admin slots. Both are pinned on two providers and their source ABI checks remain open.

The [source-registry recheck](remaining-source-checks.json) found no Sourcify entries for the ten remaining source gaps, including both proxy administrators. The Blockscout Ethereum endpoint denied those lookups. The existing proxy and dependency receipts remain separate from audit scope.
