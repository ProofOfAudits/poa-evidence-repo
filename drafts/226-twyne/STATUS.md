# Twyne on Ethereum

The [deployment references](registry-references.json) identify 16 official Ethereum addresses and two DefiLlama factories. The [factory event receipt](indexed-factory-events.json) records 190 creation events indexed by Routescan through block 26,392,435. All 190 returned events match transaction receipts from two independent Ethereum RPC providers. The [combined inventory](inventory-addresses.json) has 203 unique addresses. An independent full log-range scan is still open.

The [runtime receipt](runtime-screen.json) records Ethereum code at all 203 addresses. The initial screen matched five independent address runtimes to verified source bundles, exposing [18 direct ABI entries](callables.json). The [verified-shell route receipt](verified-shell-routes.json) captures three pinned implementation routes and 122 delegated selector pairs.

The [report receipts](report-source-comparisons.json) include yAudit's Euler, Aave integration and Aave operator reports. The deployed VaultManager and collateral vault factory implementation files differ from the two public Euler review versions. The wrapper implementation file differs from the Aave wrapper review revision. The Aave integration and operator snapshots cited in the original repository did not resolve through the public repository mirror, so their deployed code comparisons remain open. Full release checks are pending.

The [factory vault routing receipt](factory-storage-routes.json) records 190 two-provider EIP-1967 storage and implementation reads. The first implementation source match supplied 672 selector candidates, before the additional rebuilds below.

The [callable source observations](callable-source-observations.json) map **7,577 address–callable entries** to source declarations. Five previously unconfirmed collateral-vault implementations now reproduce pinned runtime using the compiler-declared immutable slots. The two remaining Euler shells were rebuilt from a representative's compiler input against each address's own immutable values and pinned bytes. All 7,298 delegated entries now have both a routed implementation ABI and a shell-code observation. Some shell rebuilds match the executable bytes with differing compiler metadata. Their full build identity remains open.

The [governance Safe receipt](governance-safe-route.json) separately confirms the singleton through both `masterCopy()` and storage slot zero, exposing 30 runtime-matched ABI selectors at the Safe entry point. The intermediate-vault factory and Health Stats Viewer still lack confirmed source builds. Euler module dispatch and full audit-scope classification also remain open.

The [additional report comparisons](additional-report-comparisons.json) record yAudit’s later review references and SecEureka’s evidence connecting selected public source to a private review. SecEureka’s public mirror statement applies to its targeted PR review. The file comparisons do not extend that review to other functions.
