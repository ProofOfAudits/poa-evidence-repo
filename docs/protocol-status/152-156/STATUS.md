# Five Ethereum protocol builds

Deployments were checked on dRPC and Tenderly at Ethereum block **26,392,435**. The 21 compiled representatives cover 495 unique deployed addresses. The callable inventory has 533 callable entries. The overlap receipt records the exact catalog and open pull request commits compared and shows zero overlaps.

## Deployment scope

- **Metronome V1 issuance and converter.** The registry identifies Auctions, Proceeds, AutonomousConverter and METToken. The pinned converter getter also identifies its SmartToken. The later MET 1.0 sunset address belongs to the separate migration documented by Metronome. [Address registry](https://github.com/autonomoussoftware/metronome/blob/02a3bc45f54efa2b5e15fd9666647acc7742f084/README.md#ethereum-contract-addresses) · [Migration announcement](https://metronomedao.medium.com/metronome-whats-next-4bdd8aa7dfca)
- **Revert Compoundor V1.** The Ethereum address book identifies the V1 contract. Its protocol-defined source is included. Uniswap contracts and WETH provide external services. The separately documented Auto-Compound product is outside this inventory. [Revert address registry](https://docs.revert.finance/revert/resources/contract-addresses#compoundor-v1-deprecated)
- **Hakka BlackHoleSwap.** The Ethereum address book identifies the BlackHoleSwap deployment. The scope covers that product on Ethereum. Compound supplies its external integration. [Hakka Ethereum address book](https://hakkafinance.gitbook.io/hakka-wiki/address-books/ethereum)
- **Saffron Fixed Income Vaults.** The project deployment disclosure and DeFiLlama adapter identify the factory. Two-provider calls enumerate 98 vaults, 94 limited-range adapters, seven full-range adapters and 279 initialized bearer tokens. Five vaults returned uninitialized bearer-token addresses. The 478 instances have exact runtime equality within four classes. The factory and one representative per class have separately compiled source, and every member has dual-provider runtime and zero implementation-slot evidence. [Saffron contract docs](https://docs.saffron.finance/saffron-vaults/smart-contracts) · [Project disclosure](https://app.blockworks.com/projects/saffron-finance/disclosures) · [DeFiLlama adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/74ff10631ccdb508f84f2e87dd9113a96ae3bfee/projects/saffron-v2/index.js)
- **Clipper pools, farming and SAIL.** The Ethereum list identifies the Caravel pool, farm, helper, SAIL and veSAIL. The DeFiLlama adapter also identifies the earlier Ethereum pool. Its pinned getters resolve the deposit, escape and exchange interface contracts. WETH and the Chainlink price feed are external integrations. [Clipper address registry](https://docs.clipper.exchange/disclaimers-and-technical/smart-contracts) · [Historical pool in the adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/0e9f1bec977cbc653373accf0189382f91bf8082/projects/clipper/index.js)

The [deployment census](census.json) lists included and excluded addresses and related pinned observations. The [Saffron factory closure](saffron-closure.json), [Clipper legacy pool reads](clipper-dependent-reads.json) and [overlap receipt](overlap-final.json) preserve the underlying observations.

## Callable statuses

| Deployment | Same code | Earlier version | Reviewed source unavailable | No scoped public report | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Metronome V1 issuance and converter | 78 | 0 | 5 | 53 | 136 |
| Revert Compoundor V1 | 22 | 0 | 0 | 4 | 26 |
| Hakka BlackHoleSwap | 0 | 0 | 19 | 9 | 28 |
| Saffron Fixed Income Vaults | 0 | 0 | 106 | 15 | 121 |
| Clipper pools, farming and SAIL | 15 | 5 | 0 | 202 | 222 |

All four [status checks](status-checks.json) passed with zero failures, unavailable checks or unchecked callable entries. The evidence binds each claim to the defining source, scope quotation and reviewed revision when identifiable. The named Coinspect report for Metronome Proceeds provides no reviewed revision. The Hakka and Saffron reports name reviewed source that could not be fetched publicly. The Clipper bindings separate its own SAIL review from inherited OpenZeppelin comparisons and avoid applying RFQ scope by product name alone.

The Saffron receipts include the [raw factory indices and results](saffron-factory-enumeration.json) and the [two-provider implementation slots for the four runtime representatives](saffron-representative-slots.json).
