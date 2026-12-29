# Convex Ethereum virtual balance reward pools

The [official Convex platform deployment registry](https://github.com/convex-eth/platform/blob/4f22038387ca4ce014dec3d7f5781a8e28051c13/contracts/contracts.json) identifies the RewardFactory at `0xedccb35798fae4925718a43cc608ae136208aa8d`. Its [verified source](https://github.com/convex-eth/platform/blob/4f22038387ca4ce014dec3d7f5781a8e28051c13/contracts/contracts/RewardFactory.sol#L79-L96) creates BaseRewardPool and VirtualBalanceRewardPool deployments.

At block 26,392,435, both providers agreed on the RewardFactory nonce of 1,175 and the bytecode at all 1,174 factory-derived addresses. The 597 BaseRewardPool addresses exactly match the already-covered Booster pool registry. The 577 other addresses match the verified VirtualBalanceRewardPool runtime at `0xb7ba9d3fa086827dacb5c3fbe2a654430abb6fb8`. Current stash registries identify 575 of these pools. Factory enumeration adds historical addresses `0x7091dbb7fcba54569ef1387ac89eb2a5c9f6d2ea` and `0x191f455cc8acdd579f4e6956fc7007c9668c2289`. Neither appears in the current stash token registers. The catalog holds distinct addresses and shared callable definitions.

The [MixBytes audit](https://raw.githubusercontent.com/convex-eth/platform/4f22038387ca4ce014dec3d7f5781a8e28051c13/audit/Convex%20Platform%20Security%20Audit%20Report.pdf) lists `VirtualBalanceRewardPool.sol` on physical page 7 and identifies reviewed revisions `754d9e700693246275b613e895b4044b63ce9ed5` and `0c61de7461124d9124384574e1017e55c01607bf`. Three callable definitions from VirtualBalanceWrapper match the reviewed defining contract body. The 22 callables defined in VirtualBalanceRewardPool belong to a deployed body that differs from both reviewed revisions.

| Verified status | Callable entries |
| --- | ---: |
| Audited, same code | 3 |
| Audited earlier version, code changed | 22 |
| Audit found, code not confirmed | 0 |
| No report found yet | 0 |

Independent review replayed the entire factory address sequence and matched the sample source, both audit revisions, and both historical runtimes. All four status gates passed, and the production export matched all 145,623 prior callable-row digests. Existing wrapper-census references to these reward addresses are route records. The pre-existing contract and callable IDs have no overlap with the new reward pool class.
