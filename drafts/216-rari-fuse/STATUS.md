# #216 Rari Fuse on Ethereum

Ethereum block 26,392,435. The [official Ethereum deployment list](https://github.com/Rari-Capital/fuse-contracts/blob/3513b139568a1f406486eece9731f21108097c32/DEPLOYED.md) identifies the Fuse pool directory, core and oracle contracts. The [DefiLlama Rari adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/d519d9368b1af62486988346fe7754835d671149/projects/rari/index.js) lists Fuse alongside separate Rari products. This draft scopes the Fuse product.

Open checks include directory and market enumeration, dependencies and historical deployments, source provenance, report scope, all four status checks, and independent review.

## Pinned inventory

Tenderly and Alchemy agreed on all 205 records from the official directory's `getAllPools()` and all 205 `getAllMarkets()` results, including pools that the TVL adapter's public-only filter omits. The [address inventory](pinned-inventory.json) has 1,058 deployed addresses after adding 11 implementation targets. The count includes external references in the official deployment document that still need scope reconciliation. The matching block hash was `0xb91f33be3eab6abc885f2ef8adfb404f72a328fb053c4a68180b635415222a54`.

The [runtime groups](source-groups.json) match verified Sourcify artifacts to pinned runtime bytes for 1,028 addresses. Both providers agreed on 1,001 calls to the pool and market [implementation getters](proxy-routes.json). An ABI was matched for 983 of those targets. The other 18 routes reach an implementation whose verified source lookup remains unresolved. Exact runtime matches let the draft reuse an artifact across deployments with identical code.

The union of each address's own and resolved implementation ABIs contains 63,955 named function entries. This count does not establish that each selector reaches the quoted defining file. Selector routing, source spans, role-dependent callable entries, and other dependencies still need reconciliation.

The DefiLlama adapter's audit link is titled [Rari Capital Audit, December 2020](https://www.notion.so/Rari-Capital-Audit-Quantstamp-December-2020-24a1d1df94894d6881ee190686f47bc7). Fuse file-level scope and an exact reviewed revision have yet to be established from that link or the official deployment repository. The draft carries no release status assignments.
