# Wormhole Portal on Ethereum

Verified the Ethereum Core Bridge and Token Bridge in the [Wormhole address directory](https://wormhole.com/docs/reference/contract-addresses/) at block 26,666,231. PublicNode and Blast agreed on the block hash, five runtimes, both ERC-1967 routes, and the Token Bridge's `wormhole()` and `tokenImplementation()` results.

| Deployment | Ethereum address | Callable entries |
| --- | --- | ---: |
| Token Bridge proxy | `0x3ee18b2214aff97000d974cf647e7c347e8fa585` | 2 |
| Token Bridge implementation | `0x381752f5458282d317d12c30d2bd4d6e1fd8841e` | 44 |
| Core Bridge proxy | `0x98f3c9e6e3face36baad05fe09d375ef1464288b` | 2 |
| Core Bridge implementation | `0x3c3d457f1522d3540ab3325aa5f1864e34cba9d0` | 31 |
| Wrapped token implementation | `0x0fd04a68d3c3a692d6fa30384d1a87ef93554ee6` | 22 |

Sourcify supplied matched Solidity source for all five runtimes. The catalog preserves the proxy routes and identifies each function's defining source using the compiler ABI and AST. Individual wrapped-token instances, NFT Bridge, relayers, and other Wormhole products remain outside this Ethereum Portal fungible-token release.

CertiK's Ethereum assessment lists the reviewed files and fingerprints at `545f35ed3b9ef15cb189936848b6f6578458466f`. All eleven used fingerprints match the public repository at that revision. The second listed revision `58cd031e` has unresolved review scope. The flattened wrapped-token source is compared by declaration for TokenImplementation and TokenState.

Runtime Verification identifies the Core Messaging revision `f9758b38e7efd9d7e5b21a48e009c65e2138710c`. The binding for Governance.sol covers its five fuzz-tested submission functions. The evidence does not extend that binding to other contracts in the report.

| Audit status | Rows passing |
| --- | ---: |
| Same code | 7 |
| Earlier version | 90 |
| Code not confirmed | 0 |
| No report found | 4 |

All four status checkers reported zero failures and zero unavailable rows. Independent Codex review confirmed the paired routes, report checksums, quoted scope, and defining-source comparisons. The audit search covered the public Ethereum assessment reports and recorded the four OpenZeppelin proxy entry rows separately from the protocol-specific scope.
