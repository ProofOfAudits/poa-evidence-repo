# Published deployment and review evidence

[345-record ledger](verification.csv) · [Audit reports](reports.csv) · [Named scope](review-scope.csv) · [Firm identities](organizations.csv)

This pass adds related evidence to six existing Ethereum records. The current ledger has 224 linked records and 121 unresolved. Full deployment history and exact coverage remain open. The tables use the existing protocol queue IDs.

| Record | Evidence added |
| --- | --- |
| Lazy Summer Protocol | ChainSecurity lists 29 files across three review groups. The pinned mainnet manifest and three vault configurations identify 57 distinct addresses. Fifty-five reproduced from compiler inputs. The printed audit commits were unavailable in the public deployment repository. |
| MainnetSettler | Eight 0x engagements preserve the stated scope and revisions. Historical reads of the official registry record feature IDs 2–5 at three blocks. The exact incident address and correspondence to a reviewed commit remain open. |
| Vowcurrency | Hacken lists four VSC files and two commits in the September 2024 final report. The earlier incident's token runtime was separately rebuilt. The later review does not name that ERC-20 in scope. |
| Numbers Protocol | CertiK's 2022 report lists three flattened files at a pinned commit. All three retrieved files match their printed SHA-256 checksums. The NUM token deployment and bridge incident still need review attribution. |
| Reddio RedSonic | Salus Security lists 52 EVM bridge files and their SHA-1 checksums. RedSonic incident coverage remains open. |
| Libertify | An indexed Hacken report page gives two revisions and seven files in the initial scope. The original PDF download and source archives were unavailable. The excerpt is recorded separately. |

The [deployment table](deployments.csv) records 73 distinct published or registry addresses. [69 runtimes](contracts.csv) were reproduced locally and matched the pinned bytecode. Both providers returned matching runtimes at creation and at the catalog block and empty code one block before creation. These samples cannot exclude intervening changes. [Provider observations](runtime-observations.csv) · [2,231 callable entries](functions.csv)

The [Settler reads](settler-registry.csv) used the registry's ownerOf and prev functions. Both providers agreed on 15 results. Eight historical calls reverted on both endpoints and one lacked agreement. The documented Shanghai AllowanceHolder had no code at the historical catalog pin.

[Retrieved files](review-files.csv) lists 57 rows at printed audit revisions. [Function definitions](source-definitions.csv) indexes these files and compiler inputs by hash. No retrieved audit file matched a compiler input byte-for-byte in these newly checked deployments. The [Libertify excerpt](report-excerpts.csv) and [unresolved Pennysia lead](unresolved-leads.csv) preserve the source limitations.

Ourovoros and Bailsec have new draft firm records. The other engagements reuse existing identities.
