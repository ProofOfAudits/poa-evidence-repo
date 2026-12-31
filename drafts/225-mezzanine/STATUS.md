# Mezzanine Finance on Ethereum

The [first-party GitHub mainnet registry and DefiLlama adapter](registry-references.json) provide 57 unique addresses in the [inventory](inventory-addresses.json), including historical mainnet registry entries and strategy wallets. Two providers agreed on Ethereum block 26,392,435 and its runtime bytecode. The [runtime receipt](runtime-screen.json) found deployed code at 52 addresses, of which 50 matched verified source-registry runtime. The [ABI inventory](callables.json) records 335 direct address–callable pairs.

The [proxy receipt](proxy-routes.json) records 32 pinned implementation paths and 23 distinct targets. Eighteen implementation targets match verified runtime, supporting 925 delegated selector pairs at their entry addresses. Five targets and two independently inventoried deployed addresses lack the required source match. Dependency discovery and other routing mechanisms still need review.

The [source comparisons](report-source-comparisons.json) record Sherlock's audited and final revisions and ChainSecurity's initial revision and two fixed revisions. Across the matched bundles, 177 address and source-file combinations are explicitly named in those scopes. The report treats primary files and dependencies individually. Callable-level audit coverage and release checks remain open.
