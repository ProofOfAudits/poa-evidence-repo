# ZEROBASE vaults on Ethereum

The [public deployment references](registry-references.json) record the V1 vault listed in the official repository and the different Ethereum vault used by the DefiLlama adapter. Pinned reads of the active vault identify its two related token contracts. The [withdrawal vault record](withdrawal-vault-receipt.json) binds the private withdrawal vault link to the source-verified constructor and the creation transaction input on both providers.

At Ethereum block 26,392,435, [all five inventoried contracts](runtime-screen.json) match verified source-bundle runtimes. Their [ABIs](callables.json) enumerate **153 direct address–callable pairs**. The two vaults and related token contracts are recorded separately rather than pooling their audit coverage.

The [report and source receipts](report-source-comparisons.json) confirm public reviewed commits for the V1 and V2 scopes. The defining V2 withdrawal vault source file matches the reviewed V2 GitHub file byte for byte. The adapter vault and both related tokens differ from the reviewed V2 snapshots, and the deployed V1 vault differs from its reviewed source. Full callable-level classification and release checks remain open.

The [callable source map](callable-provenance.json) resolves all 153 ABI entries to the defining Solidity declaration, including inherited methods and public variable getters. For 117 entries the defining file has a report-revision comparison. The other 36 entries and transitive dependency scope still need coverage evidence.

The [draft status bindings](draft-status-bindings.json) record six WithdrawalVault entries as **Audited, same code**, including its native-currency receive handler. PeckShield explicitly limits the reviewed commit to the V2/src folder. The receipt records the page-backed role override used in the scoped checker run. All six entries passed the true-positive and same-code checks. The remaining 147 entries still need status evidence and the release gates remain open.
