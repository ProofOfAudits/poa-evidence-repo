# Five Ethereum deployment and audit evidence builds

Ethereum block **26,392,435** is the common snapshot. The catalog covers **180 Ethereum addresses** through **44 compiled representatives**. The [overlap receipt](deployment-overlap.json) records the catalog and open pull request revisions checked for these addresses.

## Deployment scope

- **Opyn Squeeth Core and Crab.** The deployment files and frontend registry identify the core controller, oracle, tokens, helpers, original and second Crab strategies, migration, netting and timelock. Compiler link settings resolve the additional deployed libraries. The associated Uniswap pools, router and WETH are external integrations. The separately documented Zen Bull suite is outside this scope. [Official deployment artifacts](https://github.com/opynfinance/squeeth-monorepo/tree/10e70837705a1fffbb543ecc825e337c373dc498/packages/hardhat/deployments/mainnet) · [Official Ethereum frontend addresses](https://github.com/opynfinance/squeeth-monorepo/blob/10e70837705a1fffbb543ecc825e337c373dc498/packages/frontend/src/constants/address.ts)
- **Caviar V1.** This build covers the official Ethereum factory, both routers and the original and current NFT filter oracles. At the pinned block, the factory's 69 recorded creation keys resolve to 69 pairs; each pair exposes one distinct LP token. Each source-backed representative matches the other 68 runtimes in its class outside the compiler-declared immutable ranges. The two classes each have 69 distinct raw runtimes. Dual-provider receipts preserve every raw runtime, factory lookup, LP token getter and zero implementation slot. [Official deployment transactions](https://github.com/outdoteth/caviar/tree/05260c7b63e08e1428e685bd2f5fcb0f6f9616e0/broadcast) · [Factory event census](factory-create-events.json)
- **Zircuit Staking.** The Ethereum liquidity hub documentation identifies the standalone ZtakingPool. The Ethereum pool is the scope of this deployment. Separate migration and launch pool audit materials apply to their stated targets. [Official staking address](https://docs.zircuit.com/build/liquidity-hub.md)
- **Balmy DCA V2 Hub.** The deployment covers the current Ethereum hub, permission manager, descriptor, timelock, transformer oracle, aggregator, transformer registry, three active oracle adapters, Static Oracle and three active registered asset transformers. The pinned role getter confirms the timelock and the registry getter maps all 17 observed dependents to the three transformer contracts. The shared Safe and superseded original hub oracle and descriptor are recorded in the census. [Hub deployment definition](https://github.com/balmy-protocol/dca-v2-core/blob/49b32dd6ed203696b0ef3337bc4abfc7f5f717f1/deploy/003_hub.ts) · [Static Oracle registry](https://github.com/Balmy-protocol/uniswap-v3-oracle#deployment-registry)
- **Muffin.** The official Ethereum registry names MuffinHub, Manager and Lens. The hub holds the pool state for all pools. The paired getters link the Manager and Lens back to that hub. [Official Ethereum deployment addresses](https://docs.muffin.fi/developers/smart-contracts.md#addresses)

## Callable status checks

| Deployment | Same code | Earlier version | Code unconfirmed | No scoped public report | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Opyn Squeeth Core and Crab | 3 | 180 | 3 | 159 | 345 |
| Caviar V1 | 2 | 58 | 0 | 35 | 95 |
| Zircuit Staking | 4 | 2 | 15 | 1 | 22 |
| Balmy DCA V2 Hub | 112 | 73 | 0 | 144 | 329 |
| Muffin | 13 | 59 | 0 | 14 | 86 |

The [four check results](callable-status-checks.json) cover all 877 entries with zero unchecked. The ledger retains each report's source URL, recorded hash, scope quote and reviewed reference. Three Opyn library callables have a named scope but the file is absent from the public reviewed tree. The Zircuit report names a reviewed revision in a private repository. For Balmy, the verified TimelockController source predates the scoped OpenZeppelin 4.9 version, and the pinned Multicall defining code is unchanged in the cited diff-only 5.0 phase. [Timelock source ancestry](balmy-timelock-source.json) · [Report metadata](held-reports.json)
