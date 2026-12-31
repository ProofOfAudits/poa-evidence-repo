# Wildcat on Ethereum

The [deployment references](registry-references.json) cover the DefiLlama adapter and first-party registry, including legacy Ethereum entries. The [two-provider registry reads](registry-reads.json) enumerate 89 registered markets, two controller factories and four controllers from the adapter's ArchController at block 26,392,435. The [combined inventory](inventory-addresses.json) contains 102 addresses. The adapter's excluded Kinto market stays in the deployment inventory.

The [runtime screen](runtime-screen.json) found code at all 102 addresses and matched verified source runtimes at 63. The [ABI inventory](callables.json) records **3,429 direct address–callable entries**. The other 39 addresses still lack the required source match. Independently named hook deployments and full historical registration coverage still need enumeration.

The [Code4rena and source comparisons](report-source-comparisons.json) preserve the report and its linked GitHub competition snapshot. Fifty-five primary source comparisons were available, including one byte-for-byte match. The exact scope and reachable dependencies still need callable-level proof.
