# Morpho Midnight on Ethereum

The [official Morpho deployment list](https://docs.morpho.org/developers/contracts/addresses.md#morpho-midnight) lists the contracts below. Reference block: Ethereum 26,392,435. Sourcify reports a runtime match for all nine listed addresses. The [official audit archive](https://github.com/morpho-org/midnight/tree/b0a79e73956aefe06371f1824ebe3848f52cef00/audits) is pinned to an immutable revision.

| Contract | Address |
| --- | --- |
| Midnight | `0x471686c42792F93528B000beF54bC10E3aa2045f` |
| SetterRatifier | `0xb72c416382c8A6399D0765CebfB032F040B00B3c` |
| EcrecoverRatifier | `0xAC439c81CAA6ef4C7B7E8F0110F8CE63A4b6D43e` |
| RateRatifierV1 | `0x14A4cd3D7a28d90D37fd0917EDeaa496E5931095` |
| PriceRatifierV1 | `0x5A7CbC4458344fd11E1ED81D7834082a1138f975` |
| EcrecoverAuthorizer | `0xfC3303119E46AF831CacdBDB6e1A04C9C369ffF7` |
| Mempool | `0xde2d62449301a09A51EbF9326EA60d2e8BF4A8F7` |
| BlueBuyCallback Factory | `0x172d1FdC5f79bFe1ED46448f18541E591E5c93a7` |
| BlueFallbackRolling | `0x6910E21c20a09BB3a2026a24585aF1E63d769fe6` |

The factory created 67 callback contracts through block 26,392,435. The [creation inventory](factory-creation-events.json) lists every address, block and transaction. The pinned receipt records the raw runtime hash for each callback and the class hash computed outside the compiler's immutable ranges. The two providers agreed on all 166 reads. The representative has a Sourcify match. Its compared runtime class covers the 67 callback addresses, giving 76 distinct Ethereum deployments in scope.

| Group | Callable entries |
| --- | ---: |
| Same code as reviewed | 100 |
| Audited earlier version, code changed | 5 |
| Audit found, code not confirmed | 0 |
| No report found yet | 0 |

Each of the five changed-code rows defines its callable in the BlueBuyCallback factory. Its deployed file differs at every reviewed revision in the two callback factory reports. The callback class itself matches the reviewed file. The catalog includes public getters and the Mempool fallback.

All four status checkers passed, and no callable was left unchecked. All 144,605 prior function rows kept the same evidence digest. Independent review checked compiler ABI completeness, every defining source, report scope and revisions, and the full deployed address list. See the [release receipt](release-checks.json), [source comparisons](comparisons.json) and [official report archive](official-report-archive.json).
