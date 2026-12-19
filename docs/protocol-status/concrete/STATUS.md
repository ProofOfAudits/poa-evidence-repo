# Concrete Ethereum vault coverage

The follow-up covers 42 of the 45 Ethereum vault addresses in Concrete's positive-TVL API response. It includes 55 catalog entries and 1,268 ABI callable entries. Six legacy ERC-1167 vaults now point to their verified V1 template. ctBTCcx_Test shares a verified vault proxy runtime and has its own verified implementation route. The 1,183 previous callable statuses were reproduced unchanged.

The deployment list comes from the [Concrete vault API](https://apy.api.concrete.xyz/v1/vault:tvl/all) and the [official Ethereum deployment list](https://github.com/Blueprint-Finance/concrete-earn-v2-bug-bounty/blob/36a5408a3ed1e14a2fcd5e823eb7ca3d14760c2e/README.md#ethereum-mainnet-chain-id-1). PublicNode and Blast agreed on all 185 pinned reads at Ethereum block 26,667,322, including 67 runtime hashes, 36 EIP-1967 implementation slots and the six canonical clone routes.

The V1 template has six active linked libraries. Each linked address was matched to its deployed source and the matching library file in the verified template compilation. The template's unused compiler settings and library self-addresses are excluded from the active-link metadata. Zellic's V1 report names the template file and the library scope at assessed revision `c68890cea19b88b3360f306d1f5a37ebb7679f64`. The reviewed revision remains unavailable for source comparison. The V2 Halborn short revisions and OpenZeppelin Phase 2 bindings remain in the release.

| Audit status | Rows passing |
| --- | ---: |
| Same code | 0 |
| Earlier version | 30 |
| Code not confirmed | 758 |
| No report found | 480 |

All four status checkers reported zero failures and zero unavailable rows. Independent Codex review approved the runtime, routes, audit scope and release boundary. The prior build and its original block capture remain available.

Three listed vaults remain open. ctUSDCyield and sEIGEN route through the same immutable beacon. The beacon and proxy-source verification gates remain open. ctDeltaWeETH has a verified proxy runtime class and implementation source, and its live implementation links AsyncVaultHelperLib at `0xb958f61803806b12fda05f197ae65274b48369d4`, whose source remains below the verification threshold. Factory and timelock proxy surfaces and AllocateModule remain outside this release.
