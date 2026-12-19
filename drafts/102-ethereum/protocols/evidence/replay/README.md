# Ethereum deployment and report checks

[Latest Ethereum deployment and review checks](../history/README.md)

[Ordered queue](status.csv) · [Offline viewer](../../Ethereum-review.html) · [Previous snapshot](../versions/progress.csv)

All 345 records remain open for full history. This is an incident queue. Names can recur, and a related contract may belong to a different version, a token or a third party. The 195 prior records retain their earlier evidence classification. Nine of the other 150 have additional project or review leads. The remaining 141 lack that connection, including 46 with a related address that could be rebuilt. Searching the viewer for a reviewer also returns competition organizers.

## Ethereum code

[Links](links.csv) records how each address entered the queue. Across the 195 prior records, 131 have a rebuild in this pass. Across the other 150, 51 do. Count addresses once globally and once per record when reading the queue. Earlier checks can overlap.

[Builds](builds.csv) contains 257 distinct addresses. For each address the two providers dRPC and Tenderly returned identical code at the recorded block and at block 26,392,435, and empty code one block before the recorded block. The four transitions without Sourcify creation blocks were located by historical sampling. These observations cannot exclude intervening changes or earlier lifetimes. Transaction hashes come from the registry.

The compiler input came from the linked Sourcify chain 1 record. Solidity used the matching solc-js version with the recorded settings and either all sources or metadata sources. Seven builds used Vyper. Compare Keccak-256 of the deployed runtime with the local output after applying the registry transformations. In 77 cases the output matched directly. The other 180 used the adjustments listed per address, including metadata or deployment values. These are conditional reproductions. [Calls](calls.csv) records the 6,139 ABI entries checked against the registry by canonical signature, selector, mutability and outputs. Fallback and receive have no selector.

[Solidity inputs](files.csv) join by SHA-256 to [14,898 source definitions](definitions.csv) across shared inputs. The Solidity parser records source line ranges, including declarations, constructors and internal functions. Dependencies can contain functions outside the deployed target. Vyper coverage here is limited to the callable interface.

[Project lists](roles.csv) add 43 references. Of these, 42 have local rebuilds, including one address already in the sample. One older launch factory lacks reproduced source. Eight BT Finance addresses had the same code at the earlier block, while 16 BT Finance and all seven SharedStake addresses had no code there. USM and Unistreets are tentative name matches. Both sampled EIP-1967 implementation words were zero at every listed address. Other delegation schemes remain possible.

## Review boundaries

[16 reports](reports.csv) preserve the publisher links, PDF digests, reviewers, products, page references and revision evidence. The reports cover multiple versions and include later reviews. A revision can describe remediation. Never transfer review credit based on a name, deployment date or shared dependency.

- [BT Finance](bt.csv) contains 67 Solidity paths across three revisions cited by PeckShield. Bt.sol and StakingRewardsFactory.sol match individual inputs for 12 addresses in total. This comparison does not prove the full build was reviewed.
- [Revision files](report-files.csv) contains 211 Alpha Finance Solidity paths from available repository snapshots and 16 named Aztec files resolved by basename at the cited revisions. Check the original scope for exclusions. The internal Aztec rollup revisions and Alpha oracle pull request remain unresolved. [Source definitions](report-definitions.csv) indexes these archives and the BT snapshots by file hash.
- [Other leads](leads.csv) distinguishes Ammalgam's project statements from the [Wise Lending competition](https://github.com/code-423n4/2024-02-wise-lending/blob/958f754da50a401edce1b79d5c8cd81f76ed9712/README.md#L44-L87). The competition followed record 216. None of its [44 files](wise.csv) matched the Solidity input hashes here. [591 definitions](wise-definitions.csv) describe the contest files only.

- [dTRINITY’s audit index](https://docs.dtrinity.org/security/security-audits) lists five engagements across multiple modules. The [Hats Finance competition](hats.csv) names 39 paths. The linked sources and [308 definitions](hats-definitions.csv) come from the report snapshot. This is not proof of a reviewed commit, an Ethereum deployment or audit coverage of the incident contract. The five project entries include separate stablecoin work.

Run `python3 verify.py` for offline consistency checks. This checks the recorded comparisons and joins without contacting providers, compiling code or downloading reports. No new audit credit or production activation follows from this evidence.
