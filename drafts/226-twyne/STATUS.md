# Twyne on Ethereum

The [deployment references](registry-references.json) identify 16 official Ethereum addresses and two DefiLlama factories. The [factory event receipt](indexed-factory-events.json) records 190 creation events indexed by Routescan through block 26,392,435. All 190 returned events match transaction receipts from two independent Ethereum RPC providers. The [combined inventory](inventory-addresses.json) has 203 unique addresses. An independent full log-range scan is still open.

The [runtime receipt](runtime-screen.json) records Ethereum code at all 203 addresses. Five independent address runtimes match verified source bundles, exposing [18 direct ABI entries](callables.json). The [verified-shell route receipt](verified-shell-routes.json) captures three pinned implementation routes and 122 delegated selector pairs. Source verification for most vault shells and complete callable coverage remain open.

The [report receipts](report-source-comparisons.json) include yAudit's Euler, Aave integration and Aave operator reports. The deployed VaultManager and collateral vault factory implementation files differ from the two public Euler review versions. The wrapper implementation file differs from the Aave wrapper review revision. The Aave integration and operator snapshots cited in the original repository did not resolve through the public repository mirror, so their deployed code comparisons remain open. Full release checks are pending.

The [factory vault routing receipt](factory-storage-routes.json) records 190 two-provider EIP-1967 storage and implementation reads. The matched implementation ABI supplies 672 candidate address–selector pairs. They remain separate from source-backed shell coverage.
