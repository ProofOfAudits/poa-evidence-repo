# Usual USD0 on Ethereum

The release covers 22 of the 58 addresses reconciled from the [official Usual mainnet registry](https://tech.usual.money/smart-contracts/contract-deployments) plus 15 implementation targets. It includes 37 source-backed catalog entries and 416 callable entries. Both providers agreed on the runtimes and 15 proxy routes at block 26,666,231. A paired replay at block 26,667,131 matched all 37 runtime hashes and all 15 implementation routes.

The boundary includes USD0, bUSD0, selected USUAL assets and distribution, collateral, swapper and registry dependencies. Source verification and routing for the remaining deployments are open. The release does not include sUSD0, USD0a, ETH0, EUR0, the Yield Module, the Revenue Distribution Module, and certain third-party feeds and treasury contracts.

The Cantina Pegasus report links the initial reviewed revision `bb36f9565ef64c4d1a79836608034ea8deff064c` in `cantina-forks/usual-pegasus`, and it names four defining files covered here. Hexens cites the private `b533cbbb6af61e97d8971d9625cc73fc32758d94` revision. Both reviewed source trees remain unavailable for file comparison. The OpenZeppelin earlier-version rows use only the phases that name Proxy.sol or Ownable.sol. The checker patch extends that existing phase rule to the seven proxy declarations whose flattened source explicitly identifies the canonical OpenZeppelin file.

| Audit status | Rows passing |
| --- | ---: |
| Same code | 0 |
| Earlier version | 20 |
| Code not confirmed | 100 |
| No report found | 296 |

All four status checkers reported zero failures and zero unavailable rows. Independent Codex review confirmed the report hashes, reviewed-revision links, named source and paired runtime and routing evidence.
