# Ethereum protocol audit associations

[Current Ethereum deployment and review evidence](../coverage/README.md) · [345-record ledger](../coverage/verification.csv)

[Queue](status.csv) · [Audit reports](reports.csv) · [Firm records](firms.csv) · [Scope files](scope.csv) · [Contracts and interfaces](contracts.csv) · [Implementation intervals](upgrade-bounds.csv)

Each report uses the existing Ethereum incident queue ID in the [protocol inventory](../../inventory.csv). One protocol record can link to multiple engagements. The firm ID identifies the audit provider across those engagements. ConsenSys Diligence uses its auditor registry ID. Quantstamp reuses the existing draft identity. DcentraLab Diligence and Sentnl have new draft firm records backed by their reports.

| Protocol | Review evidence |
| --- | --- |
| Dough Finance | DcentraLab Diligence named seven Dough V1 files and cited separate initial and fixes commits. The scope excludes implicit dependencies on external DeFi protocols. |
| Growth DeFi | ConsenSys Diligence reviewed Type 0, Type 1 and Type 2 gTokens at 761f0a7. The report explicitly excludes Type 3, its dependencies, non-Solidity files and the web application. |
| Pine Protocol | Quantstamp identified three repository revisions and supplied file digests for 14 contracts and two tests. |
| Unicly | Sentnl identified eight files. Seven printed hashes match files at commit 0bc5a62 in the public repository. UnicFarm.sol remains unresolved. The report gives no full reviewed commit. |
| Zoth ZeUSD | Hacken named 12 Solidity files, the audit revision and the separate remediation revision. The audit repository at the printed revision did not resolve. |

All five are related project reviews. The audit-to-incident deployment links are open. Dough, Growth DeFi and Pine archives at the printed audit revisions did not resolve through their report repository URLs. None of the 24 printed Pine and Unicly file hashes matched the Ethereum source inputs checked in the earlier catalog tables. Unicly's matching repository files are listed separately.

The Ethereum tracker contains 214 records with related evidence and 131 unresolved. All 345 remain open for full deployment history and exact audit-to-deployment coverage. The previous snapshot preserves its original counts.

The implementation table narrows the 72 nonzero transitions previously reported as intervals. It gives earliest and latest observed endpoints for each narrower interval. Storage was read on Ethereum mainnet at numbered blocks from Tenderly or dRPC. The optional confirmation column requires agreement at both endpoints across both providers. A narrowed interval can hide earlier changes or reversals. Some changes can occur within the same block.

The two archived providers agreed on adjacent endpoints for all 72 refined intervals. Both implementations and the two blocks are recorded in the table. These are block-level observations.

[Contracts](contracts.csv) adds three local runtime reproductions and links the existing Pine Token proxy. All four have empty code one block before the registry creation block and matching runtime at creation and the catalog pin, as returned by dRPC and Tenderly. [Interfaces](functions.csv) lists their 68 ABI entries. The Growth Token and Pine Token proxy are outside the printed scope. The Pine ControlPlane01 and Unic token share names with reviewed files, but their registry source bytes have different SHA-256 hashes from the report.

## Organization index

The [organization index](organization-index.csv) resolves published registry aliases to one identity and groups identical case-insensitive names from the draft. The [protocol audit index](protocol-audits.csv) links 746 evidence rows to 77 organization or reviewer identities across 167 queue records. It preserves each row's scope, revision and source where the earlier evidence provides them. Reports, related builds and project or competition leads retain their original relationship to the protocol. The index includes individual reviewers and contest organizers, and identifies names that have no registry classification.
