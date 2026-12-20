# Five Ethereum protocol builds

Ethereum mainnet block 26,392,435. The release adds 33 verified builds representing 122 unique deployed addresses, including 91 Ante pools. The address comparison covers the catalog and pending PR heads recorded in [the overlap receipt](address-overlap.json).

| Protocol | Builds | Callable entries |
| --- | ---: | ---: |
| LUSD Chicken Bonds | 13 | 203 |
| Gnosis Protocol V1 | 5 | 90 |
| Ante Finance factories and pools | 6 | 135 |
| Meta Pool spETH | 7 | 158 |
| Flexa Capacity V2 and Amp | 2 | 83 |

The four status checks classified every callable.

| Status | Passing checks |
| --- | ---: |
| Same reviewed code | 233 |
| Reviewed earlier version | 189 |
| No scoped report found | 159 |
| Audit found, code unconfirmed | 88 |
| **Total** | **669** |

Ante Labs discloses the V0.6 audit without a public report or reviewed revision. The public V0.5 reports name the earlier source. [Ante audit disclosure](https://docs.ante.finance/ante/security-and-trust)

The Gnosis report names both linked libraries within the exchange scope. The exchange’s reviewed revisions lock their npm source to the published archives in [the package receipt](gnosis-audit-package-closure.json). The checker adapter uses only those two named Solidity files after verifying the lockfile integrity. It also records the report-specific wording used for the reviewed revision and named source checks.

The switcher’s pinned eggArtwork() read extends the Chicken Bonds inventory beyond its static deployment list. The paired reads for that address and the other product routes are in [the dependency receipt](pinned-dependencies.json).

The factory sources are [Ante V0.5’s deployment registry](https://github.com/antefinance/ante-v05-core/blob/2781ec30a4dc36c408974b30375ecd2358514b1e/scripts/deployments/mainnet.json) and [Ante V0.6’s deployed contracts](https://docs.ante.finance/ante/for-developers/deployed-contracts). The [Flexa manager registry](https://github.com/flexahq/flexa-collateral-manager/blob/2e4a07187b6fd399b7abb4fbe32220ff26dd452e/README.md) and [Amp token registry](https://github.com/amptoken/amp-token-contracts/blob/066c4a9bf4f65450e49809a747af8106ada7f05b/README.md) name both Flexa deployments.
