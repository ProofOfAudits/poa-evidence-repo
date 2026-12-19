# Five core Ethereum DeFi deployments

[Current Vesper routes and remaining source checks](LIVE-REPLACEMENTS.md) · [Original implementation intake](FINAL-IMPLEMENTATION-INTAKE.md) · [CIAN strategy intake and status totals](CIAN-STRATEGIES.md) · [3Jane LCC](3JANE-LCC.md) · [Follow-up deployments across all five protocols](FOLLOW-UP-DEPLOYMENTS.md) · [3Jane USD3 and sUSD3](3JANE-USD3.md) · [Earlier deployment additions](ADDED-IMPLEMENTATIONS.md) · [Deployment census and earlier expansion](DEPLOYMENT-EXPANSION.md)

The table below describes the initial batch.

This batch adds 289 callable entries from five distinct DefiLlama protocols. Each build starts at the deployed, user-facing product address and includes its proxy and implementation. CAP appears once in this batch through stcUSD. Its governance-token build in PR #52 was separate supporting evidence.

| Core deployment | Proxy | Same code | Earlier version | Code not confirmed | No report found yet | Entries |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| CAP stcUSD yield vault | `0x88887bE419578051FF9F4eb6C858A951921D8888` | 0 | 12 | 27 | 0 | 39 |
| 3Jane MorphoCredit lending | `0xDe6e08ac208088cc62812Ba30608D852c6B0EcBc` | 21 | 16 | 0 | 0 | 37 |
| CIAN stETH Yield Layer | `0xB13aa2d0345b0439b064f26B82D8dCf3f508775d` | 0 | 1 | 79 | 0 | 80 |
| stake.link LINK staking | `0xb8b295df2cd735b15BE5Eb419517Aa626fc43cD5` | 0 | 41 | 0 | 17 | 58 |
| Vesper vaUSDC vault | `0xa8b607Aa09B6A2E306F93e74c282Fb13f6A80452` | 0 | 0 | 51 | 24 | 75 |
| **Total** | | **21** | **70** | **157** | **41** | **289** |

[Function inventory](functions.csv) · [Live bytecode and proxy receipt](live-check.json)

## Selection and live verification

DefiLlama’s December 17 Ethereum TVL ranks were CAP 93 ($117.6 million), CIAN Yield Layer 94 ($113.8 million), 3Jane Lending 98 ($108.4 million), stake.link Liquid 130 ($52.4 million), and Vesper V1 131 ($50.9 million). These project-level figures are discovery evidence. The /protocols response SHA-256 is `1db8d5bbe063705189d06a45f0b04deb1646ba1274dd0c2274d340541b6b2f45`. [DefiLlama API](https://api.llama.fi/protocols)

The address sources are CAP's Ethereum deployment registry, 3Jane's mainnet address list, CIAN's Ethereum Yield Layer registry and adapter, stake.link's deployment JSON and adapter, and Vesper's deployment JSON and pool API. The selected entries cover deposits and redemptions in vaults, lending operations and LINK staking. Saturn had official addresses and identified report attachments. The attachment routes checked did not return the auditor PDFs, so Saturn was deferred.

dRPC and MEV Blocker agreed on 40 reads at block 26,392,435. At block 26,650,940 the same two providers returned matching runtime bytes and implementation slots for all five proxy/implementation pairs. All ten pinned runtimes match the Sourcify records and the compiler-derived ABIs. Other vaults, strategies, debt tokens, and administrative infrastructure require separate evidence.

## File-level judgment

- CAP's report identifies CAP Security Cartel as the assessment team and ad1f8d7 as the initial review. The follow-up covered fixes. Its StakedCap finding and OpenZeppelin's base-library scope supply the report evidence. The upgradeable adaptations of separately named base files remain inferred.
- Electisec identifies 3Jane's Morpho and MorphoCredit as in scope at bcfbebf. The normalized Morpho source matches, and MorphoCredit differs. The 3Jane repository records lib/openzeppelin as the OpenZeppelin Contracts submodule. Proxy.sol is compared at its own OpenZeppelin audit phase.
- Ackee identifies CIAN's initial revision as 54e9538 and includes non-strategy contracts. The report does not provide a public repository with the source at that revision. Live verified source and the audit scope are both available, but the reviewed source comparison remains unconfirmed. The subsequent revision covers fixes.
- Sigma Prime covers stake.link's StakingPool, StakingRewardsPool and ERC677Upgradeable at ce76565. The report explicitly confines the subsequent revision to checking earlier fixes and excludes OpenZeppelin dependencies.
- Coinspect's February report names VPool.sol at 9a48401. Its source-table SHA-256 differs from the public Git file at that revision. The January report names PoolStorage.sol at 9aaa264, which could not be fetched from the public mirror. Both groups remain code unconfirmed.

## Verification

The Part 2 export assigns every new entry to one of the four status groups. All four status checkers passed with zero unavailable and zero unchecked entries. Independent semantic review approved the file-level evidence. Repository checks passed for 100 builds and 100,341 callable entries. The preceding 95 catalog rows and release file hashes match the base draft apart from the shared index and manifest. No paid discovery calls were used. The attached checker patch records review and fix roles, applies the existing OpenZeppelin phase rule to the verified submodule alias, and checks Coinspect's hash-first source table when verifying Vesper's unconfirmed status.

The evidence branch is a draft stacked on #52. Whole-build audit coverage, historical website checks and final integration remain open.
