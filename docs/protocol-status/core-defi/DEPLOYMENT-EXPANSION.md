# Expanded deployment coverage

The [public source lookup](IMPLEMENTATION-SOURCES.md) adds verified source links, ABI inventories and a newer live check on nine priority deployments.

The registry census covers 261 distinct addresses across the five protocols. dRPC and either MEV Blocker or Tenderly agreed on code and the standard implementation and beacon slots at Ethereum block 26,392,435. The first provider is dRPC throughout. The second is recorded per row. The 98 resolved implementation runtimes separately agree between dRPC and Tenderly. A blank implementation column means the reads found no EIP-1967 route. Some addresses may use other routing mechanisms.

| Protocol | Listed addresses | With code | With implementation route |
| --- | ---: | ---: | ---: |
| CAP | 20 | 20 | 14 |
| 3Jane | 19 | 19 | 8 |
| CIAN | 100 | 99 | 34 |
| stake.link | 81 | 81 | 27 |
| Vesper | 41 | 41 | 29 |
| **Total** | **261** | **260** | **112** |

[Address census](deployment-census.csv) · [Implementation census](implementation-census.csv)

CIAN and CAP use the Ethereum sections of the official address tables. 3Jane uses the Core Protocol and LCC Ethereum sections. stake.link uses the mainnet registry, including its dependencies and administrative entries. Vesper uses the production and orbit pool API inputs used by its DefiLlama adapter, plus each pool's listed strategies. Registry membership alone makes no claim about product ownership or audit scope.

## First catalog expansion

The [next seven deployments](ADDED-IMPLEMENTATIONS.md) brought the count to 857. The [3Jane vault additions](3JANE-USD3.md) brought it to 991. The [follow-up deployment batch](FOLLOW-UP-DEPLOYMENTS.md) has the current coverage. The table below records this earlier stage.

CAP now includes cUSD and Lender, each with its proxy and implementation, plus eight linked libraries. The compiler's library source paths were checked against the verified bytecode link references and the linked addresses encoded in the runtime. Some library calls operate on caller storage and have no standalone ABI entry. The matcher resolves those edges to their deployed libraries so they can appear in the function evidence.

The Vesper catalog now maps vaDAI, vaFRAX, vaLINK and vaWBTC to the same proxy runtime and implementation as vaUSDC. All five have independently verified slots. Their common implementation remains a single set of function rows. The newer two-provider check reproduced the runtime hashes and configured routes at block 26,651,025 for all 20 entries in the CAP and Vesper receipt.

| Scope | Same code | Earlier version | Code not confirmed | No report found yet | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Added CAP entries | 15 | 77 | 14 | 0 | 106 |
| All CAP core entries | 15 | 89 | 41 | 0 | 145 |
| All five protocols in this PR | 36 | 147 | 171 | 41 | 395 |

The cUSD and Lender code is mapped to Sherlock's initial reviewed commit 0a57fbf. Its final revision is a fix review, as named in the repository commit. OpenZeppelin proxy bodies are compared against the scope of their own review phase. Files in the upgradeable package whose exact review scope is unclear retain unconfirmed status. Independent review verified the report citations, source comparisons, eight linked-library addresses and Vesper proxy mappings.

All four status checkers passed for the 395 entries. The 289 existing function-evidence rows match the prior export. Replay the website checks with the preceding checker patch and then the [expansion checker patch](expansion-checker-registration.patch) and updated [commit roles](commit-roles.json).

The census is broader than the catalog. Deployment routing and runtime hashes are available across all five, and the discovered addresses beyond the catalog need their own source and report evidence. Whole-build audit coverage remains unproven.

[Current function inventory](functions.csv) · [Newer Ethereum verification receipt](expansion-live-check.json)
