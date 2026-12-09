# Circle CCTP V2

Slot #76. Ethereum mainnet only. Verification block 26,392,435.

- Official starting registry: https://developers.circle.com/cctp/references/contract-addresses
- Review in progress. Catalog publication requires a complete address and function inventory, pinned source, audit evidence, all four gates, and zero unchecked rows.

## Pinned deployment inventory

Official registry: https://developers.circle.com/cctp/references/contract-addresses

- The Circle registry snapshot dated December 8, 2026 lists five Ethereum addresses for this product. All five were read, and the three EIP-1967 implementations resolved at the pinned block.
- The TokenMessengerV2 `localMinter()` read resolves to the listed TokenMinterV2. For the registry entry labeled MessageV2, the explorer identifies the deployed contract as AddressUtilsExternal. Keep both names pending a source/linkage comparison.
- All eight observed registry addresses and implementations matched a Solidity rebuild, either exactly or after normalization of compiler metadata and immutables. The remaining dependency inventory and reviewed-commit report evidence are open. The project security policy does not provide a scoped audit report.
- Protocol source reference: https://github.com/circlefin/evm-cctp-contracts/tree/a92a2b4e7e6ef99bf0b05dca71780f5ec190e729
- Circle registry snapshot SHA-256: `7f036b0f5175352354d5e95d09bc81572bd1cbb11ada9a0217b989f2cd9c8b34`.

The two RPC providers returned identical runtime for every address in this table. [The receipt](./pinned-deployments.json) records SHA-256 of the decoded runtime, route reads, and signatures obtained where the explorer provided an ABI. ABI counts are for each listed address and can include overlapping or delegated surfaces. They are not catalog totals.

| Contract or observed route | Address | Runtime bytes | Explorer ABI functions |
| --- | --- | ---: | ---: |
| TokenMessengerV2 | `0x28b5a0e9C621a5BadaA536219b3a228C8168cf5d` | 2175 | 5 |
| TokenMessengerWithFees | `0x71f54F818671cD0D7ea140Da213e5C8b5C92a408` | 130 | 0 |
| MessageTransmitterV2 | `0x81D40F21F12A8F0E3252Bccb954D722d4c464B64` | 2175 | 5 |
| TokenMinterV2 | `0xfd78EE919681417d192449715b2594ab58f5D002` | 9295 | 26 |
| MessageV2 | `0xec546b6B005471ECf012e5aF77FBeC07e0FD8f78` | 281 | 2 |
| TokenMessengerV2 eip1967Implementation | `0x555e272506c06e7e559d57418563742afe363ec8` | 14890 | 28 |
| TokenMessengerWithFees eip1967Implementation | `0x5fb936acceadbe82e1474cbda0a44cf5a600210f` | 9955 | 17 |
| MessageTransmitterV2 eip1967Implementation | `0xa30c41865729c248067704d4db9f38385cbe1186` | 16882 | 31 |

The function catalog and active release are unchanged. No four-status classification or independent sign-off is claimed for this draft.

## Audit scope for publication

The pinned runtime inventory identifies deployment targets. Eight inherited OpenZeppelin callables now have same-code file-level report evidence. Public reports with verifiable reviewed commits and file citations for Circle’s V2 contracts remain open.

[Callable audit scope by contract, signature and selector](./CALLABLE-AUDIT-SCOPE.md).

The [MessageV2 address identity check](./messagev2-address-identity.json) verifies that the address labeled MessageV2 in Circle’s registry runs AddressUtilsExternal. The compiler reproduced the pinned runtime exactly, and the deployed source matches Circle’s published AddressUtilsExternal.sol byte for byte. Its two actual callable signatures remain in the inventory under the registry label and compiled identity. A report citation for this file remains open.

The [official source reconciliation](./official-source-reconciliation.json) compares the deployed defining files with tagged Circle releases. Six of the seven Circle source entries have byte-identical matches. The deployed TokenMessengerV2 implementation matches older release tags, including release-2025-06-26T195550. The sponsored-extension repo contains the interface and test mock. The separate Circle Fee Orchestrator release supplies the deployed fee messenger source. The release references provide source provenance. A public CCTP V2 report with file scope and a reviewed revision remains the publication blocker.

The [OpenZeppelin library scope receipt](./openzeppelin-library-scope.json) records all reports searched and the exact reviewed revisions. The v5.6 audit names Proxy.sol and UUPSUpgradeable.sol on PDF page 6. Both files match the deployed fee messenger files after normalization. The earlier legacy proxy source differs from the reviewed v5 file, and the reviewed versions omit the legacy receive entry point. The v5.0 audit names the non-upgradeable ownership contracts. The deployed upgradeable counterparts still need an exact-file citation.

The [pinned contract routes](./pinned-contract-routes.json) confirm that the fee messenger routes to FeeManager and FeeManager routes to FeeTaker. FeeManager and its proxy add 36 verified callable entries, including four more same-code OpenZeppelin rows. The defining Circle files match the published Fee Orchestrator release byte for byte. FeeTaker and its implementation have matching runtime across the two RPC providers. The public source tree contains the FeeTaker interface, and the FeeTaker implementation still lacks verified source and a complete callable inventory. The USDC blacklist route reaches the USDC token, and the fee collection address has empty runtime.
