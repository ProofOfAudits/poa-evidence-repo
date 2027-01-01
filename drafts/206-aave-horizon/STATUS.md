# #206 Aave Horizon RWA on Ethereum

Draft for Ethereum mainnet block 26,392,435. [DefiLlama](https://defillama.com/protocol/aave-horizon-rwa) tracks Horizon separately from Aave V3.

The [official Horizon address book](https://github.com/bgd-labs/aave-address-book/blob/61cf64d5a9b6896f754ae36ae762e1d66499b9eb/src/AaveV3EthereumHorizon.sol) lists 85 distinct addresses. The inventory needs pinned runtime, proxy, dependency and reserve reconciliation before any coverage count is final.

The [Certora report](https://github.com/aave/aave-v3-horizon/blob/ffcc9a9658b72074b876b44cdba42ffa8e0081c9/audits/2025-05-30_Certora_Aave_Horizon-v3.3.0.pdf) has SHA-256 `4829462e17fd1593f75cc13a59a170c29c154fa73c62945532564ac7b5a0d7d5`. Page 3 lists seven files and reviewed revision `04419e2`. The [StErMi report](https://github.com/aave/aave-v3-horizon/blob/ffcc9a9658b72074b876b44cdba42ffa8e0081c9/audits/2025-06-25_StErMi_Aave_Horizon-v3.3.0.pdf) has SHA-256 `1f63681f73e8399dd1906038051c89e1eafc051e81038d1cbead326a6aca907a`. Page 2 identifies review commit `04419e25d3e87327487517bf0846ffa65aac35a2` and final fix-review commit `417a4768051126e14e492dd088c5b64add4a5b24`. Both full hashes resolve in the official repository. Scope and code comparisons remain per file, including any limits on which files the fix review covers.

Open gates include the complete deployment reconciliation, deployed-source and callable inventory, scope binding and comparative proof for all four statuses, earlier-row comparison, and independent review.

The [pinned address inventory](pinned-address-inventory.json) records deployed bytecode for all 85 registry addresses and 13 additional EIP-1967 implementations discovered from storage. Of those 98 addresses, 90 do not appear as a contract or storage address in the indexed builds of `main` at `f3d7fe637e66f02fa3a64b131a43e90c6274ac1b`. The [registry revision at the pinned block](https://github.com/bgd-labs/aave-address-book/blob/bf23498b2f503a75842e244c3403d73fc3fdae2b/src/AaveV3EthereumHorizon.sol) lists 77 addresses, all present in the later list. These counts include external assets listed by the registry and remain subject to scope reconciliation.

Tenderly returned historical runtime for all 98 addresses. Flashbots corroborated the runtime of 41. Sourcify artifacts matched the pinned runtime of 79 addresses and supplied 1,229 ABI signature entries. The other 19 returned HTTP 404 from Sourcify and HTTP 403 from the Blockscout fallback. ABI entries count signatures at each source address and exclude delegated functions that need routing evidence.

The [Certora source comparison](certora-source-comparison.json) records seven scoped files over two deployed bundles. `AToken.sol` and `Errors.sol` match the reviewed source. The other compared file occurrences differ at the initial reviewed revision. Applicable fix-review scope and other report coverage must be reconciled before assigning per-function statuses.

## Pinned callable attribution

A two-provider capture found code at 95 of 99 investigated addresses, including targets from the standard proxy slots. The [compiler declaration map](registry-callable-provenance.json) links 2,782 address-and-signature candidates to defining source. The [report links](callable-report-links.json) join 315 of those candidates to file comparisons and primary report scope by exact deployed source digest.

The deployment scope, custom routes, and audit coverage still require reconciliation. The website catalog and four status gates remain open. [Pinned runtime receipts](registry-runtime.json)

The [source registry fallback rebuilds](routescan-source-rebuilds.json) reproduce the complete pinned runtime of 12 additional source candidates and the executable bytecode of three more after recording compiler metadata differences. The builds add 110 mapped address-and-signature candidates to the working inventory, for 2,892 in total. Scope and dependency reconciliation still determine which candidates enter the final catalog.
