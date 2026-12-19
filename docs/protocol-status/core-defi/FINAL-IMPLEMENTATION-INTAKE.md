# Final intake for the five-protocol deployment census

[Later Vesper and stake.link catalog updates](LIVE-REPLACEMENTS.md)

The intake added all 54 implementations with matching public source that remained in the Ethereum deployment census. The 54 implementations serve 59 proxy addresses. The five protocol builds now contain 3,981 callable entries, up from 2,003 before this intake. The inventory includes compiler-derived function selectors, inherited defining files, and callable proxy entry points. [Function inventory](functions.csv) · [Implementation source coverage](implementation-source-coverage.csv)

| Protocol | Added implementations | Added proxies | Same code | Earlier version | Code not confirmed | No report found yet | Added entries |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| CIAN Yield Layer | 23 | 23 | 0 | 23 | 253 | 619 | 895 |
| stake.link | 16 | 16 | 29 | 187 | 162 | 212 | 590 |
| Vesper | 13 | 18 | 0 | 32 | 383 | 57 | 472 |
| CAP | 1 | 1 | 0 | 0 | 0 | 12 | 12 |
| 3Jane | 1 | 1 | 0 | 9 | 0 | 0 | 9 |
| **Added total** | **54** | **59** | **29** | **251** | **798** | **900** | **1,978** |
| **Current five-protocol total** | | | **155** | **1,025** | **1,764** | **1,037** | **3,981** |

## Runtime and report evidence

- **CIAN** covers 23 configurations, with report credit limited to the non-strategy scope and individual comparable library definitions. Two RPC providers agreed on 182 pinned reads and reproduced the 46 runtime hashes in the recent snapshot. [CIAN intake](CIAN-STRATEGIES.md) · [Live receipt](cian-yield-layer-follow-on-live.json)
- **stake.link** covers 16 LINK, LSD Index, Espresso, Polygon and Metis deployments. Cyfrin names the `contracts/liquidSDIndex/` directory at `7084a32`. Sigma Prime names PoolRouter.sol. The files named in the other reports were credited according to the scope and availability of their specific reviewed revisions. The report search also records uncovered declarations within the flattened deployments. Both providers agreed on 148 pinned reads and 32 recent runtimes. [Live receipt](stakedotlink-link-follow-on-live.json) · [Commit role rules](final-intake-commit-roles.patch)
- **Vesper** covers 13 implementations and 18 proxies at catalog block 26,392,435. Six proxy routes changed by block 26,662,789. Both providers and Sourcify agreed on the runtime hashes for the three replacements. The live receipt gives the changed routes and 116 compiler-checked replacement ABI signatures and selectors. The status table uses the pinned implementations. The Vesper audit comparisons use the public Halborn revision and record the unavailable Sherlock revision where the report establishes scope. [Live receipt and replacement selectors](vesper-vausdc-follow-on-live.json)
- **CAP** adds the RedStone cUSD oracle and its proxy. The checks found no applicable report scope for the defining oracle files or the proxy’s OpenZeppelin 4.x fallback. [Live receipt](cap-stcusd-follow-on-live.json)
- **3Jane** adds AdaptiveCurveIRM. The checksum-pinned Solidity 0.8.22 compiler reproduced the proxy’s 1,126-byte runtime from the verified 3Jane proxy template, including metadata, outside the 32-byte admin immutable. Both RPC providers confirmed that field matches the recorded EIP-1967 admin slot at both snapshots. The implementation’s defining source differs from the Electisec and Sherlock initial reviewed revisions. [Live receipt and compiler proof](3jane-adaptive-irm-live.json)

The original census still records six implementation addresses that lack a qualifying source record from the registries checked. The completed intake covers the 54 source-matched entries that were outstanding. [Source census](IMPLEMENTATION-SOURCES.md)

## Validation

All four status checkers passed with zero failures, zero unavailable entries, and zero unchecked entries. All 2,898 exported rows from the CIAN checkpoint remained unchanged. The repository verifier passed for 100 protocol builds and 104,033 callable entries. [Function inventory](functions.csv)
