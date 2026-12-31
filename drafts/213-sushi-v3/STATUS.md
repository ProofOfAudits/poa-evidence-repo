# SushiSwap V3 on Ethereum

[DefiLlama's SushiSwap V3 adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/master/projects/sushiswap-v3/index.js) points to the same Ethereum factory as the [pinned Sushi core deployment artifact](https://github.com/sushiswap/v3-core/blob/21dfbed6b5e343559a14a7825e3d2f3be2611d8a/deployments/ethereum/UniswapV3Factory.json). The [pinned periphery registry](https://github.com/sushiswap/v3-periphery/tree/5c4e99c9af11adcc03e0255a15d378d432b74ec0/deployments/ethereum) identifies seven more addresses.

The [factory inventory](factory-inventory.json) covers **968 pools** at Ethereum block 26,392,435. Two providers agree on nonce 969. Historical nonce deltas identified three blocks where the log indexer omitted a pool. Exact-block logs on two providers recovered all three. The two providers also agreed on the transaction receipt that resolved a malformed duplicate indexer row.

The GitHub deployment's compiler input reproduces the factory artifact and exposes **26 pool callables** with compiler declarations in [the source receipt](pool-callables.json). Runtime comparisons must bind the common ABI to each deployed address before those functions receive statuses.

The [Trail of Bits and ABDK reports](report-source-comparisons.json) identify Uniswap V3 work. The factory, pool deployer and NoDelegateCall files match the Trail of Bits reviewed GitHub revision after normalization. The Sushi pool file differs by 82 normalized statements from that revision. The report comparison needs to be tied to the callable bodies and periphery sources before publication.
