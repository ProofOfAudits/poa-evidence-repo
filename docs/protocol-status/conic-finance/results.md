# Conic Finance Ethereum

The [DefiLlama protocol](https://defillama.com/protocol/conic-finance) reported $42,555 at timestamp 1797836039. The [adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/main/projects/conic-omnipool/index.js) uses two Ethereum controllers. The inventory starts with all 34 contracts in the [official deployment map](https://github.com/ConicFinance/protocol/blob/32fbb3dfbd3726a293572ddbb2f0f8b9412bcaec/build/deployments/map.json) and adds contracts resolved through the two pinned registry routes and their protocol-owned dependencies.

The catalog has 75 addresses and 1803 callable entries. Blast and dRPC agreed on 405 reads at Ethereum block 26,392,435. The checks include live runtime code, proxy and beacon slots, controller registries, pool adapters, Curve and Convex handler routes, reward managers and the pool LP tokens. A repeat check over 168 runtime, storage and selected route observations agreed again at finalized block 26,677,664. Source is a Sourcify runtime match for every address, and callable entries were derived from the verified Solidity sources with the checksum-pinned compiler. The build ID is `4d1070370c1777f9123d697705589549908f3d461942247745a996292f8f61ef`.

The two controllers list 12 registry entries at the pin, including six inactive legacy Omnipools and the inflation redirection pool. DefiLlama excludes the inflation redirection pool from its TVL calculation. The catalog includes that contract and its constructor-created LP token because they have live code on the legacy registry route. Sourcify verified the LP token’s creation and runtime against the public compiler input in [match 62814784](https://repo.sourcify.dev/contracts/partial_match/1/0xfd2d3B9e573DC9949CA92d1A6428705eDaa517dE/metadata.json). Conic-owned adapters and handlers are included. External Curve pools, external Convex contracts, external assets and feeds, a code-empty owner address and the shared Safe minter are outside the inventory.

## Controller registry

| Controller | Registered pool |
| --- | --- |
| `0x013A3Da6591d3427F164862793ab4e388F9B587e` | [`0xAbb735648a076d570AfF2A61D8D141099823EAe9`](https://etherscan.io/address/0xAbb735648a076d570AfF2A61D8D141099823EAe9) |
| `0x013A3Da6591d3427F164862793ab4e388F9B587e` | [`0x07b577f10d4e00f3018542d08a87F255a49175A5`](https://etherscan.io/address/0x07b577f10d4e00f3018542d08a87F255a49175A5) |
| `0x013A3Da6591d3427F164862793ab4e388F9B587e` | [`0x40293380F5292Bb13905608b35a936c332f07f94`](https://etherscan.io/address/0x40293380F5292Bb13905608b35a936c332f07f94) |
| `0x013A3Da6591d3427F164862793ab4e388F9B587e` | [`0xf432110e5206356CD6448dA16b05394a89B44CeF`](https://etherscan.io/address/0xf432110e5206356CD6448dA16b05394a89B44CeF) |
| `0x013A3Da6591d3427F164862793ab4e388F9B587e` | [`0x369cBC5C6f139B1132D3B91B87241B37Fc5B971f`](https://etherscan.io/address/0x369cBC5C6f139B1132D3B91B87241B37Fc5B971f) |
| `0x013A3Da6591d3427F164862793ab4e388F9B587e` | [`0xBb787d6243a8D450659E09ea6fD82F1C859691e9`](https://etherscan.io/address/0xBb787d6243a8D450659E09ea6fD82F1C859691e9) |
| `0x013A3Da6591d3427F164862793ab4e388F9B587e` | [`0xb652710eab40B6Ed32D6c32053fC37eF234562c2`](https://etherscan.io/address/0xb652710eab40B6Ed32D6c32053fC37eF234562c2) |
| `0x2790EC478f150a98F5D96755601a26403DF57EaE` | [`0x89dc3E9d493512F6CFb923E15369ebFddE591988`](https://etherscan.io/address/0x89dc3E9d493512F6CFb923E15369ebFddE591988) |
| `0x2790EC478f150a98F5D96755601a26403DF57EaE` | [`0x80a3604977270B7Ef2e637f9Eb78cE1c3FA64316`](https://etherscan.io/address/0x80a3604977270B7Ef2e637f9Eb78cE1c3FA64316) |
| `0x2790EC478f150a98F5D96755601a26403DF57EaE` | [`0x3367070ed152e2b715eef48D157685Cf496f3543`](https://etherscan.io/address/0x3367070ed152e2b715eef48D157685Cf496f3543) |
| `0x2790EC478f150a98F5D96755601a26403DF57EaE` | [`0x72c23c94f68669C7B6A5B6e8c87aa9B70c263140`](https://etherscan.io/address/0x72c23c94f68669C7B6A5B6e8c87aa9B70c263140) |
| `0x2790EC478f150a98F5D96755601a26403DF57EaE` | [`0xb083AD0933fADF12761450a4FD45775B9Fb6Df77`](https://etherscan.io/address/0xb083AD0933fADF12761450a4FD45775B9Fb6Df77) |

## Verified contract inventory

| Contract | Address | Callable entries | Evidence |
| --- | --- | ---: | --- |
| controller-f57eae | [`0x2790EC478f150a98F5D96755601a26403DF57EaE`](https://etherscan.io/address/0x2790EC478f150a98F5D96755601a26403DF57EaE) | 49 | Conic official mainnet deployment map |
| controller-9b587e | [`0x013A3Da6591d3427F164862793ab4e388F9B587e`](https://etherscan.io/address/0x013A3Da6591d3427F164862793ab4e388F9B587e) | 31 | Legacy Controller identified in the DefiLlama adapter and by its registered pools |
| bonding-7d6b9c | [`0xC3D0D54aFf5209118aED32253cC8EC5f417d6B9C`](https://etherscan.io/address/0xC3D0D54aFf5209118aED32253cC8EC5f417d6B9C) | 50 | Conic official mainnet deployment map |
| bondinghelper-6a6c07 | [`0x447528A9f8423A68819B2DA43E157205E26A6C07`](https://etherscan.io/address/0x447528A9f8423A68819B2DA43E157205E26A6C07) | 1 | Conic official mainnet deployment map |
| chainlinkoracle-fe04b7 | [`0xd918685c42A248Ff471ef87e005718C4AaFe04B7`](https://etherscan.io/address/0xd918685c42A248Ff471ef87e005718C4AaFe04B7) | 7 | Conic official mainnet deployment map |
| cnclockerv3-5b2c93 | [`0x8b318d1d27ee1E4329d88F0c1E9bc3A1025B2c93`](https://etherscan.io/address/0x8b318d1d27ee1E4329d88F0c1E9bc3A1025B2c93) | 49 | Conic official mainnet deployment map |
| cncmintingrebalancingrewardshandler-077f9d | [`0x53a2f0333F7320e862616211b0E44E4354077f9D`](https://etherscan.io/address/0x53a2f0333F7320e862616211b0E44E4354077f9D) | 14 | Conic official mainnet deployment map |
| cncmintingrebalancingrewardshandler-6a94a6 | [`0x017F5f86dF6aA8D5B3c01E47E410D66f356A94A6`](https://etherscan.io/address/0x017F5f86dF6aA8D5B3c01E47E410D66f356A94A6) | 18 | Protocol-owned contract returned by a pinned Conic contract getter |
| cncmintingrebalancingrewardshandlerv2-eda545 | [`0x4D080be793fb7934a920cbDd95010b893AEda545`](https://etherscan.io/address/0x4D080be793fb7934a920cbDd95010b893AEda545) | 17 | Protocol-owned contract returned by a pinned Conic contract getter |
| cnctoken-0f5cfc | [`0x9aE380F0272E2162340a5bB646c354271c0F5cFC`](https://etherscan.io/address/0x9aE380F0272E2162340a5bB646c354271c0F5cFC) | 33 | Conic official mainnet deployment map |
| conicdebttoken-5e928a | [`0xFB588886715a263F69c1edd4e84e0Ac1855E928A`](https://etherscan.io/address/0xFB588886715a263F69c1edd4e84e0Ac1855E928A) | 29 | Conic official mainnet deployment map |
| conicethpool-6f3543 | [`0x3367070ed152e2b715eef48D157685Cf496f3543`](https://etherscan.io/address/0x3367070ed152e2b715eef48D157685Cf496f3543) | 59 | Conic official mainnet deployment map |
| conicethpool-9691e9 | [`0xBb787d6243a8D450659E09ea6fD82F1C859691e9`](https://etherscan.io/address/0xBb787d6243a8D450659E09ea6fD82F1C859691e9) | 45 | Enumerated from a Conic controller at the pinned block |
| coniclptokenoracle-d210bb | [`0x364E5736D9ff2d3C2Fb3F8ecCD33D97bb4D210BB`](https://etherscan.io/address/0x364E5736D9ff2d3C2Fb3F8ecCD33D97bb4D210BB) | 10 | Conic official mainnet deployment map |
| conicpool-23eae9 | [`0xAbb735648a076d570AfF2A61D8D141099823EAe9`](https://etherscan.io/address/0xAbb735648a076d570AfF2A61D8D141099823EAe9) | 48 | Enumerated from a Conic controller at the pinned block |
| conicpool-263140 | [`0x72c23c94f68669C7B6A5B6e8c87aa9B70c263140`](https://etherscan.io/address/0x72c23c94f68669C7B6A5B6e8c87aa9B70c263140) | 59 | Enumerated from a Conic controller at the pinned block |
| conicpool-591988 | [`0x89dc3E9d493512F6CFb923E15369ebFddE591988`](https://etherscan.io/address/0x89dc3E9d493512F6CFb923E15369ebFddE591988) | 59 | Conic official mainnet deployment map |
| conicpool-9175a5 | [`0x07b577f10d4e00f3018542d08a87F255a49175A5`](https://etherscan.io/address/0x07b577f10d4e00f3018542d08a87F255a49175A5) | 48 | Enumerated from a Conic controller at the pinned block |
| conicpool-a64316 | [`0x80a3604977270B7Ef2e637f9Eb78cE1c3FA64316`](https://etherscan.io/address/0x80a3604977270B7Ef2e637f9Eb78cE1c3FA64316) | 59 | Conic official mainnet deployment map |
| conicpool-b6df77 | [`0xb083AD0933fADF12761450a4FD45775B9Fb6Df77`](https://etherscan.io/address/0xb083AD0933fADF12761450a4FD45775B9Fb6Df77) | 59 | Enumerated from a Conic controller at the pinned block |
| conicpool-f07f94 | [`0x40293380F5292Bb13905608b35a936c332f07f94`](https://etherscan.io/address/0x40293380F5292Bb13905608b35a936c332f07f94) | 48 | Enumerated from a Conic controller at the pinned block |
| conicpoolv2-5b971f | [`0x369cBC5C6f139B1132D3B91B87241B37Fc5B971f`](https://etherscan.io/address/0x369cBC5C6f139B1132D3B91B87241B37Fc5B971f) | 48 | Enumerated from a Conic controller at the pinned block |
| conicpoolv2-b44cef | [`0xf432110e5206356CD6448dA16b05394a89B44CeF`](https://etherscan.io/address/0xf432110e5206356CD6448dA16b05394a89B44CeF) | 48 | Enumerated from a Conic controller at the pinned block |
| conicpoolweightmanager-16f7c4 | [`0x9c323a3b948098B411f44b55779288F01116F7c4`](https://etherscan.io/address/0x9c323a3b948098B411f44b55779288F01116F7c4) | 18 | Conic official mainnet deployment map |
| conicpoolweightmanager-180846 | [`0xfC468D8100A453764A6c10eA7F80BC3bb4180846`](https://etherscan.io/address/0xfC468D8100A453764A6c10eA7F80BC3bb4180846) | 18 | Conic official mainnet deployment map |
| conicpoolweightmanager-2f9fe6 | [`0x334c73633eCD1b7fec145B9e5430343eF32f9Fe6`](https://etherscan.io/address/0x334c73633eCD1b7fec145B9e5430343eF32f9Fe6) | 18 | Protocol-owned contract returned by a pinned Conic contract getter |
| conicpoolweightmanager-73de46 | [`0xa0a2140C12195401A37887487ae1d0EDAc73de46`](https://etherscan.io/address/0xa0a2140C12195401A37887487ae1d0EDAc73de46) | 18 | Protocol-owned contract returned by a pinned Conic contract getter |
| conicpoolweightmanager-a9b5ed | [`0x859Cf09f2cC41bBC4a8b92bDDF9c521BcCA9B5ED`](https://etherscan.io/address/0x859Cf09f2cC41bBC4a8b92bDDF9c521BcCA9B5ED) | 18 | Conic official mainnet deployment map |
| convexhandler-92d798 | [`0xca432AbffBe075CC3fA63a8FA9Fb933d6f92D798`](https://etherscan.io/address/0xca432AbffBe075CC3fA63a8FA9Fb933d6f92D798) | 11 | Conic official mainnet deployment map |
| convexhandlerv3-21943d | [`0x635228EDAEAd8a76b6ae1779bd7682043321943D`](https://etherscan.io/address/0x635228EDAEAd8a76b6ae1779bd7682043321943D) | 12 | Protocol-owned contract returned by a pinned Conic contract getter |
| curveadapter-0e898c | [`0x396b4Ca70A59Cf44F26C89e525212F9fc10E898C`](https://etherscan.io/address/0x396b4Ca70A59Cf44F26C89e525212F9fc10E898C) | 14 | Conic official mainnet deployment map |
| curvehandler-3b8928 | [`0xC48782b432df53De02Cb75501A8bB38D063b8928`](https://etherscan.io/address/0xC48782b432df53De02Cb75501A8bB38D063b8928) | 4 | Protocol-owned contract returned by a pinned Conic contract getter |
| curvehandler-529b13 | [`0xBcFacE618465F7D35cE82992FbE92e63C0529b13`](https://etherscan.io/address/0xBcFacE618465F7D35cE82992FbE92e63C0529b13) | 4 | Conic official mainnet deployment map |
| curvehandlerv3-1e8b6c | [`0xD775ae26F89bcd89e66485324D8830c0EF1e8B6c`](https://etherscan.io/address/0xD775ae26F89bcd89e66485324D8830c0EF1e8B6c) | 4 | Protocol-owned contract returned by a pinned Conic contract getter |
| curvelporacle-951be0 | [`0x143f4fbc7b9d4235B2D8a74E905598dA7E951be0`](https://etherscan.io/address/0x143f4fbc7b9d4235B2D8a74E905598dA7E951be0) | 9 | Conic official mainnet deployment map |
| curveregistrycache-22ca4f | [`0x8f3A3Deb24BfA1fab9dF4b74b50E1Fd3C922Ca4F`](https://etherscan.io/address/0x8f3A3Deb24BfA1fab9dF4b74b50E1Fd3C922Ca4F) | 26 | Protocol-owned contract returned by a pinned Conic contract getter |
| curveregistrycache-6273c0 | [`0x29E06bBA53f73E271859214D9D87a1bE636273C0`](https://etherscan.io/address/0x29E06bBA53f73E271859214D9D87a1bE636273C0) | 20 | Conic official mainnet deployment map |
| curveregistrycachev2-cf97c9 | [`0x3905A3C1156f67BB55366d7A5a11D1043dcf97c9`](https://etherscan.io/address/0x3905A3C1156f67BB55366d7A5a11D1043dcf97c9) | 19 | Protocol-owned contract returned by a pinned Conic contract getter |
| debtpool-01d5ca | [`0xCFe7bA85D916875779F9668b606b70051901D5ca`](https://etherscan.io/address/0xCFe7bA85D916875779F9668b606b70051901D5ca) | 11 | Conic official mainnet deployment map |
| ethzap-0d42b3 | [`0x78036Dc2785EaCD76CCa4aB6EAc6b8105d0d42B3`](https://etherscan.io/address/0x78036Dc2785EaCD76CCa4aB6EAc6b8105d0d42B3) | 5 | Conic official mainnet deployment map |
| frxethpriceoracle-76f21c | [`0x7EeA9d690162bc71Bb81B9BA83b53d4AD376F21C`](https://etherscan.io/address/0x7EeA9d690162bc71Bb81B9BA83b53d4AD376F21C) | 7 | Conic official mainnet deployment map |
| genericoracle-114e07 | [`0x865934bEa4Ffe1B51260a99455B1561BC3114E07`](https://etherscan.io/address/0x865934bEa4Ffe1B51260a99455B1561BC3114E07) | 12 | Conic official mainnet deployment map |
| genericoraclev2-a344b0 | [`0x286eF89cD2DA6728FD2cb3e1d1c5766Bcea344b0`](https://etherscan.io/address/0x286eF89cD2DA6728FD2cb3e1d1c5766Bcea344b0) | 9 | Protocol-owned contract returned by a pinned Conic contract getter |
| governanceproxy-6cdaaf | [`0x38A40942cB275D941309d5Af28b44d27576CdaAf`](https://etherscan.io/address/0x38A40942cB275D941309d5Af28b44d27576CdaAf) | 18 | Conic official mainnet deployment map |
| governanceproxy-d1d902 | [`0xCb7c67bDde9F7aF0667E8d82bb87F1432Bd1d902`](https://etherscan.io/address/0xCb7c67bDde9F7aF0667E8d82bb87F1432Bd1d902) | 18 | Protocol-owned contract returned by a pinned Conic contract getter |
| inflationmanager-105b16 | [`0x05F494E6554fab539873dcF92A4D2F6930105B16`](https://etherscan.io/address/0x05F494E6554fab539873dcF92A4D2F6930105B16) | 19 | Conic official mainnet deployment map |
| inflationmanager-1a5a25 | [`0xAb92BBE0151e1A1884A9E69f544b73334F1A5A25`](https://etherscan.io/address/0xAb92BBE0151e1A1884A9E69f544b73334F1A5A25) | 8 | Protocol-owned contract returned by a pinned Conic contract getter |
| inflationmanager-88fd7b | [`0xf4A364d6B513158dC880d0e8DA6Ae65B9688FD7B`](https://etherscan.io/address/0xf4A364d6B513158dC880d0e8DA6Ae65B9688FD7B) | 20 | Protocol-owned contract returned by a pinned Conic contract getter |
| inflationredirectionpool-4562c2 | [`0xb652710eab40B6Ed32D6c32053fC37eF234562c2`](https://etherscan.io/address/0xb652710eab40B6Ed32D6c32053fC37eF234562c2) | 13 | Enumerated from a Conic controller at the pinned block |
| lptoken-081b07 | [`0x1A7B66b3Fa6a29b7d8e5B38eacdb0a38B8081B07`](https://etherscan.io/address/0x1A7B66b3Fa6a29b7d8e5B38eacdb0a38B8081B07) | 14 | Protocol-owned contract returned by a pinned Conic contract getter |
| lptoken-0f478f | [`0xB569bD86ba2429fd2D8D288b40f17EBe1d0f478f`](https://etherscan.io/address/0xB569bD86ba2429fd2D8D288b40f17EBe1d0f478f) | 14 | Protocol-owned contract returned by a pinned Conic contract getter |
| lptoken-1cbdb3 | [`0x6250BB30715Ef579D6e821798f5e096A591CbDB3`](https://etherscan.io/address/0x6250BB30715Ef579D6e821798f5e096A591CbDB3) | 16 | Protocol-owned contract returned by a pinned Conic contract getter |
| lptoken-564a8c | [`0x9961BdBE8B7091E584c2bF9D0a160C583f564A8c`](https://etherscan.io/address/0x9961BdBE8B7091E584c2bF9D0a160C583f564A8c) | 16 | Conic official mainnet deployment map |
| lptoken-5e035e | [`0xd02bCdBE1d7790bDc4E1c365BFF8269D8F5e035e`](https://etherscan.io/address/0xd02bCdBE1d7790bDc4E1c365BFF8269D8F5e035e) | 16 | Conic official mainnet deployment map |
| lptoken-7b4a47 | [`0x3565A68666FD3A6361F06f84637E805b727b4A47`](https://etherscan.io/address/0x3565A68666FD3A6361F06f84637E805b727b4A47) | 14 | Protocol-owned contract returned by a pinned Conic contract getter |
| lptoken-a394d3 | [`0x58649Ec8adD732ea710731b5Cb37c99529A394d3`](https://etherscan.io/address/0x58649Ec8adD732ea710731b5Cb37c99529A394d3) | 16 | Conic official mainnet deployment map |
| lptoken-a517de | [`0xfd2d3B9e573DC9949CA92d1A6428705eDaa517dE`](https://etherscan.io/address/0xfd2d3B9e573DC9949CA92d1A6428705eDaa517dE) | 14 | Protocol-owned contract returned by a pinned Conic contract getter |
| lptoken-a8bde8 | [`0xb822e711951C0cdA5221a70219f32a2FedA8bDe8`](https://etherscan.io/address/0xb822e711951C0cdA5221a70219f32a2FedA8bDe8) | 16 | Protocol-owned contract returned by a pinned Conic contract getter |
| lptoken-a8ce8c | [`0x88f1292718BBB3e265c3C0DC14B1bF4136a8cE8C`](https://etherscan.io/address/0x88f1292718BBB3e265c3C0DC14B1bF4136a8cE8C) | 14 | Protocol-owned contract returned by a pinned Conic contract getter |
| lptoken-d03f2c | [`0x208E23B59F448f7D72470DDd2f29Fb52Abd03F2C`](https://etherscan.io/address/0x208E23B59F448f7D72470DDd2f29Fb52Abd03F2C) | 14 | Protocol-owned contract returned by a pinned Conic contract getter |
| lptoken-de1944 | [`0x472fCC880F01B32C55F1fB55F58f7bD930dE1944`](https://etherscan.io/address/0x472fCC880F01B32C55F1fB55F58f7bD930dE1944) | 14 | Protocol-owned contract returned by a pinned Conic contract getter |
| lptokenstaker-99ca3d | [`0xeC037423A61B634BFc490dcc215236349999ca3d`](https://etherscan.io/address/0xeC037423A61B634BFc490dcc215236349999ca3d) | 30 | Protocol-owned contract returned by a pinned Conic contract getter |
| lptokenstaker-ff0cf9 | [`0xA5241560306298efb9ed80b87427e664FFff0CF9`](https://etherscan.io/address/0xA5241560306298efb9ed80b87427e664FFff0CF9) | 26 | Conic official mainnet deployment map |
| omnipoolhelper-4cf9e1 | [`0x7d32BE9F74da4FA87EED0FbB199C0C22F34cf9E1`](https://etherscan.io/address/0x7d32BE9F74da4FA87EED0FbB199C0C22F34cf9E1) | 1 | Conic official mainnet deployment map |
| rewardmanager-119532 | [`0x15C606C60AfcfaA8e57777d947C40E9204119532`](https://etherscan.io/address/0x15C606C60AfcfaA8e57777d947C40E9204119532) | 29 | Conic official mainnet deployment map |
| rewardmanager-1cd255 | [`0x3213eeA62D349C39Da3989509A0eC5c05B1cD255`](https://etherscan.io/address/0x3213eeA62D349C39Da3989509A0eC5c05B1cD255) | 29 | Protocol-owned contract returned by a pinned Conic contract getter |
| rewardmanager-1df7bb | [`0x49f3D1256E109C48613279B5db7085c6Ac1DF7bB`](https://etherscan.io/address/0x49f3D1256E109C48613279B5db7085c6Ac1DF7bB) | 29 | Protocol-owned contract returned by a pinned Conic contract getter |
| rewardmanager-328347 | [`0xE976F643d4dc08Aa3CeD55b0CA391B1d11328347`](https://etherscan.io/address/0xE976F643d4dc08Aa3CeD55b0CA391B1d11328347) | 30 | Protocol-owned contract returned by a pinned Conic contract getter |
| rewardmanager-4bc98f | [`0x3af45d43896Ed333f4b7098aF90e838eF74bC98f`](https://etherscan.io/address/0x3af45d43896Ed333f4b7098aF90e838eF74bC98f) | 30 | Protocol-owned contract returned by a pinned Conic contract getter |
| rewardmanager-4e8e45 | [`0x968e4Fc45856B4Ec1A48B1c471AfE21ea04e8E45`](https://etherscan.io/address/0x968e4Fc45856B4Ec1A48B1c471AfE21ea04e8E45) | 30 | Protocol-owned contract returned by a pinned Conic contract getter |
| rewardmanager-60f9ad | [`0xBf65FadD5335380A7d5Aa01f1676af22ee60F9Ad`](https://etherscan.io/address/0xBf65FadD5335380A7d5Aa01f1676af22ee60F9Ad) | 29 | Conic official mainnet deployment map |
| rewardmanager-d1c558 | [`0x71e1829c1f45e8a02931A4721719b8cD2FD1C558`](https://etherscan.io/address/0x71e1829c1f45e8a02931A4721719b8cD2FD1C558) | 29 | Conic official mainnet deployment map |
| rewardmanagerv2-66ff02 | [`0x39f15f704c1F4678f7E6359A58a196228266ff02`](https://etherscan.io/address/0x39f15f704c1F4678f7E6359A58a196228266ff02) | 31 | Protocol-owned contract returned by a pinned Conic contract getter |
| rewardmanagerv2-8690b3 | [`0xF59E74Fd4a073520ef8190f11D32D923018690B3`](https://etherscan.io/address/0xF59E74Fd4a073520ef8190f11D32D923018690B3) | 31 | Protocol-owned contract returned by a pinned Conic contract getter |
| rewardmanagerv2-9692f8 | [`0x374cb7d10F84777B4a0d5E21410c1a700C9692F8`](https://etherscan.io/address/0x374cb7d10F84777B4a0d5E21410c1a700C9692F8) | 30 | Protocol-owned contract returned by a pinned Conic contract getter |

## Audit scope

| Report | Initial reviewed revision | Report SHA-256 |
| --- | --- | --- |
| [ChainSecurity](https://conic.finance/media/ChainSecurity-Audit-Report-ConicFinance.pdf) | `a411b13335bc847ab009009a374f03f147e18f28` | `c52a578ffd8acf41343f0f0c91e494af5b14be054d0668af3273191d34fff4c4` |
| [MixBytes](https://conic.finance/media/MixBytes-Audit-Report-ConicFinance.pdf) | `7a66d26ef84f93059a811a189655e17c11d95f5c` | `c267cf163668f0476a7229f583eef566c06d45b1cd09c9597bdecd83105a38a9` |
| [PeckShield](https://conic.finance/media/PeckShield-Audit-Report-ConicFinance.pdf) | `6314eed (short revision from the report)` | `acdc29a713811290cb64661ce8848653909fbd04aaae38fcd94388d484022331` |

ChainSecurity’s initial version is documented on PDF page 6 and the scope list on page 5. MixBytes identifies the initial audit commit on PDF page 9 and the file list on pages 9–11. Subsequent update and remediation references do not receive reviewed credit. The V2 reports apply to their later code generation. Earlier deployments are linked where defining source identity can be established. The [legacy comparison exhibit](legacy-v2-scope-comparisons.json) records the differing V1 files against the later V2 review separately.

PeckShield identifies review revision `6314eed` on PDF page 4 and a fixes revision on page 5. All 23 digests in the original audit file table match the [public source snapshot](https://github.com/ConicFinance/protocol-v1/tree/ab6ca5dd70596e2dfa3bf06f143d099afe279bfa). Those comparisons are recorded independently in [peckshield-source-digests.json](peckshield-source-digests.json). The original full review revision remains unresolved. For scope tied solely to that report, the status follows the POA commit-identity requirement and the binding notes distinguish exact file matches, normalized matches, and differences.

| Audit status | Callable entries |
| --- | ---: |
| Audited, same code | 38 |
| Audited earlier version, code changed | 745 |
| Audit found, code not confirmed | 353 |
| No report found yet | 667 |
