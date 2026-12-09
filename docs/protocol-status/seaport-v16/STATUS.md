# Seaport v1.6

Slot #79. Ethereum mainnet only. Verification block 26,392,435.

- Official starting registry: https://github.com/ProjectOpenSea/seaport/blob/HEAD/docs/Deployments.md
- Review in progress. Catalog publication requires a complete address and function inventory, pinned source, audit evidence, all four gates, and zero unchecked rows.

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
