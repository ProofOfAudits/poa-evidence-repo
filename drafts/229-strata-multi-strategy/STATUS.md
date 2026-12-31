# Strata multi-strategy tranches on Ethereum

This draft extends the deployment investigation beyond the existing USDe catalog entry. The [DefiLlama adapter](registry-references.json) identifies 14 tranche vaults. [Pinned CDO and strategy getters](dependencies.json) expand the [Ethereum inventory](inventory-addresses.json) to 28 addresses across seven tranche pairs.

All 28 proxy shells have [runtime-matched source](runtime-screen.json) at Ethereum block 26,392,435. Their [shell ABI records](callables.json) include 28 direct fallback entries. The [implementation receipts](proxy-routes.json) record 28 pinned routes and verified source matches at 22 targets. They supply **1,289 delegated address–selector pairs**. Six implementation targets required separate rebuilds.

The [report and GitHub receipts](report-source-comparisons.json) record the original Cyfrin tranches scope. Its equivalence and callable scope must be established for each deployed revision. The official audit index also identifies distinct reviews of later accounting and strategy work. Release remains open.

The [rebuild receipts](recovered-implementations.json) investigated all six initially missing implementation sources. Four tranche implementations reproduce their pinned runtime, adding 271 delegated selectors for **1,560 runtime-matched delegated entries**. Two more rebuilds reproduce the executable bytes with differing compiler metadata, yielding 103 separate selector candidates. Audit scope remains open.
