# Pendle RouterStatic facet coverage

At Ethereum block 26,392,435, both dRPC and Blast returned the same facet address, `0xe09bb140785bc223b70b01e13278b7d06dcf57a9`, for 17 selectors on RouterStatic at `0x263833d47ea3fa4a30f269323aba6a107f9eb14c`. This facet has deployed code and is absent from the released contract inventory. Its runtime hash and all 28 selector observations for the reviewed Pendle facet ABIs are recorded in this draft. The other 11 selectors map to facets already cataloged.

The published catalog uses the [official deployment manifest at an immutable revision](https://github.com/pendle-finance/pendle-core-v2-public/blob/82e69f0b2279c85f250a87cb0fe16a2b432ebb72/deployments/1-core.json). Sourcify does not provide the new facet's source and Etherscan does not show a verified build for it. Obtain a verified source build and full callable inventory before linking its functions to report scope and releasing any catalog change.
