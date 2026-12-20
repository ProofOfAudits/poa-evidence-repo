# Ethereum protocol and audit inventory

[Current Ethereum deployment and review evidence](evidence/published/README.md) · [345-record status](evidence/published/verification.csv)

[Previous Ethereum deployment checks](evidence/history/README.md) · [Previous queue snapshot](evidence/history/status.csv)


**[Earlier review of all 345 queue records](evidence/versions/README.md)** · [Ordered results](evidence/versions/progress.csv) · [Rechecked source files](evidence/source-rechecks.csv). The counts below describe the earlier inventory.

Download [Ethereum-review.html](Ethereum-review.html) and open it in a modern browser to search the tables offline. Links to the pinned evidence open externally. Choose the remaining 345 filter to follow the contract queue. After CSV edits, run `python3 refresh.py` in this directory and verify the embedded data with `python3 refresh.py --check`.

This is a working index. No family is marked complete. The [incident list](inventory.csv) preserves 575 Ethereum-tagged DefiLlama records from the [original queue](https://github.com/ProofOfAudits/poa-evidence-repo/blob/352d7bb6d1678be3c3525751d956ca5fcf707935/drafts/ethereum-incident-review/incidents.csv). It includes 348 contract review rows, [Hedgey](https://github.com/ProofOfAudits/poa-evidence-repo/pull/55) and 226 other or unclear cases. Rekt and feed links are leads. A chain tag alone cannot establish an Ethereum contract incident.

59 records have a family registry or a related catalog build in this index. The remaining 516 still need that mapping. Earlier [deployment checks](../continuation/chain.csv) and [report readings](../report-scopes.csv) can exist even for these rows.

The [directory crosswalk](directory.csv) joins 261 rows to DefiLlama protocol metadata via feed ID. The [252 directory links](audit-leads.csv) across 169 records are unverified research leads. They do not assign a firm or scope. In particular, a directory can point to a later product or a wider ecosystem. The Morpho build associated with the LeadBlock label describes the underlying platform only.

## The remaining 345 records

The [ordered review table](review-345.csv) keeps the original queue numbers. Of the 345, 37 have a related build and 51 have a report reading or explicit contest path list. Altogether 79 have at least one of these two types of firm or organizer evidence. Related firm labels refer only to linked products. The primary report columns follow the incident queue number and can include work carried out after the event. The historical comparison counts cover only the 13 anchor incidents in this subset. Interface evidence counts matching Sourcify or deployment artifact runtime bytes. Empty cells and zeroes describe the limits of this inventory.

## Follow a version

1. Find the incident in [inventory.csv](inventory.csv). The family number points to the first matching review label, or an E-prefixed inventory record outside that queue. Repeated labels share a lookup. Yearn Ether, Balancer versions, CoW variants, Aave and the Uniswap phishing label also link to related families. These groups are navigation aids. For example, Uniswap V1 has later related builds and Inverse Frontier has a link to FiRM. Neither establishes the historical version.
2. Select the exact build and block in [versions.csv](versions.csv). Its catalog path is relative to the repository root. The 49 snapshots reuse 35 catalog builds on this branch and [14 isolated products](../continuation/README.md). Their 1,681 contract records and 42,832 callable entries can repeat across versions. Read each build's limitations, omissions and source references.
3. Join the build to [build-contracts.csv](build-contracts.csv) by build ID. Join its interface to [interfaces.csv](interfaces.csv) for signatures, selectors and mutability. The same interface can belong to many deployments. The key is the first 24 hex digits of SHA-256 over compact JSON of sorted signature, selector and mutability triples. An empty selector can indicate a fallback or receive entry. Empty interfaces have zero rows. The original catalogs contain the source nodes.
4. Filter [firms.csv](firms.csv) by build and join [scope.csv](scope.csv) on **build, reportId and evidencePath**. The 431 references include repeated documents, 375 distinct document hashes and 55 firm or review platform labels. The 4,160 scope rows include report lists, direct file references and supplemental comparisons. Some reports lack file mappings. Read the cited evidence for exclusions, attribution rulings and review revisions. Source differences and unknowns remain visible. A listed file alone gives no function credit. A later audit cannot establish earlier coverage.

## Trace deployments independently

[Registries](registries.csv) contains 3,178 project references from 16 families. Each link pins the source revision. Commit dates describe documentation history. A snapshot can postdate the chain observation. Roles can include dependencies, tokens, test entries, libraries and superseded contracts. Registry status and implementation fields reflect the project file only.

- Poly, Euler V1 and Nomad use Ethereum documentation or configuration snapshots. Kelp, Compound V2, Balancer and LI.FI use selected historical entries including deprecated tasks and named facet versions. Repeated roles can have different addresses. Identical references can be collapsed to a representative commit.
- Saddle and 88mph use distinct deployment artifacts across first-parent history. Origin, Abracadabra, Vesper, Sushi and Bancor use the available mainnet deployment files. Beanstalk and Notional use SDK or configuration addresses. These lists can omit factory children, upgrades, older releases and other repositories.

[Contracts](contracts.csv) covers 1,798 unique addresses including routed targets. Ethereum mainnet eth_getCode at block 26,392,435 agreed between eth.drpc.org and mainnet.gateway.tenderly.co for all addresses. Runtime hashes use Keccak-256. Six addresses returned 0x. Of the 1,792 with code, 567 matched a Sourcify runtime with a match or exact_match designation. Those rows carry the direct ABI reference. 170 addresses matched unmodified deployment artifact runtime bytes, including 34 also matched through Sourcify. The union is 703 addresses. No metadata, link or immutable substitutions were used here. Byte equality alone cannot establish authorship or audit coverage.

A project interface comes from its linked ABI even if the runtime differs or the address is a proxy. A direct interface describes the contract at that address. Neither resolves delegated behavior by itself. Missing data means unknown. Registry interfaces cover named ABI functions only. Three nonstandard library entries at Balancer ManagedPoolAmmLib could not be decoded. Signature counts exclude internal functions and do not measure coverage.

[Routing](routing.csv) preserves 105 matching eth_call returns from both providers. Replay the destination and calldata at the row's block. The Euler V1 [module IDs](https://github.com/euler-xyz/euler-contracts/blob/6d1d7d11fc6cc74a92feded055315e562eaf9cb8/contracts/Constants.sol) were checked at blocks 16,815,366 and 26,392,435. Nomad beacon reads used blocks 15,253,305 and 26,392,435. The 71 nonzero responses include repeated targets. Both providers agreed on target code hashes at each indicated height. Zero returns are preserved. These observations do not give a complete timeline or transaction-specific attribution.

## Compare historical code

[Block boundaries](boundaries.csv) select the block just before midnight UTC on the date of each family's anchor incident. Both providers returned matching block numbers, hashes, timestamps and parent links. [Historical comparisons](historical.csv) join each family and address to eth_getCode at that height. Repeated incidents need their own time checks.

Of 1,812 distinct family and address pairs, 781 had equal nonempty runtime hashes at both blocks, 1,025 had code only at the later block and six had no code at either block. For 61 pairs, at least one artifact for that address also matched the earlier runtime. None of these counts imply equivalent storage or configuration. All listed LI.FI and 88mph addresses lacked code at the earlier boundaries. Earlier deployments and any same-day changes remain open.

## Implementation history

The [493 EIP-1967 checks](implementation-slots.csv) cover rsETH registry addresses and entries with a proxy label or an implementation field, where code was present. Both providers agreed on eth_getStorageAt for the standard implementation slot and eth_getCode at every nonzero target. There were 396 nonzero results. Matching catalog references require both target address and runtime hash.

Of [323 pairs with a target](implementation-history.csv), 17 changed between nonzero addresses (16 Vesper and one Origin), 56 returned the same address and 250 had an address at just one boundary. All 40 Kelp pairs with nonzero results returned the same address at both reads. A zero slot cannot rule out other upgrade mechanisms. Equal endpoints cannot rule out intermediate changes. These checks do not attribute an incident to a contract or firm.

## Review Code4rena scope files

The [17 contest snapshots](contest-sources.csv) resolve all 365 [published paths](../contest-files.csv). There are 310 direct paths, 54 pinned submodule paths and one correction. The [June Panoptic README](https://github.com/code-423n4/2024-06-panoptic/blob/b12fa6dfebffe03b98463eb6dce302829e3882cd/README.md#L182) confirms MetadataStore.sol where scope.txt repeats the extension. The [contest table](../contests.csv) links the organizer and report. A repository snapshot links the listed source and scope. It cannot establish the precise revision reviewed throughout a contest.

Join by fileSha256 to [3,316 source definitions](contest-functions.csv) in 313 distinct files. Solidity parser 0.20.2 (@solidity-parser/parser) extracted function definitions, including interface declarations, internal methods, constructors and fallback functions. Parameter spellings are source text. Public state variable getters and inherited members are not expanded. These counts are separate from ABI totals.

[File matches](contest-identical.csv) compare unnormalized UTF-8 source content against the 49 preserved builds. Three distinct files appeared in five bundles across Kelp and Gondi. A matching dependency can be unused in the deployed runtime. No deployment or audit credit follows from the file hash alone.

## Beanstalk audit revisions

Five [rehash-verified reports](beanstalk-reports.csv) from Trail of Bits and Halborn document ten review targets or follow-ups. All postdate April 17, 2022. The two Trail of Bits targets separate assessment and remediation. The Halborn Sunrise review covers changes between revisions. Silo V3 includes additional focused changes, while the integration assessment has distinct Beanstalk and Basin targets.

The [file index](beanstalk-files.csv) records exact paths, expansions of directory wildcards and candidate basename matches within production sources. Among 65 records, 63 resolve to files. MetadataImage.sol is missing at the first Silo V3 revision and present at the later metadata revision. Basin's GeoEmaAndCumSumSmaPump.sol differs in spelling from the source tree's GeoEmaAndCumSmaPump.sol. Both discrepancies are retained. The [source definitions](beanstalk-functions.csv) span 63 distinct files, using the same parser as the contest table. The presence of a function in a listed file does not prove that the firm reviewed that function, especially for change-only assessments.

## Check the index

Run from this directory with Python 3. The first command checks local links between tables, builds, functions, report identities and runtime comparisons. The second exports one build with defining source lines where available and direct node references from the build. Supplemental file comparisons remain separate. Neither command reruns RPC or PDF verification.

```sh
python3 verify.py
python3 verify.py euler-v1-etoken > /tmp/etoken.csv
```
