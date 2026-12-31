# #206 Aave Horizon RWA on Ethereum

Draft for Ethereum mainnet block 26,392,435. [DefiLlama](https://defillama.com/protocol/aave-horizon-rwa) tracks Horizon separately from Aave V3.

The [official Horizon address book](https://github.com/bgd-labs/aave-address-book/blob/61cf64d5a9b6896f754ae36ae762e1d66499b9eb/src/AaveV3EthereumHorizon.sol) lists 85 distinct addresses. The inventory needs pinned runtime, proxy, dependency and reserve reconciliation before any coverage count is final.

The [Certora report](https://github.com/aave/aave-v3-horizon/blob/ffcc9a9658b72074b876b44cdba42ffa8e0081c9/audits/2025-05-30_Certora_Aave_Horizon-v3.3.0.pdf) has SHA-256 `4829462e17fd1593f75cc13a59a170c29c154fa73c62945532564ac7b5a0d7d5`. Page 3 lists seven files and reviewed revision `04419e2`. The [StErMi report](https://github.com/aave/aave-v3-horizon/blob/ffcc9a9658b72074b876b44cdba42ffa8e0081c9/audits/2025-06-25_StErMi_Aave_Horizon-v3.3.0.pdf) has SHA-256 `1f63681f73e8399dd1906038051c89e1eafc051e81038d1cbead326a6aca907a`. Page 2 identifies review commit `04419e25d3e87327487517bf0846ffa65aac35a2` and final fix-review commit `417a4768051126e14e492dd088c5b64add4a5b24`. Both full hashes resolve in the official repository. Scope and code comparisons remain per file, including any limits on which files the fix review covers.

Open gates include the complete deployment reconciliation, deployed-source and callable inventory, scope binding and comparative proof for all four statuses, earlier-row comparison, and independent review.
