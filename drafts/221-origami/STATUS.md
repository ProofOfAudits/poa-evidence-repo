# Origami Finance on Ethereum

The [official Ethereum contract registry, vault API and DefiLlama adapter](registry.json) identify 75 observed addresses in the [combined inventory](inventory-addresses.json). At block 26,392,435, the [two-provider runtime check](runtime-screen.json) found code at 61 addresses and no code at 14. Verified source bundles matched 50 deployed addresses.

The [ABI receipt](callables.json) records 2,267 direct callable pairs. One [confirmed proxy route](proxy-routes.json) adds 31 delegated selectors, for **2,298 callable pairs**. The 11 remaining deployed addresses need source confirmation, and leveraged-vault manager and market dependencies need complete discovery and scope binding.

The [source and report receipt](report-source-comparisons.json) records four applicable audit originals covering hOHM, SKY+ and Opal. Their stated review revisions did not resolve in the public GitHub repository screened. Published GitHub source comparisons are recorded separately from the audit-revision evidence. Full callable-level classification and release checks remain open.

A [source recheck](source-lookup-recheck.json) recovered exact pinned-runtime matches for ten more deployed addresses and [365 direct callable pairs](recovered-callables.json). This brings the observed inventory to **2,663 callable pairs across 60 source-backed addresses**. One reported API vault still lacks source confirmation. Sourcify returned HTTP 404 and Blockscout returned HTTP 403 for that address.
