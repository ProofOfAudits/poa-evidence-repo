# Mountain Protocol USDM and wUSDM on Ethereum

The [issuer’s Ethereum token registry](https://docs.mountainprotocol.com/legacy-docs/usdm-token.md) names the USDM and wUSDM proxies. The snapshot at block 26,392,435 covers six deployed contracts. Two providers agreed on all 24 snapshot queries.

| Deployment | Ethereum address |
| --- | --- |
| USDM proxy | `0x59D9356E565Ab3A36dD77763Fc0d87fEaf85508C` |
| USDM implementation | `0x7f2f92C4dbDa28d8CD7d046e005F65C0540F331e` |
| wUSDM proxy | `0x57F5E098CaD7A3D1Eed53991D4d66C45C9AF7812` |
| wUSDM implementation | `0x616B7f7D7FAAF87beaA35c5759425cCCf4c9DB0c` |
| Original wUSDM implementation | `0x6CB6107f84c7559707AF026C9ED83cfc5DCb72E9` |
| USDM CCIP pool | `0x4109f7E577596432458F8D4DC2E78637428D5614` |

Both proxy implementation slots were read directly. The two providers also agreed on the original wUSDM implementation at proxy creation block 18,293,692. The [Chainlink directory](https://docs.chain.link/ccip/directory/mainnet/token/USDM) identifies the USDM-specific CCIP pool. Its pinned `getToken()` points to USDM, which grants that pool its minter and burner roles. Shared CCIP infrastructure, the Safe authorities and Uniswap liquidity contracts are separate systems.

The [OpenZeppelin reports](https://github.com/mountainprotocol/audits/tree/a024026945c8fac46c40073439c8c830ae49c329) identify the reviewed USDM revision `d548aa6f037d9c7ed653a8004f83949b70133c7a` and wUSDM revision `97f99eeeb8f94540b8a33ffd69026234398a2a8e`. The final fix revisions are retained in the evidence separately. The three deployed implementation defining files differ from their respective reviewed revisions.

| Status | Callable entries |
| --- | ---: |
| Audited, same code | 0 |
| Audited earlier version, code changed | 54 |
| Audit found, code not confirmed | 0 |
| No report found yet | 119 |

The four checkers returned zero failures and zero unavailable results. The production export preserved all 145,163 callable entries in the preceding release.
