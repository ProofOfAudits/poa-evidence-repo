# Ethereum protocols 96–100

The candidates below come from DefiLlama's Ethereum TVL listing. Their slots follow the open batch for 91–95. The reference catalog uses Ethereum block 26,392,435.

| Slot | Candidate | Ethereum TVL at selection | Deployment and audit references |
|---|---|---:|---|
| 96 | Coinbase Wrapped Staked ETH (cbETH) | $283.49M | [Coinbase white paper](https://www.coinbase.com/cbeth/whitepaper) and [OpenZeppelin review](https://www.openzeppelin.com/news/coinbase-liquid-staking-token-audit) |
| 97 | stake.link LINK Staking | $52.41M | [Mainnet deployment registry](https://github.com/stakedotlink/contracts/blob/fea9c3db03524dd1777db1ef9ec6e0e718058a8d/deployments/mainnet.json) and [reports](https://docs.stake.link/guides/security-and-audits/) |
| 98 | Saturn USDat | $104.41M | [Token deployment and reports](https://github.com/saturn-organization/saturn-dollar/tree/d66431da702f9ef54d548a74e98544c275c48f03) |
| 99 | Circle Gateway | $63.72M | [Circle deployment list](https://developers.circle.com/gateway/references/contract-addresses) and [ChainSecurity report](https://www.chainsecurity.com/reports/Circle/ChainSecurity_Circle_CircleGateway_Audit.pdf) |
| 100 | Flux Finance | $43.27M | [Flux address list](https://docs.fluxfinance.com/addresses) and [Code4rena report](https://code4rena.com/reports/2023-01-ondo) |

Saturn's TVL is the DefiLlama figure for the broader Saturn product. The scope here starts with the USDat token deployment. Address reconciliation, compiler inventory, audit bindings and status checks are in progress.

## Draft inventory

The [address inventory](../../../data/drafts/96-100/address-inventory.csv) has 61 verified contracts and proxy or implementation entries. The [callable inventory](../../../data/drafts/96-100/callable-inventory.csv) has 1,666 entries with source spans. The same signatures can occur on distinct contracts. The repository's normal release index still has the 95 inherited entries.

| Candidate | Catalog contract entries | Callable entries | Reconciliation |
|---|---:|---:|---|
| Coinbase cbETH | 4 | 90 | Token proxy, implementation, active MintForwarder and exchange-rate updater. The audit names the Coinbase files in a privately shared archive. The Centre token and proxy files need separate audit sources. |
| stake.link LINK Staking | 24 | 476 | The core builds include LINK staking, priority, withdrawal and flow components. Two providers agreed on the runtimes and implementation slots for all 432 listed vaults. The vault classes are recorded separately and await incorporation into the callable build. |
| Saturn USDat | 5 | 157 | The USDat proxy, active implementation, ProxyAdmin and two timelocks are captured. The Saturn review applies to its stated source tree. Inherited OpenZeppelin files require their own comparisons. |
| Circle Gateway | 8 | 143 | Captured four officially listed proxies and their implementations. The ChainSecurity report's wallet and minter scope requires a separate comparison from the executor and deposit handler. |
| Flux Finance | 20 | 800 | The official markets, governance, oracle and lens are captured. The inventory also includes the active Comptroller, KYC registry and two rate models. The Unitroller getter and downstream permissions and oracle dependencies still require reconciliation. |
| **Total** | **61** | **1,666** | Draft callable inventory at block 26,392,435. |

The [evidence folder](../../../data/drafts/96-100) preserves compiler and source provenance, paired historical runtime captures, deployment getter responses and report candidates. The Circle report candidate and Saturn report candidate support 69 callable entries whose defining files compare byte for byte. The Coinbase scope identifies functions in the private review tree. Scope and version searches across the full inventory, the four status checks, and independent approval of the complete batch are still open.

The baseline is [PR #52](https://github.com/ProofOfAudits/poa-evidence-repo/pull/52). This work uses its 95-entry index and targets the next five slots. No new product appears in the release catalog until the evidence gates pass.
