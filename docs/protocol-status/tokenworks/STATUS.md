# TokenWorks NFT Strategy on Ethereum

The TokenWorks site links the NFT Strategy product. DefiLlama's Ethereum adapter identifies its NFT Strategy factory. At catalog block 26,392,435, two Ethereum providers agree on the factory runtime and reproduce the exact Sourcify match.

[TokenWorks](https://www.token.works/) · [NFT Strategy product](https://www.nftstrategy.fun/) · [Factory registry](https://github.com/DefiLlama/DefiLlama-Adapters/blob/50ad31694eb19ff606dbc278b99d22b8e3abca7b/projects/tokenworks/index.js) · [Pinned runtime evidence](../../../drafts/tokenworks/runtime-verification.json)

The draft has a verified factory root. The December 18 incident record and the underlying review scope remain open.


## Official FWOGSTR address and compiler source

For the separate December 5 incident, TokenWorks’ official strategy table links FWOGSTR to `0xa27a2c21a9d468634107b38d9fffb42ad09b204f`. Two Ethereum archive providers agree on the proxy runtime and its EIP-1967 implementation address at block 26,392,435. Both implementation runtime hashes match the exact Sourcify record for `src/strategies/NFTStrategy.sol:NFTStrategy`. The verified ABI contains 58 callable entries. The implementation source takes precedence over the token symbol for contract naming. The reviewed-code revision and function status checks are still open.

[Official strategy table](https://www.nftstrategy.fun/docs/the-ten) · [Pinned proxy runtime](../../../drafts/tokenworks/fwog-pinned-runtime.json) · [Pinned implementation route](../../../drafts/tokenworks/fwog-pinned-route.json) · [Compiler source and ABI inventory](../../../drafts/tokenworks/fwog-compiler-index.json)

## Official FWOG strategy listings

The strategy product's registry lists two similarly named recursive Ethereum strategies, `FWOGSTR` and `FWOGSSTR`. They are distinct deployed proxies. Two archive providers agree that both point to `0xd9e9f443f653bd72e44a87ea6cb27b9721465481` at the catalog block and at the first and last blocks of the reported December 18 incident date. All three implementation runtime reads match the exact Sourcify record for `RecursiveStrategy`. The earlier factory's indexed launches do not include either recursive strategy. DefiLlama identifies the December 18 strategy only by the `FwogStr` label. The official December 5 table and the current registry use that symbol for different addresses. The December 18 incident address and reviewed-source evidence for `RecursiveStrategy` remain open.

[Official strategy registry](https://www.nftstrategy.fun) · [Registry, proxy routes, and runtime receipt](../../../drafts/tokenworks/fwog-strategy-deployment.json) · [DefiLlama incident list](https://api.llama.fi/hacks)

## Official Ten deployment inventory

Both Ethereum archive providers agree on the runtime and EIP-1967 slot for each of the ten strategies listed by TokenWorks. Seven are direct contracts. Three, FWOGSTR, CHMPSTR and STREET, use distinct EIP-1967 implementations. Every direct runtime and each of the three implementation runtimes matches its Sourcify source record. Their ABIs contain 467 callable entries across those ten strategy logic addresses. The three proxy shells are recorded separately and still need source binding.

This is the official Ten list. The separate recursive strategies observed on December 18 remain in their own evidence receipt. The defining-source audit checks and complete Explorer build for the expanded inventory are still open.

[Official TokenWorks strategy list](https://www.nftstrategy.fun/docs/the-ten) · [Pinned Ten inventory and implementation sources](../../../drafts/tokenworks/official-ten-pinned-inventory.json)

The three proxy shells in the official Ten list have no individual source record in Sourcify or Routescan. Routescan also returns no individual source for the FWOGSTR recursive proxy. FWOGSTR and STREET from the Ten share a byte-identical shell, while CHMPSTR uses a different runtime. The verified implementation records and pinned routes are unaffected by the proxy-shell source gap.

[Proxy source fallback results](../../../drafts/tokenworks/proxy-source-fallback.json)

## Compiler and proxy template verification

The checksum-pinned compiler reproduces 524 callable ABI entries across the ten official strategy logic contracts and the shared RecursiveStrategy implementation. For the five pinned proxies, the runtime prefix matches Solady's named ERC-1967 clone template in both verified implementation source bundles. The rest of each runtime is appended immutable data. This identifies the shell template in addition to the pinned implementation route.

Two published Solady reports reference `LibClone.sol`. The resolved report revisions differ from both TokenWorks bundles after comment and whitespace normalization. The original report digests and reviewed source paths are recorded for both comparisons. These are dependency-review leads. The defining-source version rulings, strategy-specific report coverage, and full Explorer release checks remain open.

[Logic compiler verification](../../../drafts/tokenworks/expanded-logic-compiler-verification.json) · [Proxy template receipt](../../../drafts/tokenworks/proxy-template-check.json) · [Solady report receipts](../../../drafts/tokenworks/solady-report-search.json)
