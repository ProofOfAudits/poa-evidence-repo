# Stake DAO Liquid Lockers on Ethereum

The [DefiLlama adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/7cd53db49ea935b9aa64794690629250d96c716b/projects/stakedao/index.js) reads the protocol's locker configuration. Stake DAO’s [Ethereum address book](https://github.com/stake-dao/address-book/blob/61f0cfbcc546f4b855594fd5bde307b652ac478f/src/lockers/1.sol) lists 84 distinct address references across 11 locker families, including dependencies. The [evidence receipt](deployment-and-report-evidence.json) records these references and the shared DAO registry.

The [Obront OnlyBoost report](https://github.com/stake-dao/audits/blob/33730190bb80bdc3966c9ef97de9876f94ece757/onlyboost/2023-11-22_zachobront_onlyboost.md) names ten files and the reviewed revision. All ten files were fetched at that revision. They contain 69 public or external declarations. All ten differ byte for byte at the newer public revision checked. That comparison covers the documented OnlyBoost scope. Pinned contract runtimes and report evidence for the other locker families remain open.

## Pinned Ethereum replay

I reconciled the historical address book with the [current official offchain registry](https://github.com/stake-dao/offchain-registry/blob/549605f3a012de6cbb9ac6c92cfe02b48936b5a6/data/address-book/address-book.json). The [address receipt](pinned-ethereum-addresses.json) records all 388 distinct Ethereum addresses investigated and excludes the 25 market identifiers that the registry stores in its address column. Both Ethereum providers agreed that 375 addresses have runtime code and 13 return empty code at block 26,392,435.

Sourcify's reported runtime bytes agree with both providers for 229 addresses. Their [full verified ABIs](verified-callables.json) contain 5,240 function or fallback/receive entries at those addresses. Counts include shared and third-party contracts referenced in the registry and ABI entries from proxy contracts. The full protocol's routed callable set still requires dependency and factory reconciliation. The 146 other deployed addresses need an applicable source proof or an evidence-backed scope disposition.

[Additional report receipts](additional-report-scope.json) preserve reviewed GitHub revisions and physical-page citations for Trust Security and Omniscia. Address-level source matching and report-to-function bindings remain open.

The [proxy route replay](proxy-receipt.json) found 36 further live implementation, beacon or admin targets outside the registry address set. Of these, 26 also match Sourcify's runtime bytes and their [verified ABIs](extra-proxy-callables.json) supply 869 more raw callable entries. The combined inventory records 424 distinct addresses, 411 with code, and 6,109 ABI entries across 255 individually source-matched addresses. Equal runtime hashes for additional addresses are preserved separately, pending per-address route checks.

Sourcify supplied matching source for the listed Curve strategy at `0xce37598c3b26ecbdf13356f9e1fff2cd36ee602a`. The scoped CurveStrategy file could not be fetched at either Trust Security's or Omniscia's cited GitHub revision. This does not establish deployed audit coverage for the strategy.
