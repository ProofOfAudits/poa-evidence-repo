# Ethereum implementation history and audit evidence

[Current Ethereum audit associations](../associations/README.md) · [345-record status](../associations/status.csv)

[All 345 records](status.csv) · [Viewer](../../Ethereum-review.html) · [Prior snapshot](../replay/status.csv) · [Report index](reports.csv)

This pass preserves all 204 previous links and adds five review links among the remaining 141. The 136 unresolved cases include possible namesakes and other products. A single project can have multiple incident records. All 345 remain open for complete version history and exact incident attribution.

The new build comparisons reach 119 records, including 102 from the original 204 and 17 from the 141. Across this pass and the earlier rebuild tables, 1,081 distinct addresses have a matching runtime. A dependency, shared proxy, token or third-party adapter can appear on several records. These counts do not measure the number of protocols audited.

## How to check a record

1. Look up the queue number in [status](status.csv). The two organization columns include reviewers of other versions and competition organizers. The [21 incident articles](incident-sources.csv) are secondary research for 19 records. Titles and dates may refer to a related event. Publication alone earns no audit credit.
2. Follow [links](links.csv) to [builds](builds.csv) and [observed code](runtime.csv). A slot records an address, and a runtime comparison checks its code. An empty block on a report link refers to the [separate report observations](report-addresses.csv). The catalog pin here is Ethereum block 26,392,435. Earlier incident comparison blocks can differ from the incident transaction block.
3. Look up [callable entries](calls.csv) by address and [source inputs](files.csv) by path. SHA-256 joins identical files to [source definitions](definitions.csv), including constructors, declarations and internal functions. Solidity input files can contain functions outside the target. Vyper has callable coverage only. The viewer loads long lists when expanded.
4. Read the review's scope and exclusions before associating it with any deployment. [File and program references](references.csv) include names in scope discussions, including possible exclusions. [Revision files](revisions.csv) are the available named files retrieved at printed revisions. [Identical target files](identical.csv) give byte-for-byte SHA-256 matches to earlier references. Many are shared proxies. None of those file matches establishes complete audit coverage.

## Runtime checks

[809 builds](builds.csv) use the chain 1 Sourcify record linked on each row. Solidity used matching official compiler versions, validated against the published binary digests, with standard JSON settings and all or metadata-listed source inputs. Vyper used matching release compilers. The comparison uses Keccak-256 of deployed bytes, with the recorded transformations applied when listed. Canonical input types, selector, mutability and output types were compared with the registry ABI. Selectorless fallback and receive entries are included.

Every address had empty code one block before the registry creation block. Its observed code at creation and at the pin matched the registry runtime hash. The 799 runtime matches include 256 direct matches and 543 conditional matches using declared adjustments such as immutables and metadata. The 21,466 callable entries exclude ten older Vyper builds whose output matched only a prefix of deployed code. No trailing bytes were assumed correct. The 41,778 Solidity definitions are indexed once per unique file and also include the review snapshots.

[Slot observations](slots.csv) record the EIP-1967 implementation word at 2,556 points across 346 proxies. The sample includes previous observations, intermediate blocks and comparison reads. Results identify 260 distinct nonzero targets. Each row lists the RPC source or earlier table. Provider pairs indicate agreement. A single provider label identifies a single archived observation. A blank runtime is unresolved, and 0x means no bytecode at that block. The target match flag refers only to this pass.

[Observed differences](changes.csv) include 94 zero-to-address intervals and 102 nonzero target changes across 58 proxies with multiple nonzero targets. Of the 102, 30 have adjacent block observations. The other 72 are bounded intervals. Multiple switches can occur inside a single interval. Unchanged endpoints cannot exclude changes in between, a beacon, other routing mechanisms or an earlier lifetime.

## Review limits

The [33 record links](reports.csv) refer to 31 distinct documents for 15 queue records. Conic has two incident records. PDF locators count pages from one, including the cover. Version references can include earlier reviews, remediation and rechecks. The publisher's report controls the scope. No report text or contract source is redistributed.

| New link | Evidence and unresolved question |
| --- | --- |
| 48 · TermFinance Vaults | Runtime Verification covered insertion and removal properties in three files. The yAudit review and recheck list seven and six files respectively. Which commit ran at the incident remains open. |
| 84 · Onyx V2 | PeckShield listed four Ethereum deployments for staking and governance in a later report. Its DAO registry review is Sepolia-only and excluded from mainnet observations. Neither establishes coverage of V2 lending. |
| 120 · Limit Break | Zokyo named four Payment Processor files at 0e29e681. The private or unavailable snapshot prevents a complete file comparison. |
| 214 · FutureSwap | OpenZeppelin reviewed V2 contracts recursively, excluding Migrations.sol and mocks. The matching deployment version remains unresolved. |
| 222 · Curve LlamaLend | MixBytes named lending and stablecoin scopes separately. The 36 linked Vyper files were retrieved from the revisions embedded in the PDFs. Report addresses are listed separately from file matches. |

The Curve and Onyx reports identify 76 Ethereum addresses. All had equal runtime hashes at the earlier and pinned blocks. Local compilation reproduced 50, ten had differing bytes and 16 lacked a completed rebuild. This does not establish that the earlier block represents the audit date. The Summer.fi automation and modular actions reviews are separate from Lazy Summer. The Firetoken and Scroll name matches remain unconfirmed. These three records stay unresolved.

Run `python3 verify.py` to check stored joins, hashes across tables, address counts, callable counts and transition intervals. This offline check does not rerun the network reads, compilers or report downloads. No new production or same-code audit attribution is requested.
