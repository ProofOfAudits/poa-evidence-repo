# Ethereum deployment and review coverage

[Current Ethereum deployment and review evidence](../published/README.md) · [345-record ledger](../published/verification.csv)

[Ordered record ledger](verification.csv) · [Reports](reports.csv) · [Firm identities](organizations.csv) · [Deployment evidence](contracts.csv) · [Callable entries](functions.csv)

The ledger extends the previous 345-record Ethereum snapshot. FEG Token, Fegex, Auctus and Lixir Finance add related evidence to existing records. This brings the current total to 218 linked records and 127 unresolved. Lixir's project documentation names CertiK and HAECHI AUDIT. Its linked report attachments were unavailable. The exact audited revision and scope remain open there.

- OpenZeppelin named the Auctus review commit and the included directories and libraries. Fourteen scoped files were retrieved and hashed directly from that commit. The [scope list](new-scope.csv) also records the excluded Solidity files.
- SourceHat's 2021 FEG report names the Ethereum token address. The [report-date comparison](report-date-code.csv) records its runtime observed on the date stated in the report. The SmartDeFi report names five components in its amended scope. PeckShield separately identifies reviewed and fixes revisions for seven modules. Those module engagements span different versions and cannot be assigned to the Fegex incident by name.
- The [Auctus slot samples](aco-slot-samples.csv) use the custom slot declared in the verified factory proxy source. dRPC and Tenderly agreed on 84 block samples and four [adjacent-block changes](aco-transitions.csv) covering five observed implementations. The factory implementation present at the OpenZeppelin publication-date comparison block is identified separately. Equal or adjacent samples cannot reveal intermediate changes within one block.
- Nine deployments have matching registry and reconstructed runtimes. Seven addresses are new to the rebuild tables. Their ABI records list 115 callable entries, including fallback and receive entries where applicable. The corresponding [source inputs](compiler-files.csv) and [function definitions](definitions.csv) are indexed by file hash. Definitions also include the pinned Auctus review files.
- The [file comparison](scope-file-matches.csv) joins earlier and new report-scope hashes to compiler inputs linked to the same queue record. It found 21 evidence rows across Auctus, DODO AMM and SIR. All matches in this table are compiler inputs. A matching file can be a shared dependency and does not establish the version or full review coverage of a deployment.

The record ledger preserves the open questions for the 345 entries. The counts for compiled addresses include related deployments from earlier snapshots. The published auditor name and the deployed runtime are separate facts until a specific scope-to-runtime match is proven.
