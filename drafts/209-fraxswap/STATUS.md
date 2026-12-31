# 209-fraxswap Ethereum deployment review

[DefiLlama adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/d519d9368b1af62486988346fe7754835d671149/projects/frax-swap/index.js) at Ethereum block 26,392,435. Deployment reconciliation, report scope, four status checks and independent review are open.

The [inventory](inventory.json) includes two Ethereum factories and three routers from the [official constants](https://github.com/FraxFinance/frax-solidity/blob/2702e7e147212b85a28e198a7eba1c3bab9119db/src/types/constants.ts), 14 V1 and 30 V2 pairs from pinned `allPairsLength()` and `allPairs(i)` reads, and the router and executor identified below. Tenderly and Alchemy returned identical pinned runtime and EIP-1967 slot values for all 51 addresses. The ABI counts repeat signatures across deployments. Complete dependency reconciliation remains open.

The [CODESPECT report](https://github.com/FraxFinance/frax-solidity/blob/2702e7e147212b85a28e198a7eba1c3bab9119db/src/audits/070_Frax_Router_MultihopV2.pdf) has SHA-256 `84fc513afa0172719a0b178bd10e12260a68b31a9e458cfd8bc537ab9ac6359a`. PDF page 6 lists “FraxswapRouterMultihopV2.sol” and “PancakeV3Plugin.sol”. It identifies audit revision `cca72784197038d57d31dd0a6b5f23c32c265c95` and final revision `488caac2271217cf6a5b817fb7e1fc4d61f8956d`. GitHub returned 404 for both in FraxFinance/dev-fraxswap-v3. The report describes a fix review. Independent source comparison and separate factory and pair scope checks remain open.

The V2 pair `0xe16ae89c42ae4dcbadb3e67aa751e53cf9eaf006` has runtime bytes identical to another V2 pair with a verified Sourcify artifact. The inventory records the verified reference address and preserves the original result for the direct source lookup.
