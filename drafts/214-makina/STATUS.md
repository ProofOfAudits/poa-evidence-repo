# Makina on Ethereum

The [DefiLlama adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/master/projects/makina-finance/index.js) identifies the Ethereum deployment factories. The [official address registry](official-registry.json) records the Ethereum addresses listed in the core and periphery documentation. The [factory event receipt](factory-events.json) records 18 creation events at Ethereum block 26,392,435. Two providers corroborate each transaction receipt. The [combined inventory](inventory-addresses.json) covers 74 distinct candidate addresses across the two sources.

The [pinned runtime screen](runtime-screen.json) confirmed deployment code for all 74 addresses, including one recovered on a second attempt. Twenty-eight returned a source-bundle runtime match. Proxy implementations and their ABI coverage are still being reconciled.

The [report receipts](report-scopes.json) record the original report hashes, named revisions and physical scope pages for ChainSecurity, Enigma Dark and Sigma Prime. Report credits depend on the deployed implementation and source comparisons.

The [direct callable receipt](callables.json) records every callable ABI entry returned by source bundles that matched the pinned runtime across 28 addresses, for 264 address and callable pairs. Delegated and additional factory-created contract routes require separate proof.

At the pin, two providers corroborated [36 proxy routes](proxy-routes.json) using the EIP-1967 implementation or beacon slots. Verified ABIs cover 17 of 24 distinct implementation and beacon targets. Exact runtime hashes also bind 8 previously unmatched proxies to source-verified sibling deployments. Verified proxy shells and implementation ABIs establish **913 delegated callable pairs**. The remaining 662 selector and address pairs have a confirmed route and verified implementation ABI and still require verified proxy-shell source evidence.
