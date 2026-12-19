# Ethereum protocols 96–100

The candidates below come from DefiLlama's Ethereum TVL listing. Their slots follow the open batch for 91–95. The reference catalog uses Ethereum block 26,392,435.

| Slot | Candidate | Ethereum TVL at selection | Deployment and audit references |
|---|---|---:|---|
| 96 | Coinbase Wrapped Staked ETH (cbETH) | $283.49M | [Coinbase white paper](https://www.coinbase.com/cbeth/whitepaper) and [OpenZeppelin review](https://www.openzeppelin.com/news/coinbase-liquid-staking-token-audit) |
| 97 | stake.link LINK Staking | $52.41M | [Mainnet deployment registry](https://github.com/stakedotlink/contracts/blob/fea9c3db03524dd1777db1ef9ec6e0e718058a8d/deployments/mainnet.json) and [reports](https://docs.stake.link/guides/security-and-audits/) |
| 98 | Saturn USDat | $104.41M | [Token deployment and reports](https://github.com/saturn-organization/saturn-dollar/tree/d66431da702f9ef54d548a74e98544c275c48f03) |
| 99 | Circle Gateway | $63.72M | [Circle deployment list](https://developers.circle.com/gateway/references/contract-addresses) and [ChainSecurity report](https://www.chainsecurity.com/reports/Circle/ChainSecurity_Circle_CircleGateway_Audit.pdf) |
| 100 | Flux Finance | $43.27M | [Flux address list](https://docs.fluxfinance.com/addresses) and [Code4rena report](https://code4rena.com/reports/2023-01-ondo) |

Saturn's TVL is the DefiLlama figure for the broader Saturn product. The scope here starts with the USDat token deployment. The draft inventory and source comparisons below record progress toward the four-status release.

## Draft inventory

The [address inventory](../../../data/drafts/96-100/address-inventory.csv) has 61 verified contracts and proxy or implementation entries. The [callable inventory](../../../data/drafts/96-100/callable-inventory.csv) has 1,666 entries with source spans. The same signatures can occur on distinct contracts. The repository's normal release index still has the 95 inherited entries.

| Candidate | Catalog contract entries | Callable entries | Reconciliation |
|---|---:|---:|---|
| Coinbase cbETH | 4 | 90 | Token proxy, implementation, active MintForwarder and exchange-rate updater. The audit names the Coinbase files in a privately shared archive. The Centre token and proxy files need separate audit sources. |
| stake.link LINK Staking | 24 | 476 | The core builds include LINK staking, priority, withdrawal and flow components. Two providers agreed on the runtimes and implementation slots for all 432 listed vaults. The vault classes are recorded separately and await incorporation into the callable build. |
| Saturn USDat | 5 | 157 | The USDat proxy, active implementation, ProxyAdmin and two timelocks are captured. The Saturn review covers its stated source tree. Separate OpenZeppelin comparisons cover the shared timelock and proxy files. The listed M token, PYUSDx, SwapFacility and M0 solver are separately deployed components. |
| Circle Gateway | 8 | 143 | Captured four officially listed proxies and their implementations. The ChainSecurity report's wallet and minter scope requires a separate comparison from the executor and deposit handler. |
| Flux Finance | 20 | 800 | The official markets, governance, oracle and lens are captured. The inventory also includes the active Comptroller, KYC registry and two rate models. The paired Unitroller getter reads confirm the active Comptroller. Downstream permissions and oracle dependencies are still being reconciled. |
| **Total** | **61** | **1,666** | Draft callable inventory at block 26,392,435. |

The [evidence folder](../../../data/drafts/96-100) preserves compiler and source provenance, paired historical runtime captures, deployment getter responses and report candidates. The Circle report candidate and Saturn report candidate support 69 callable entries whose defining files compare byte for byte. The Coinbase scope identifies functions in the private review tree. Scope and version searches across the full inventory, the four status checks, and independent approval of the complete batch are still open.

The baseline is [PR #52](https://github.com/ProofOfAudits/poa-evidence-repo/pull/52). This work uses its 95-entry index and targets the next five slots. No new product appears in the release catalog until the evidence gates pass.


## Review results

- **cbETH.** An independent reviewer confirmed the two active helper contracts. The [OpenZeppelin scope record](../../../data/drafts/96-100/review/cbeth-scope.json) maps 28 callable entries to files from the private Coinbase review. The review commit is unavailable from the cited repository. The inherited Centre token and proxy remain a separate scope question.
- **stake.link.** The [vault reads](../../../data/drafts/96-100/discovery/stake-link-vault-runtime-and-slots.json) divide 15 operator vaults and 417 community vaults into four proxy bytecode groups. The two community groups containing 177 and 170 deployments still need verified proxy sources under the collector rule. One sample for the 177-deployment group is partially verified by Blockscout. The draft also records 26 reviewed-file comparisons from the published reports, with differential-scope checks still open.
- **Saturn USDat.** The draft contains the [Adevar evidence](../../../data/drafts/96-100/review/saturn-usdat-source-proofs.json) and [OpenZeppelin file comparisons](../../../data/drafts/96-100/review/saturn-openzeppelin-file-comparisons.json), including checks for substantive changes in differential scope.
- **Circle Gateway.** The draft records the [56 byte-for-byte callable matches](../../../data/drafts/96-100/review/circle-gateway-source-proofs.json) and comparisons across the three revisions on page 5 for Wallet and Burns. GenericExecutor's CCTP v3 transport is a separate dependency. A later report is needed to resolve the executor and deposit handler's native files.
- **Flux.** The [Code4rena file comparisons](../../../data/drafts/96-100/review/flux-linked-file-comparisons.json) cover 594 callable rows directly named by report source links. Of these, 565 match under the repository's source normalizer, 11 differ only by imports, and 18 differ in code. These are comparison results pending audit-status checks and completion of the remaining file scope.

The draft's 1,666 ABI entries were checked against the preserved source bundles, captured runtime hashes and Solidity source spans. The catalog verifier passed on all 95 inherited builds and 100,052 existing callable entries. The independent review covered cbETH, Circle Gateway and Saturn USDat and identified the remaining scope gaps. The five new catalogs are held in the draft directory while deployment and status gates remain open.


## Release verification

Codex owns the release checks for this batch. [PR #54](https://github.com/ProofOfAudits/poa-evidence-repo/pull/54)
also targets the 95-build branch and uses slots 96–100. It shares the LINK StakingPool and PriorityPool proxy and
implementation addresses with this batch. At the pinned block, all four runtime hashes and all 111 shared signatures
and defining Solidity files match. The [overlap receipt](overlap-with-54.json) pins both PR heads and records the
compared hashes. The 111 shared rows belong in one stake.link catalog build. The other 365 stake.link draft rows,
including those that call vault code, remain subject to deployment and status verification.

The release still needs the verified sources for the two community vault proxy runtime groups, the full four-status
export, and integration of the pending base stack. The PR remains in draft pending those checks.
