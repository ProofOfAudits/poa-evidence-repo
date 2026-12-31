# Bancor V2.1 converter registry on Ethereum

The [DefiLlama adapter and Bancor sources](registry-references.json) identify the Ethereum ContractRegistry and its converter-registry key. At block 26,392,435 the [two-provider registry reads](deployment-discovery.json) resolved 347 liquidity pool anchors and their converter addresses. The [deduplicated inventory](inventory-addresses.json) includes both registry contracts, both sides of each anchor–converter link and 696 total addresses. Historical registry entries and independent product dependencies remain open.

The [runtime screen](runtime-screen.json) found code at all 696 addresses. The [verified ABIs](callables.json) cover 477 deployments with 16,757 direct entries. The [identical-runtime family receipts](runtime-families.json) add 6,925 direct entries at another 202 addresses, for **23,682 direct address–callable entries**. The other 17 deployed addresses still lack matched source-backed ABIs.

The [PeckShield and Halborn receipts](report-source-comparisons.json) preserve original report checksums and stated scope. PeckShield names governance and the liquidity-protection subdirectory. That scope does not provide registry-wide converter coverage. The liquidity-protection reviewed revision and full callable classification remain open.
