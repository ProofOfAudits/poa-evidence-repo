# 3Jane LCC vaults and support contracts

The LCC intake adds five registry deployments and their supporting code for a total of ten catalog addresses and 127 callable entries. The registry deployments are LCC-WAETHUSDC-01, LCC-WAETHUSDT-01, LCCVaultFactory, LCCMarginDepositHelper, and LCC Flashloan Funder. [Official deployments](https://docs.3jane.xyz/developers/addresses.md)

Both vaults route through the same immutable beacon at `0xa767a51810644ddc34588cb8392efd2591350302`. Both EIP-1967 implementation slots are zero. The beacon slot and the addresses embedded in both proxy runtimes agree, and the beacon’s `implementation()` returns `0xf543f3c822b48f833f27e6c41f344012362f1627`. The compiled implementation contains ten link references to three libraries. Every offset matches the address of the corresponding verified LCCAuctionLib, LCCConfigLib, or LCCExitLib deployment. dRPC and Tenderly agreed on 88 pinned reads at block 26,392,435 and reproduced the ten runtimes and both beacon routes at block 26,662,395. [Latest live receipt](3jane-lcc-live.json) · [Pinned receipt](../../../data/catalog/pinned-state-3jane-lending-2026-12-17.json)

## Audit scope

- Guardian’s August review names LCCVault, LCCVaultFactory, LCCAuctionLib, and LCCConfigLib. Their deployed defining sources differ from main review revision `777accc`. The scope table also lists LCCExitLib. Its file is absent at the main review revision and matches the remediation revision `74353c0` byte for byte. LCCExitLib has no standalone ABI function rows. [Guardian August report](https://github.com/3jane-protocol/audits/blob/1a852c43fb6047a71fc772b23a09152dce9c5618/guardian-lcc-august-2026-audit.pdf)
- Guardian’s October review identifies the LCCLeveragedFundHelper at `fdd6a72` and gives a separate remediation revision, `8d1fd2e`. The deployed defining source differs from the main review revision. The checked reports do not identify scope for LCCMarginDepositHelper’s defining file. [Guardian October report](https://github.com/3jane-protocol/audits/blob/1a852c43fb6047a71fc772b23a09152dce9c5618/guardian-lcc-leveraged-fund-helper-october-2026-audit.pdf)
- OpenZeppelin’s release report covers Proxy and UpgradeableBeacon in phase 2 at `8fff875`, and Ownable, AccessControl, and AccessControlEnumerable in phase 3 at `b027c35`. The deployed defining files differ. This update also corrects the phase reference for 15 existing 3Jane entries. Their earlier-version statuses are unchanged. [OpenZeppelin scope, PDF page 7](https://github.com/OpenZeppelin/openzeppelin-contracts/blob/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits/2023-10-v5.0.pdf)

## Current status

| Scope | Same code | Earlier version | Code not confirmed | No report found yet | Entries |
| --- | ---: | ---: | ---: | ---: | ---: |
| CAP | 41 | 183 | 51 | 9 | 284 |
| 3Jane | 60 | 357 | 25 | 11 | 453 |
| CIAN Yield Layer | 0 | 7 | 561 | 0 | 568 |
| stake.link | 25 | 171 | 124 | 77 | 397 |
| Vesper | 0 | 56 | 205 | 40 | 301 |
| **Total** | **126** | **774** | **966** | **137** | **2,003** |
| New LCC entries | 0 | 116 | 0 | 11 | 127 |

All four checkers passed with zero failures or unavailable entries. All 1,876 prior status values remain unchanged. The repository verifier passed for 100 builds and 102,055 callable entries. [Current function and report inventory](functions.csv) · [Checker patch](3jane-lcc-checker-registration.patch)

AdaptiveCurveIRM’s implementation has matching source, and its proxy still lacks qualifying source in Sourcify and Blockscout. The two registered waETH oracle addresses have exact runtime source matches to MorphoChainlinkOracleV2 and are recorded as external dependencies. The CAP governance token’s existing build is cross-referenced to avoid duplicating it. The registry and implementation tables distinguish those entries from the 54 matched implementations still outside the catalog. [Address census](deployment-census.csv) · [Uncatalogued implementations](implementation-source-coverage.csv)
