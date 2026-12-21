# GalaConnect Bridge on Ethereum

DefiLlama's Ethereum registry identifies the GalaConnect bridge proxy. Two Ethereum providers agree on the proxy runtime, its EIP-1967 implementation address, and the implementation runtime at catalog block 26,392,435. Both deployed runtimes match the verified source records. The catalog block's implementation differs from the implementation named by the source registry's current proxy metadata, so the draft records the pinned route.

[DefiLlama bridge registry](https://github.com/DefiLlama/DefiLlama-Adapters/blob/749acaf7433af6b290d559f97d6d2c223e3872ba/projects/gala-bridge/index.js) · [Pinned route and runtime evidence](../../../drafts/gala-bridge/runtime-verification.json)

Official Ethereum deployment inventory, incident-era deployment linkage, audit evidence for the bridged implementation, and function-status checks are pending. The published GalaChain SDK and application reports are separate evidence leads.

[Published Gala security reviews](https://hashlock.com/audits/gala)


## Historical Ethereum implementation routes

Both archive providers reproduce six proxy upgrade logs through the catalog block. Five Bridge implementation addresses were active at the end of their recorded upgrade blocks. The sixth log identifies an initializer superseded within the same transaction and is recorded separately. Sourcify has compiler and ABI records for all six addresses. The verified Bridge ABI counts are 33, 33, 34, 37, and 37 callable entries. The later implementation reported by the source registry is outside this pinned snapshot.

[Upgrade event and end-of-block slot verification](../../../drafts/gala-bridge/verified-upgrade-history.json) · [Historical compiler and ABI records](../../../drafts/gala-bridge/historical-source-index.json)

Hashlock’s published smart-contract audit identifies `GalaChain/sdk` and initial commit `eb6050f7d8ecdbf9b6b96ebc90216d0eb8068185`. The report separately identifies its fix-review commit. The audit scope establishes coverage for the SDK repository. Evidence tying it to an Ethereum Solidity Bridge implementation remains open.

[Hashlock scope search](../../../drafts/gala-bridge/report-scope-search.json)

## December 18 deployment snapshot

Two Ethereum archive providers return the same proxy runtime and EIP-1967 implementation address at the first and last Ethereum blocks of December 18 UTC, the date attributed to the bridge incident. The implementation is `0x137d4247fe6dda542ded9e1eb617726a90f2d975`, and its runtime hash matches Sourcify's exact-match `Bridge` source record. A search over the day's blocks returned no `Upgraded` event for this proxy. The November catalog snapshot points to a different implementation. The official incident address and a report scoped to the December implementation remain open.

[December 18 deployment receipt](../../../drafts/gala-bridge/december-18-deployment.json) · [DefiLlama incident list](https://api.llama.fi/hacks)

## Official Ethereum bridge configuration

The public Gala account application configures the same proxy as its `ethereumBridgeAddress`. The source asset contains one Ethereum bridge address under that key. This confirms the project-side deployment reference for the proxy observed in November and December. The proxy's December implementation and the one at the November catalog block were different. Hashlock's published GalaChain SDK review still does not establish scope for the Ethereum Bridge code.

[Official Gala application](https://gala.com/account) · [Deployment config receipt](../../../drafts/gala-bridge/official-app-deployment.json) · [December implementation receipt](../../../drafts/gala-bridge/december-18-deployment.json)

## Ethereum Bridge release checks

The published Gala application identifies the single Ethereum bridge proxy included here. Its pinned November implementation is also included. The route and compiler receipts cover both addresses. The December implementation history is kept as separate evidence. The package source comparison covers the OpenZeppelin definitions inherited by the deployed contracts.

The full catalog verifier and four audit-status checks passed for 39 callable entries with zero unchecked. All 39 are labeled `No report found yet` after checking four Hashlock publisher reports and three OpenZeppelin audit documents against their defining files. The existing 171 catalog entries are preserved.

[Function status checks](audit-status-checks.json) · [Report search](../../../drafts/gala-bridge/function-audit-search.json) · [Package source comparison](../../../drafts/gala-bridge/openzeppelin-source-comparison.json)
