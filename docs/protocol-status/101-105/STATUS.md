# Ethereum protocol additions 101–105

Five distinct DefiLlama listings were added to the function catalog. The scope is the verified Ethereum deployment set in the catalog. The four status checks classify the evidence for each callable entry. [DefiLlama protocol API](https://api.llama.fi/protocols)

| Protocol | Ethereum TVL at intake | Live addresses | Callable entries | Same code | Earlier version | Audit found, code not confirmed | No report found |
|---|---:|---:|---:|---:|---:|---:|---:|
| Coinbase Wrapped Staked ETH (cbETH) | $307.45M | 4 | 90 | 0 | 0 | 28 | 62 |
| Saturn USDat | $109.13M | 5 | 157 | 56 | 30 | 34 | 37 |
| Circle Gateway | $62.66M | 8 | 143 | 84 | 2 | 0 | 57 |
| Flux Finance | $43.23M | 21 | 821 | 0 | 14 | 767 | 40 |
| Enzyme Finance | $34.22M | 5 | 173 | 89 | 0 | 84 | 0 |
| **Total** | | **43** | **1,384** | **229** | **46** | **913** | **196** |

[Callable inventory with defining files and status sources](functions.csv) · [Deployment addresses and runtime hashes](addresses.csv) · [Two-provider reads](live-recheck.json) · [Enzyme reviewed-revision provenance](commit-roles.json)

The existing 100 canonical builds retain their index records and catalog file hashes. The four candidates archived under the 96–100 draft directory had never been activated in the canonical index. This release adds them after comparing their pinned runtimes, proxy and implementation routes, and reference getters against fresh Ethereum reads. The two providers agreed on all 96 reads at block 26,664,856. The published source and verified ABIs account for all 1,384 callable entries. The per-function counts include an Enzyme receive entry and preserve calls on distinct addresses that share a signature. [Archived draft evidence](../../../data/drafts/96-100/) · [Canonical index](../../../data/catalog/index.json)

## Deployment and audit evidence

- **cbETH** covers the token proxy, active implementation, MintForwarder, and exchange-rate updater. The 28 unconfirmed entries have audit evidence from the private Coinbase review tree. The remaining entries include legacy token and proxy code. [Coinbase deployment overview](https://www.coinbase.com/cbeth/whitepaper) · [OpenZeppelin report](https://www.openzeppelin.com/news/coinbase-liquid-staking-token-audit) · [Scope records](../../../data/supplements/full-version-cbeth-pr53.v1.json)
- **Saturn USDat** covers the USDat token proxy, active implementation, ProxyAdmin, and two timelocks. The DefiLlama TVL represents Saturn as a whole. The USDat boundary and the separate report evidence for shared libraries are recorded with the build. [Official contracts](https://github.com/saturn-organization/saturn-dollar/tree/d66431da702f9ef54d548a74e98544c275c48f03) · [Scope records](../../../data/supplements/full-version-saturn-usdat-pr53.v1.json)
- **Circle Gateway** covers four proxies and their active implementations. The later 2026 report endpoint returned HTTP 403 during review. Its preserved copy matches the recorded digest and the scope citations on pages 5 and 6 were checked against that copy. [Circle deployment list](https://developers.circle.com/gateway/references/contract-addresses) · [Scope records](../../../data/supplements/full-version-circle-gateway-pr53.v1.json)
- **Flux Finance** covers the listed markets and the live core lending, governance, oracle, lens, KYC, and rate-model dependencies listed in the inventory. The current Code4rena page differs in raw bytes from the archived copy. The archived digest and cited scope were checked and the current page still contains the cited text. Ambiguous review revisions receive no same-code credit. [Flux deployments](https://docs.fluxfinance.com/addresses) · [Code4rena review](https://code4rena.com/reports/2023-01-ondo) · [Scope records](../../../data/supplements/full-version-flux-finance-pr53.v1.json)
- **Enzyme Finance** covers Dispatcher, FundDeployer, AddressListRegistry, ComptrollerLib, and VaultLib. The live getters tie the release logic to Dispatcher and FundDeployer. Individual fund proxies and release extensions are outside this inventory. The five verified sources were compiled with Solidity 0.6.12 and their defining sources were compared against the audit revisions. OpenZeppelin's reviewed revision for 84 entries could not be retrieved. The separately published VaultLib revisions compared in the scope notes differ. The February 2022 review covers changes only, and the August 2022 ComptrollerLib review covers formatting changes only. [Official deployment definitions](https://github.com/enzymefinance/protocol/tree/7200e4d3cb76603af2e52aca97f15088853af532/tests/utils/core/deployment) · [Audit archive](https://github.com/enzymefinance/protocol/tree/7200e4d3cb76603af2e52aca97f15088853af532/audits) · [Scope records](../../../data/supplements/full-version-enzyme-finance.v1.json)

The four status checkers passed on all new entries with zero failures and zero unchecked entries. The evidence release manifest and catalog verifier passed. This intake used the public DefiLlama API, public RPC endpoints, and published audit sources. Paid search and RPC cost was $0.
