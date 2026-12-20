# Ethereum incident review

See the [protocol inventory](protocols/README.md) for version, contract, function and firm lookups across the full incident list.

**Draft only.** The [350 records](incidents.csv) follow the order of the [original Ethereum queue](https://github.com/ProofOfAudits/poa-evidence-repo/blob/352d7bb6d1678be3c3525751d956ca5fcf707935/drafts/ethereum-incident-review/incidents.csv), excluding Hedgey. There are 319 distinct labels, including aliases, products and repeat incidents. Three builds cover six addresses with 121 callable functions. No release is requested.

## December 11–20 UTC intake

The [DeFiLlama feed](https://api.llama.fi/hacks) lists 22 incident records in the 10 calendar days ending December 20. Eighteen target apps, three target chains, and one is a centralized exchange key-compromise report. Eight list Ethereum. Six were already queued as Auric Network, TokenWorks, Flex, Ammalgam DLEX, PoolTogether V3 and NiftyConnect. The existing Panoptic V1.1 record is separate from the December 19 V2 report.

| Added incident | Ethereum deployment evidence | Audit evidence |
| --- | --- | --- |
| Panoptic V2 · Dec 19 | 29 live addresses associated with the published deployment manifests, including 27 Sourcify runtime matches with 480 callable ABI entries | The Obsidian report's scope on page 2 distinguishes full from partial files. The Nethermind report on page 3 limits its assessment to the Uniswap V3 integration and lists initial and final commits. |
| Gala Bridge · Dec 18 | The published adapter address and its observed ERC-1967 implementation both match verified source, with 39 callable ABI entries across the pair | A reviewed audit revision for the bridge remains unconfirmed. |

[Tenderly and PublicNode observations at Ethereum block 26,670,972](recent-ethereum-deployments-2026-12-20.json) record the canonical sources, report digests, routing and registry results. The block follows both incidents. Panoptic market enumeration, two source matches, incident-time deployment mapping and the four function audit-status checks remain open.

## Continuation for the other 345 records

The [deployment and compilation pass](continuation/README.md) tracks all 345 records in [queue order](continuation/remaining.csv). Its isolated catalog contains 14 additional product builds across eight records. They are separate from the three earlier builds in the release candidate. These are partial deployment snapshots. See the continuation for boundaries and unconfirmed attribution.

## Initial report review

| Stage | Incident records |
|---|---:|
| Draft Ethereum builds, scope review still open | 3 |
| Report scope notes only | 41 |
| Candidate PDF documents only | 100 |
| Directory links only | 33 |
| Contest or secondary leads only | 11 |
| Web leads only | 5 |
| No verified audit link in the sources checked | 155 |
| Total | 348 |

Each record appears at its most advanced stage. The initial 345 without a build include repeated incidents and projects with unresolved Ethereum attribution. A missing link does not establish that a project was unaudited. The feed's language also needs checking. Yearn yETH reports cover Vyper and Flex lists both Vyper and Solidity.

The 60 scope rows cover 48 distinct PDFs across 44 records, including the three builds. The full inventory has 470 distinct PDF hashes. Before crediting a firm, establish the incident's Ethereum contract and historical implementation, compare the reviewed files and revision against that source, then check dates, exclusions and any limits on remediation review. A published review after an incident cannot establish earlier coverage by itself. For example, [Cork’s current page](https://docs.cork.tech/smart-contracts/audits) describes later Phoenix versions and leaves the V1 question open.

## Reading the evidence

| File | Contents |
|---|---|
| [Functions](functions.csv) | Defining contract, file, signature, Ethereum address, draft status and report page for each new function |
| [Reviewed scope](report-scopes.csv) | Manually checked report references with scope boundaries, PDF page numbers, dates, hashes and separate code versions |
| [Incident queue](incidents.csv) | One row per incident, its review stage and what remains open |
| [Audit links](audit-links.csv) | Directory references linked by DefiLlama ID or exact name. Names alone require confirmation |
| [Report leads](report-leads.csv) | Potential documents for individual queue numbers, including name searches. Same-name projects and different versions can appear |
| [Documents](documents.csv) | Deduplicated SHA-256 inventory. Unconfirmed publisher names and hash-like strings require reading the report |
| [File mentions](file-mentions.csv) | Navigation aid to PDF pages containing both scope terms and Solidity names. Exclusions and unrelated findings can also appear |
| [Web leads](web-leads.csv) | 144 additional references across 87 records. A blank hash means no PDF was verified at that link |
| [Appendix files](appendix-files.csv) | 337 printed Solidity path and digest pairs from seven Quantstamp reports. Includes tests and dependencies. These are transcriptions, with no deployment match implied |
| [Rekt references](secondary-sources.csv) | 64 possible article matches. Firm names here are secondary claims only |
| [Code4rena reports](contests.csv) | 55 distinct contests. Check the product and version before using a report |
| [Contest files](contest-files.csv) | 321 distinct contest and Solidity path pairs from scope.txt, linked to pinned lines. Some repeat across incidents. README-only and non-Solidity scopes require separate review |

For example, a Ronin Katana contest does not establish bridge coverage. A Sushi Trident report does not establish RouteProcessor coverage. The contest repository pin identifies the published scope list and may differ from the code deployed on Ethereum.

The queue joins the [DefiLlama incident feed](https://api.llama.fi/hacks) to the [protocol directory](https://api.llama.fi/protocols) and preserves the earlier [Rekt](https://rekt.news/leaderboard) leads. Search also covered public report repositories including PeckShield, Halborn, Trail of Bits, MixBytes, ABDK, Zellic, Guardian, Cyfrin and Sherlock. A folder link, similar name, publisher, file mention or coverage agreement alone confers no credit. Only explicit file or contract evidence belongs in the scope supplements. Blank links indicate gaps in this collection.

## 001 · Poly Network

[Rekt](https://rekt.news/polynetwork-rekt) · [Registry](https://github.com/polynetwork/dev-docs/tree/35a507308721001769fb4f13e7f42463427acda2/Core_Smart_Contract/Contract) · [Catalog routing](poly-routing.json) · [Historical reads](historical-routing.json) · [Report bindings](../../data/supplements/full-version-poly-bridge-core.v1.json)

At Ethereum block 26,392,435 the Ethereum rows in LockProxy.md, CCMP.md and CCD.md and their manager getter resolve to the following four direct contracts. The manager proxy is a getter-based router. Its name does not imply a delegatecall implementation. Separate swap, NFT, other chain and test deployments are outside this core build.

| Component | Ethereum address | Functions |
|---|---|---:|
| LockProxy | 0x250e76987d838a75310c34bf422ea9f1ac4cc906 | 13 |
| Manager proxy | 0x5a51e2ebf8d136926b9ca7b59b60464e7c44d2eb | 11 |
| Manager at the catalog block | 0x14413419452aaf089762a0c5e95ed2a13bbc488c | 23 |
| Data | 0xcf2afe102057ba5c16f899271045a0a37fcb10f2 | 23 |

At block 12,994,068 the manager was **0x838bf9e95cb12dd76a54c9f9d2e3082eaf928270**. Its runtime hash is recorded separately. Sourcify returned no source and Blockscout returned a server error. This earlier manager remains outside the build. Both October 2021 reports and the August 15 patch review postdate the August 10 incident. No pre-incident credit follows from them.

## 002 · Kelp

The MixBytes LRT-ETH scope lists staking contracts and interfaces. The available evidence does not establish scope over the bridge verification infrastructure implicated in the [incident](https://rekt.news/kelpdao-rekt). Keep this separate from any existing Kelp core coverage.

## 003 · Euler V1 EToken

[Registry](https://github.com/euler-xyz/euler-contracts/blob/6d1d7d11fc6cc74a92feded055315e562eaf9cb8/addresses/euler-addresses-mainnet.json) · [Routing reads](euler-routing.json) · [Halborn file comparisons](../../data/supplements/full-version-euler-v1-etoken.v1.json)

The registry's single modules.eToken entry, 0xbb0d4bb654a21054af95456a3b29c63e8d1f4c0a, is the implementation returned by the dispatcher for module 500000 at block 16,815,366, immediately before March 13, 2023 UTC. This build covers those 26 callable entries only. Dispatcher, market proxies, other modules and the replacement implementation 0xf376cf2d9c3c792197ef6ce8a87b97ad1242bcfc at the catalog block are excluded. The implementation is identified by its own runtime. Storage at a proxy is a separate question.

Halborn's [2021 revision](https://github.com/euler-xyz/euler-contracts/blob/bd4153487e3c5a66cbf291260c9819a6bcb565d0/contracts/modules/EToken.sol) predates [the later function addition](https://github.com/euler-xyz/euler-contracts/commit/85abe8d0986f97557159d26c5e79df6d78eccc53). Earlier file review does not show that the added function was audited. This V1 module is separate from the Euler Vault Kit.

The [EIP-14 proposal](https://forum.euler.finance/t/eip-14-contract-upgrades/305) lists the EToken change. The [July update](https://forum.euler.finance/t/eip-14-contract-upgrades/305/3) limits the cited Omniscia review to Chainlink and describes Sherlock review in progress. The [August update](https://forum.euler.finance/t/eip-14-contract-upgrades/305/5) mentions WATCHPUG under Sherlock. An exact reviewed file and revision for the deployed change remain unconfirmed.

## 004 · Nomad Replica

[Registry](https://github.com/nomad-xyz/config/blob/95881d0ed973e353a408abd141349c40ad39194d/production.json) · [Historical reads](historical-routing.json) · [Report bindings](../../data/supplements/full-version-nomad-replica.v1.json) · [Commit comparisons](nomad-commit-comparisons.json)

The five Ethereum replica routes in core.ethereum.replicas share one implementation, 0xb92336759618f55bd0f8313bd843604592e27bd8. Both provider reads at block 15,253,305 confirm its beacon result and runtime hash. This historical implementation build covers 25 entries, excluding the beacon, the five distinct proxy storage contexts and later upgrades. The addresses are enumerated in [deployment reconciliation](deployments.csv).

Quantstamp page 1 identifies revision 17f0557. The Version0.sol SHA-256 matches the signature appendix. The Replica.sol and NomadBase.sol hashes at that revision differ from the printed signatures. The deployed files also differ. Their 22 entries remain unresolved pending reconciliation. The report's existence cannot establish exact coverage.

## Release checks

Local manifest and catalog verification passed on the branch based on 9d4269a. No addresses overlap the 100 prior builds. The website exporter returned all 121 new functions. Draft groups have 33 matching normalized contract bodies, 45 earlier-file comparisons, 22 unresolved comparisons and 21 without established scope.

The full website export grew from 104,184 to 104,305 rows. All prior rows matched after canonical comparison. The 121 additions matched the isolated export. Address and signature checks against the candidate builds in PRs #46, #47, #55, #56 and #58 found no overlaps. Reconcile the catalog positions with #55 and #58 before activation. This batch contains three builds under one draft number.

The standard commit-role classifier marks the new report commits ambiguous. The original checks block all 78 matching or earlier-version results. A separate local test with [proposed roles](proposed-roles.json) passed 33 matching, 45 earlier-version and 21 no-report entries. That test flags the remaining 22 Nomad entries because a commit comparison is possible despite the appendix discrepancy. The proposals have not been adopted. This draft needs independent review, reconciliation of those hashes, review of missing deployment evidence and a fresh comparison after rebase. Resolve positions against earlier pending catalog PRs before any activation.

## December callable inventories

See the [Panoptic V2 and Gala Bridge callable inventories](december-callables/README.md) for the 639 checked functions, routed deployments and release gaps.
