# 208-fraxlend Ethereum deployment review

[DefiLlama adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/d519d9368b1af62486988346fe7754835d671149/projects/fraxlend/index.js) at Ethereum block 26,392,435. Deployment reconciliation, report scope, four status checks and independent review are open.

The [inventory](inventory.json) includes the registry and all 71 addresses returned by its pinned `getAllPairAddresses()` call. The [adapter helper](https://github.com/DefiLlama/DefiLlama-Adapters/blob/d519d9368b1af62486988346fe7754835d671149/projects/helper/fraxlend.js) identifies the enumeration method. Tenderly returned code for all 72. Other deployments and dependencies need reconciliation. Signature counts include each address's own ABI and repeat shared signatures across deployments.

The [Trail of Bits review](https://github.com/trailofbits/publications/blob/master/reviews/2022-10-fraxfinance-fraxlend-fraxferry-securityreview.pdf) has SHA-256 `91814b71c1fd99efe1337704b6ce9ecf8d578ad7b62b57e256c98f652971f8ab`. PDF page 10 names “https://github.com/FraxFinance/fraxlend-dev” and version `2a35898ed1c303f4f878e94b61d80fcd50a3190d`. GitHub returned 404 for that revision and 422 for the same hash in FraxFinance/fraxlend. File-level scope, deployed-code comparison and second-provider confirmation remain open.
