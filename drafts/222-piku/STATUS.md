# Piku Finance on Ethereum

The [first-party workflow registry](registry-references.json) and DefiLlama adapter identify 29 observed Ethereum references in the [inventory](inventory-addresses.json). At block 26,392,435, the [two-provider runtime screen](runtime-screen.json) records code at 23 addresses and no code at six. Seventeen source-bundle runtimes match and their [ABIs](callables.json) contain 207 direct address–callable pairs.

The [standard proxy receipt](standard-proxy-routes.json) binds ten EIP-1967 routes to 545 delegated selectors. The [custom Inverter beacon receipt](custom-beacon-routes.json) binds three more routes using verified constructor events and current beacon implementation reads confirmed by both providers, accounting for another 112 selectors. This documents **864 direct and delegated callable pairs**. Six deployed addresses still lack source confirmation in the current screen.

The [audit and source comparisons](report-source-comparisons.json) record the upstream Macro and Team Omega reports and distinguish reviewed commits from fixes. The deployed permissioned oracle, manual queue payment processor and redeeming funding manager differ from the source files at Omega's explicitly reviewed commit. Source, dependency and callable classification gates remain open.

The [runtime family check](unmatched-runtime-families.json) found identical 87-byte proxy shells at both stock-market tranche addresses. Two providers confirmed the [implementation slots and implementation ABIs](tranche-storage-routes.json), revealing 84 additional candidate selectors. The proxy shells still lack source verification, so these selectors are outside the 864 source-backed callable pairs.

The [callable source map](callable-provenance.json) resolves all 864 source-backed entries to the defining Solidity declarations. The [scoped source receipts](scoped-source-comparisons.json) connect 93 entries to Macro or Omega reviewed files. Those file comparisons leave unresolved dependencies and whole-call audit coverage. The [six-address source retry](source-registry-recheck.json) returned no Sourcify records, and Blockscout denied the endpoint requests.

Both stock-market tranche implementation bundles also compile and map all 84 candidate selectors to their source declarations. These appear separately in the callable source map because the deployed proxy shells still lack source verification.

The [additional report search](additional-report-search.json) checked 58 address and source-unit combinations against the public Hats competition repository snapshot and found no byte-for-byte matches. The report gives the competition scope without identifying the reviewed commit. The linked 33Audits attachment returned a missing-page document, leaving its primary source and reviewed version unconfirmed.
