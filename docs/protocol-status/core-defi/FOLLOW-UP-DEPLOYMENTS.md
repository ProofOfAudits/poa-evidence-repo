# Thirty additional Ethereum deployments

This batch adds 885 callable entries across the same five protocols. At Ethereum block 26,392,435, dRPC and Tenderly agreed on all 284 reads in the five updated catalog snapshots. Both providers confirmed the same runtimes and routes for 51 addresses at block 26,662,395. Shared implementations are counted once. [Live addresses and runtime hashes](remaining-deployments-live.json) · [Function inventory](functions.csv)

| Protocol | Added registry deployments | New entries |
| --- | --- | ---: |
| CAP | Oracle, Access Control, Delegation, Fee Auction, Fee Receiver, Symbiotic Network, Network Middleware, Agent Manager | 123 |
| 3Jane | Helper, ProtocolConfig, CreditLine, MarkdownController, InsuranceFund, JANE, RewardsDistributor, USD3l | 155 |
| CIAN Yield Layer | ezETH, wBETH, USCC/USDC vaults | 249 |
| stake.link | LINK OperatorVCS, CommunityVCS, WithdrawalPool, FundFlowController, SDLPool, POL StakingPool, ESP StakingPool | 286 |
| Vesper | vaCBETH, vamsETH, vamsUSD, vaRETH | 72 |
| **Total** | **30 deployments** | **885** |

USD3l forwards the same 54 selectors as sUSD3 to the existing Yearn implementation. The two providers confirmed its strategy getter and the runtime at the pinned block. [Yearn selectors by vault](3jane-yearn-selectors.csv)

## Audit status across the five protocols

| Scope | Same code | Earlier version | Code not confirmed | No report found yet | Entries |
| --- | ---: | ---: | ---: | ---: | ---: |
| CAP | 41 | 183 | 51 | 9 | 284 |
| 3Jane | 60 | 241 | 25 | 0 | 326 |
| CIAN Yield Layer | 0 | 7 | 561 | 0 | 568 |
| stake.link | 25 | 171 | 124 | 77 | 397 |
| Vesper | 0 | 56 | 205 | 40 | 301 |
| **Total** | **126** | **658** | **966** | **126** | **1,876** |
| New entries | 61 | 362 | 392 | 70 | 885 |

- CAP maps six named infrastructure implementations to Sherlock’s initial reviewed revision. Fee Receiver and Symbiotic Agent Manager defining functions without a matching report remain in the search records. [CAP audit archive](https://github.com/cap-labs-dev/cap-audits)
- 3Jane’s older Sherlock source is preliminary. The Guardian LCC report’s scope table names NotificationVault.sol, and the deployed file differs from the main reviewed revision. [3Jane audit archive](https://github.com/3jane-protocol/audits/tree/1a852c43fb6047a71fc772b23a09152dce9c5618)
- CIAN’s verified vault sources are documented separately from the audit scope. The Ackee review identifies non-strategy contracts and states a revision whose reviewed code could not be retrieved. The USCC proxy’s OpenZeppelin file was compared separately. [Ackee report](https://github.com/Ackee-Blockchain/public-audit-reports/blob/master/2025/ackee-blockchain-cian-yield-layer-report.pdf)
- Trust Security names WithdrawalPool and FundFlowController. Git confirms that both full files were added between the cited base and reviewed revisions. WithdrawalPool matches after normalization. FundFlowController differs. Halborn lists the later deployed implementation addresses and records remediation commits, leaving the original reviewed Git revision unresolved. [stake.link audit archive](https://github.com/stakedotlink/contracts/tree/fea9c3db03524dd1777db1ef9ec6e0e718058a8d/audits)
- CertiK’s preliminary review lists Vesper’s PoolERC20.sol, PoolERC20Permit.sol and Pausable.sol. The three source hashes match the public mirror at the named revision. The deployed definitions differ. This corrects 42 previously catalogued Vesper entries from No report found yet to Earlier version. The same CertiK source table supports historical comparisons for VPool.sol, PoolStorage.sol and VETH.sol. Their code remains unconfirmed against the later Coinspect reports because the source-table hash conflicts or the reviewed revision is unavailable. [CertiK report](https://github.com/vesperfi/doc/blob/f05ea7605f295ed179a2ff12b04f2f7d159eeba8/audit/v3%2B/PRE-Bloq_%20Vesper%20Pools%20V3-2021-06-26-certik.pdf) · [Reviewed source mirror](https://github.com/vesperfi/vesper-pools/tree/dee2925c284f90ddc63df55d1fece236db094d5a/contracts)

All four status checkers passed with zero failures or unavailable entries. Of the 991 prior entries in the draft, the 42 cited Vesper statuses changed and the other 949 rows are identical. The repository verifier passed for 100 builds and 101,928 total callable entries. [Checker patch](follow-up-checker-registration.patch)

The [3Jane LCC intake](3JANE-LCC.md) follows this batch. The implementation CSV tracks the current backlog. The official address census also includes direct deployments and addresses whose source has yet to be matched. [Current deployment census](deployment-census.csv) · [Implementation source coverage](implementation-source-coverage.csv)

## OpenZeppelin phase check for stake.link proxy fallbacks

The FundFlowController, WithdrawalPool and POL StakingPool proxy fallbacks use the same deployed OpenZeppelin
`Proxy.sol`. The Contracts 5.0 audit names that file in Phase 2 on page 7 at `8fff875589443c607ac4ef2d201a6d8bec5a43c8`.
The normalized deployed file differs at that revision. Phase 4 and Phase 5 list other files. Their copies of
`Proxy.sol` match the deployment, which caused three false positives in the earlier-version checker.

The [checker registration](stake-link-library-phase.patch) applies the existing library-scope phase rule to
stake.link. All three fallbacks passed a replay of the earlier-version check with Phase 2 as the only applicable
reviewed revision. The source bindings, statuses and catalog rows are identical to the preceding revision.
