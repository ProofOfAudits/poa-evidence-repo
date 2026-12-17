# StakeWise V3 Ethereum core

Draft build 90 adds 25 direct contracts, five vault proxies and their five implementations, with 454 callable entries. [Contracts](contracts.csv) gives counts and runtime hashes. [Functions](functions.csv) traces each selector to a deployed file, source span, report page and compared revision.

## How to select and scope a protocol

1. Rank by positive Ethereum TVL from [DefiLlama](https://api.llama.fi/protocols). Check the per-protocol responses and adapter against official deployments. TVL is a discovery signal only.
2. Enumerate official addresses and decide which product each serves. Require verified Solidity sources and resolve proxy implementations and linked libraries. Read Ethereum code, slots and relevant getters on two providers at the same block. Compile the matching sources and check ABI completeness.
3. Hash the original PDFs. Distinguish review revisions from fixes and check explicit files, repository rules and exclusions. Compare each defining file with its reviewed Git blob, including inherited library files under separate evidence. Keep the whole-build assessment separate.
4. Export the website statuses and check all four groups. Revisit apparent gaps, inspect commit roles and have a second reviewer verify citations and differences before integration.

## Selection and limits

On 2026-12-17, StakeWise V3 ranked 46 among 1,546 positive Ethereum entries in the snapshot at approximately $480.1 million. See [screening](screening.csv). The [adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/main/projects/stakewise/index.js) Ethereum factory value matches VaultsRegistry in the [official registry](https://github.com/stakewise/v3-core/blob/513fa34fe17e001c0c20e33d3e99feffb01d5d09/deployments/mainnet.json). The protocols response SHA-256 was `a3a5ecf86232c3f6c0a86d4787c82bb2bb09a53646a5f3350c14fa2d0c21ecff` and adapter SHA-256 was `3fc470ed233ea4164718f58c67aaea6418aaee8aed5bb5a2664214c7bf92105b`.

[Deployment inventory](deployments.csv) records all 34 registry entries. The build now includes all 12 named factories, both curator contracts and ConsolidationsChecker alongside the original ten. All 25 runtime rebuilds matched outside compiler-reported immutable ranges. Ethereum dRPC and MEV Blocker agreed on 109 reads at block 26,392,435. The [live check](live-check.json) at block 26,649,373 records the runtime hashes and implementation slots for all 34 official deployments. For all 25 catalogued contracts the runtime hashes agree across snapshots.

## Beyond the deployment list

The [258 registry members](registry-members.csv) come from [Blockscout logs](https://eth.blockscout.com/api?module=logs&action=getLogs&fromBlock=18470078&toBlock=26649373&address=0x3a0008a588772446f6e656133c2d5029cc4fc20e&topic0=0x2f0697414292d16e25e419060ebbb3a3318648280380829ca42af307b155393b) for VaultAdded(address,address), starting one block before registry deployment. Topic 1 identifies the caller and topic 2 the member. Both providers returned true for vaults(address) for every member at block 26,649,373, and agreed on runtime code and EIP-1967 implementation slots. FoxVault, GenesisVault and OsTokenVaultEscrow overlap the official list, leaving 255 additional addresses. CommunityVault is separately listed in the deployment file and returned false in the registry.

The escrow is a direct contract. The other 257 members use 30 distinct implementation addresses. Five of those members now have individual routing and function evidence in the draft. [Vault batch](NEXT-FIVE.md) Including the other named proxies gives [33 implementations](implementations.csv). Each runtime agreed with the on-chain bytecode in its Sourcify record. [Implementation ABIs](implementation-abi.csv) contain 1,750 function rows with 156 distinct signatures. Join on implementation address to find the ABI associated with each proxy. Some implementations link external libraries. No proxy-specific routing or audit status is inferred from a shared ABI.

Nine official deployments remain outside the status counts. Five are mapped proxies (CommunityVault, FoxVault, GenesisVault, LegacyRewardToken and NodesManager). The [four other direct ABIs](other-direct-abi.csv) list 73 functions across LegacyPoolEscrow, MerkleDistributor, ValidatorsChecker and OsTokenRedeemer. Legacy and distributor code require separate report mapping. ValidatorsChecker links EIP712Utils and ValidatorUtils. OsTokenRedeemer links [ExitQueue](https://eth.blockscout.com/address/0x723399c5a3503a53af1bdf89bda7d6d1025cab97), for which only partial verification was found. These inventories do not enumerate every child contract or historical upgrade.

## Report scope and status

[Report inventory](reports.csv) records the eight project PDFs. Sigma Prime June 2024 page 4 defines the revision and third-party exclusion. Page 20 names all contracts. DepositDataRegistry matches the fix endpoint but differs from the initial review. ABDK page 14 links the original tree and names the token files, curators, ConsolidationsChecker and RewardSplitterFactory. Page 16 names EthVaultFactory. Statemind pages 4–5 identify the initial tree and cover EthMetaVaultFactory and SubVaultsRegistryFactory. Import differences remain outside normalized matching. OpenZeppelin Contracts 5.0 pages 6–7 supply separate phase-specific evidence for inherited code.

| Website group | Entries | Failed | Unavailable |
| --- | ---: | ---: | ---: |
| Same code | 327 | 0 | 0 |
| Earlier version | 127 | 0 | 0 |
| Code not confirmed | 0 | 0 | 0 |
| No report found yet | 0 | 0 | 0 |

For the five vaults, the comparison follows each selector to its defining file. Consensys Diligence identifies the reviewed revision on page 2, locates the Validators module in a finding on page 27 and lists the vault modules in the appendix on pages 33–34. The remaining first-party bindings use Sigma Prime's initial review. OpenZeppelin evidence covers proxy code and UUPS files as a separate release line. A difference in the defining file does not establish that every function changed.

The strict scope mapper found no single primary report proving the entire deployed build. Whole-build coverage remains unproven for all 454 entries.

## Verification

Run npm run check and npm run verify from the evidence root. Both passed for the release with 90 builds, 99,904 callable entries and 159,902 nodes. Against 71d13fc the prior index rows and release file hashes are unchanged except for the aggregate index and catalog manifest.

Follow the [website checks](../81-85/CHECKS.md) with the #50 checker registrations in place, then apply checker-registration.patch and merge the documents in commit-roles.json into the roles fixture. Export stakewise with the Part 2 Vitest harness. All four group checkers passed on this export, as did 83 positive contract/file checks and 34 historical role fixtures. Independent file review verified all four cited PDF hashes and 30 file bindings. No paid discovery calls were made.

Full historical website checks, cross-export comparison and integration remain open. This branch is a draft on #50.
