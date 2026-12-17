# StakeWise V3 Ethereum core

Draft build 90 adds ten direct contracts and 139 callable entries. [Contracts](contracts.csv) gives counts and runtime hashes. [Functions](functions.csv) traces each selector to a deployed file, source span, report page and compared revision.

## How to select and scope a protocol

1. Rank by positive Ethereum TVL from [DefiLlama](https://api.llama.fi/protocols). Check the per-protocol responses and adapter against official deployments. TVL is a discovery signal only.
2. Enumerate official addresses and decide which product each serves. Require verified Solidity sources and resolve proxy implementations and linked libraries. Read Ethereum code, slots and relevant getters on two providers at the same block. Compile the matching sources and check ABI completeness.
3. Hash the original PDFs. Distinguish review revisions from fixes and check explicit files, repository rules and exclusions. Compare each defining file with its reviewed Git blob, including inherited library files under separate evidence. Keep the whole-build assessment separate.
4. Export the website statuses and check all four groups. Revisit apparent gaps, inspect commit roles and have a second reviewer verify citations and differences before integration.

## Selection and limits

On 2026-12-17, StakeWise V3 ranked 46 among 1,546 positive Ethereum entries in the snapshot at approximately $480.1 million. See [screening](screening.csv). The [adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/main/projects/stakewise/index.js) Ethereum factory value matches VaultsRegistry in the [official registry](https://github.com/stakewise/v3-core/blob/513fa34fe17e001c0c20e33d3e99feffb01d5d09/deployments/mainnet.json). The protocols response SHA-256 was `a3a5ecf86232c3f6c0a86d4787c82bb2bb09a53646a5f3350c14fa2d0c21ecff` and adapter SHA-256 was `3fc470ed233ea4164718f58c67aaea6418aaee8aed5bb5a2664214c7bf92105b`.

[Deployment inventory](deployments.csv) records all 34 registry entries. The ten covered contracts have exact Sourcify runtime matches. Ethereum dRPC and MEV Blocker agreed on 34 reads at block 26,392,435. The [second check](live-check.json) reproduced all ten runtime hashes at block 26,649,373. Vaults created by factories require additional discovery. OsTokenRedeemer links [ExitQueue](https://eth.blockscout.com/address/0x723399c5a3503a53af1bdf89bda7d6d1025cab97) with only partial verification found. Its 42 entries remain outside this build.

## Report scope and status

[Report inventory](reports.csv) records the eight project PDFs. Sigma Prime June 2024 page 4 defines the revision and third-party exclusion. Page 20 names all contracts. DepositDataRegistry matches the fix endpoint but differs from the initial review. ABDK page 14 links the original tree and lists four token files used here. Their import differences remain outside normalized matching. OpenZeppelin Contracts 5.0 pages 6–7 supply separate phase-specific evidence for inherited code.

| Website group | Entries | Failed | Unavailable |
| --- | ---: | ---: | ---: |
| Same code | 105 | 0 | 0 |
| Earlier version | 34 | 0 | 0 |
| Code not confirmed | 0 | 0 | 0 |
| No report found yet | 0 | 0 | 0 |

The 34 earlier-version rows come from DepositDataRegistry (9) and four OpenZeppelin files (25). A difference in the defining file does not establish that every function changed. No entries were unchecked. The strict scope mapper found no single primary report proving the entire deployed build. The registry revision did not yield a reproducible reviewed build. Whole-build coverage remains unproven for all 139 entries.

## Verification

Run npm run check and npm run verify from the evidence root. Both passed for the release with 90 builds, 99,589 callable entries and 158,974 nodes. Against 71d13fc the prior index rows and release file hashes are unchanged except for the aggregate index and catalog manifest.

Follow the [website checks](../81-85/CHECKS.md) with the #50 checker registrations in place, then apply checker-registration.patch and merge the documents in commit-roles.json into the roles fixture. Export stakewise with the Part 2 Vitest harness. All four group checkers passed on this export, as did 21 positive contract/file checks and 34 historical role fixtures. Independent file review verified all three cited PDF hashes, the 20 file bindings and five normalized differences. No paid discovery calls were made.

Full historical website checks, cross-export comparison and integration remain open. This branch is a draft on #50.
