# Seaport v1.6

Slot #79. Ethereum mainnet only. Verification block 26,392,435.

## Current state (2026-12-09)

The catalog build `seaport-v16-4e9c4ff4249fc46c` covers 4 contract entries and 67 callables. The website's `explorerSummaries()` shows 0 not checked. `npm run manifest`, `npm run check` and `npm run verify` pass. **Open:** SeaportNavigator and nine helper contracts cannot enter the build (see below), so this PR is not ready for Kiro.

Official list: [docs/Deployments.md at cb29ff3f](https://github.com/ProjectOpenSea/seaport/blob/cb29ff3fe46784761669a02daa7c990e3eb969a1/docs/Deployments.md) (sha256 `4151492b…f110`), lines 9 to 17.

| Address | Contract | In the build |
| --- | --- | --- |
| `0x0000000000000068F116a894984e2DB1123eB395` | Seaport 1.6 | Included (`seaport-v16`), Sourcify match, line 9 |
| `0x00000000F9490004C11Cef243f5400493c00Ad63` | ConduitController | Included (`seaport-conduit-controller`), line 10 |
| `0x00e5F120f500006757E984F1DED400fc00370000` | SeaportValidator | Included (`seaport-validator`), line 11 |
| `0x0000f00000627D293Ab4Dfb40082001724dB006F` | SeaportNavigator | **Not included, open.** It has no verified source on Sourcify or Blockscout. |
| 49 conduits created by the controller | Conduit | Included as instance class `seaport-conduit` (sample `0x5bc94f0d…`). Its static enumeration lists all 48 event-backed conduits plus the constructor conduit `0xf9ed144b…`. Each was read on two providers, and 49 of 49 have the exact sample runtime. |
| `0x00000000000000ADc04C56Bf30aC9d3c0aAF14dC`, `0x00000000000001ad428e4906aE43D8F9852d0dD6`, `0x0000000000000aD24e80fd803C6ac37206a45f15`, `0x00000000000006c7676171937C444f6BDe3D6282`, `0x00000000006c3852cbEf3e08E8dF289169EdE581` | Seaport 1.5, 1.4, 1.3, 1.2, 1.1 | Not included: these are separate earlier releases (`notIncluded`) |

Contracts called by the included code, and helpers of the Navigator, that are **not included (open)**:

- Navigator helpers: RequestValidator `0x1bad6f35…`, CriteriaHelper `0x446abb94…`, ValidatorHelper `0x9a32df76…`, OrderDetailsHelper `0xa096754b…`, FulfillmentsHelper `0x78c3d751…`, SuggestedActionHelper `0xde93a735…` and ExecutionsHelper `0x31646e76…`.
- Validator helpers: ReadOnlyOrderValidator `0x5345fc1b…` and SeaportValidatorHelper `0xb9e372e5…`.

Why they are open: the catalog pipeline (`prepare-catalog-collection.mjs`) accepts only a Sourcify snapshot or a Blockscout verified source. On 2026-12-09 both returned nothing for these ten addresses: Sourcify answered 404, and Blockscout reported them as unverified. The [helper source inventory](./helper-source-inventory.json) and [creation receipts](./helper-deployment-creation-review.json) show that the official source rebuilds to their creation code. Adding them needs either a Sourcify verification submission, which the brief forbids for this session, or pipeline support for a GitHub-source rebuild, which is a change to the website repository. The owner has to decide which. Together they hold 34 callables: Navigator 11, Navigator helpers 7, ReadOnlyOrderValidator 1, SeaportValidatorHelper 15. No status is claimed for them. The [audit search](../../../data/supplements/full-version-seaport-v16-audit-search.v1.json) already records that no report names their files.

### Four statuses (website `explorerSummaries()`, 67 callables)

| Status | Count | Defining files |
| --- | ---: | --- |
| Audited, same code | 14 | `contracts/conduit/ConduitController.sol` (14). Its normalized statements equal the Code4rena 2023-01 reviewed file at `5de7302b`; only the pragma and line wrapping differ. The contest assumed that only Seaport v1.2 would be added as a channel, and the binding note says so. |
| Audited earlier version, code changed | 23 | `src/lib/Consideration.sol` (18, 19 changed statements) and `src/lib/ReentrancyGuard.sol` (1, 106) against `contracts/lib/*` at `5de7302b`. `contracts/conduit/Conduit.sol` (4) differs by one statement: the deployed Seaport 1.1 source reverts with `InvalidERC721TransferAmount()`, the reviewed file with `InvalidERC721TransferAmount(item.amount)`. |
| Audit found, code not confirmed | 0 | |
| No report found yet | 30 | `contracts/helpers/order-validator/SeaportValidator.sol` (30), recorded in the audit-search file |
| Not checked | 0 | |

Evidence:

- Scope document: the [Code4rena 2023-01 contest README at 89cac588](https://raw.githubusercontent.com/code-423n4/2023-01-opensea/89cac588aefd5b9cdc77cf0c275101e3a492451c/README.md), sha256 `ff812e4e…f80e`, quoted at the scope-table lines. The reviewed commit is the contest repository's seaport gitlink `5de7302bc773d9821ba4759e47fc981680911ea0`, and the published report (`3896eb89…488f`, dated 2023-03-21) links its findings to that revision.
- Comparisons are normalized: comments, whitespace, pragma and line wrapping are ignored.
- Searched with no hit for SeaportValidator or the helper files: Trail of Bits (`01c33d03…260b`), Code4rena 2022-05 (`dad3177e…3861`), Spearbit v1.2 (`9ac564d3…c252`), Code4rena 2023-01 report and README, the trees at every stated review commit, the seaport, seaport-1.6, seaport-core and seaport-types repositories (none has an audits folder; the README "Audits" section is the index), the trailofbits/publications and spearbit/portfolio archives, and a web search.

Files: `scripts/catalog-sources/seaport-v16.json`, `data/catalog/seaport-v16-4e9c4ff4249fc46c.json`, `data/catalog/pinned-state-seaport-v16-2026-12-09.json`, `data/catalog/reports/seaport-v16-code4rena-2023-01*.json`, `data/supplements/full-version-seaport-v16.v1.json`, `data/supplements/full-version-seaport-v16-audit-search.v1.json`, `data/supplements/candidates/seaport-v16-code4rena-2023-01-scope.json`.

## Earlier draft notes

- Official starting registry: https://github.com/ProjectOpenSea/seaport/blob/HEAD/docs/Deployments.md

## Pinned deployment inventory

Official registry: https://github.com/ProjectOpenSea/seaport/blob/cb29ff3fe46784761669a02daa7c990e3eb969a1/docs/Deployments.md

- The Ethereum product inventory starts with Seaport v1.6, the shared ConduitController, SeaportValidator, and SeaportNavigator. Two providers returned matching runtime for all four. Seaport versions 1.1–1.5 are separately listed releases.
- The controller emitted 48 creation events by the pinned block. Its constructor created a separate zero-salt conduit. Two RPC providers confirmed all 49 deployments share one runtime hash. Sourcify’s on-chain bytecode for Seaport and SeaportValidator matched the two-provider pinned runtime. Neither source lookup returned the Navigator ABI, so the published helper source must be compiled and matched before counting its functions.
- The upstream README lists public reports for Seaport 1.0 and 1.2. Evidence for 1.6 requires exact defining-file comparisons and a separate check for reports on version 1.6 or its helpers.
- Report index: https://github.com/ProjectOpenSea/seaport/blob/cb29ff3fe46784761669a02daa7c990e3eb969a1/README.md#audits

The two RPC providers returned identical runtime for every address in this table. [The receipt](./pinned-deployments.json) records SHA-256 of the decoded runtime, route reads, and signatures obtained where the explorer provided an ABI. ABI counts are for each listed address and can include overlapping or delegated surfaces. They are not catalog totals.

| Contract or observed route | Address | Runtime bytes | Explorer ABI functions |
| --- | --- | ---: | ---: |
| Seaport | `0x0000000000000068F116a894984e2DB1123eB395` | 23981 | 18 |
| ConduitController | `0x00000000F9490004C11Cef243f5400493c00Ad63` | 8820 | 14 |
| SeaportValidator | `0x00e5F120f500006757E984F1DED400fc00370000` | 23370 | 30 |
| SeaportNavigator | `0x0000f00000627D293Ab4Dfb40082001724dB006F` | 16901 | Unavailable |

The function catalog and active release are unchanged. No four-status classification or independent sign-off is claimed for this draft.

## Audit scope for publication

The upstream audit index cites reviews of Seaport 1.0 and 1.2. A file from those reports qualifies for the v1.6 audit scope only after its scope citation, reviewed commit, and deployed defining source are compared. A matching runtime across the 49 conduits establishes one deployed runtime group. Report scope still needs to be established for that group, the v1.6 core, and the helpers.

[The conduit scope comparison](./conduit-audit-scope.json) cites PDF page 11 of the Trail of Bits report. The report ties both Conduit and ConduitController to the fuzz-testing commit. A compiler rebuild of the representative conduit matched executable bytes for the group of 49. Both defining files differ from the tested version after normalization. The report treats manual review as a separate commit.

[Trail of Bits report](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf)

[Callable audit scope by contract, signature and selector](./CALLABLE-AUDIT-SCOPE.md).

The [core and validator source maps](./core-validator-source-maps.json) verify the exact pinned runtime via Sourcify and resolve the Solidity definitions of 19 Seaport and 30 SeaportValidator callables. The v1.6 Consideration file differs from the older manual-review file after normalization. Navigator source verification and later audit scopes remain open.

The [Code4rena v1.2 comparison](./seaport-v12-audit-scope-comparison.json) binds the official contest scope to its Seaport gitlink. The scope includes contracts/lib/. At its reviewed commit, that directory contains Consideration.sol and ReentrancyGuard.sol. Their deployed v1.6 definitions differ from the reviewed files after normalization. This maps the prior scope to all 19 Seaport core callables. Navigator verification and current-version helper scope remain open.

## Navigator deployment and newer conduit scope

A rebuild of the official historical SeaportNavigator source matched the complete Ethereum deployment creation code from transaction e6fda3fc2403f1c055be3f2680fe1463a3206d31994471d4624b0f06d2fa3dbe and the pinned runtime outside compiler-reported immutable ranges. The [Navigator source match](./navigator-source-match.json) identifies all 11 callables. The seven helper addresses were independently read from their getters on two providers and matched the constructor arguments. Helper function inventories and the associated audit scopes remain open.

The [Code4rena v1.2 comparison](./seaport-v12-audit-scope-comparison.json) now covers both conduit files. ConduitController has zero normalized statement differences at the v1.2 contest pin. Conduit has two normalized statement differences. The contest assumed that only Seaport v1.2 would be added as a channel, which limits any deployment-level audit claim for the v1.6 integration. The earlier Trail of Bits report describes fuzz testing for the conduit commit.

The [helper source inventory](./helper-source-inventory.json) confirms bytecode matches for the seven Navigator helpers and two Validator helpers, outside compiler-reported immutable ranges. These contracts add 23 callable entries to the review. No release status is inferred from the source match. Public scope citations remain open for the Navigator, Validator, and their helpers.

The [historical review tree search](./helper-report-tree-search.json) checked all 11 Navigator and Validator source filenames against the stated Trail of Bits manual and fuzz-testing commits, the Spearbit v1.2 commit, and the Code4rena v1.2 contest gitlink. None of those names occurs at those pins. The four older reports therefore provide no file-level credit for the 64 Navigator, Validator, and helper callables. The search for a later report remains open.

The [2022 Code4rena evidence check](./code4rena-2022-helper-tree-search.json) examined five full source trees referenced by the published report. None contains any of the 11 exact Navigator or Validator source filenames. This is a search of the published historical references. The report links do not establish a reviewed role for every linked commit, and later helper coverage remains open.

The [helper creation receipts](./helper-deployment-creation-review.json) reconstruct all nine helper deployments. Two Ethereum RPC providers agreed on the transaction input and receipts. The decoded CREATE2 inputs reproduce the nine deployed addresses, and the compiled creation bytes match each input exactly. Etherscan shows the nine helper sources and Navigator as unverified. OpenSea's 1.6 release announcement links no audit, and none of the 11 helper or validator source filenames appears in the complete tree at OpenSea's separately labeled 2022 audit commit. Later report citations remain open for the 64 callable entries.

The [conduit completeness receipt](./conduit-completeness.json) reconciles all 48 event records directly against both Ethereum RPC providers. The pinned controller nonce is 50, which matches its initial nonce of one, the constructor CREATE2, and the 48 event-backed CREATE2 deployments. The constructor conduit has the same runtime as the other 48, so the contract inventory gains one address and the shared callable table stays at 101 rows.
