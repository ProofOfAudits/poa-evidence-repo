# Hedgey ClaimCampaigns on Ethereum

**Draft. Release blocked pending review.** [Rekt](https://rekt.news/hedgey-finance-rekt) estimates losses on April 19, 2024 at $2.1 million on Ethereum and $42.6 million on Arbitrum. The $44.7 million total also appears in [DefiLlama](https://api.llama.fi/hacks). Only the historical Ethereum deployment below is associated with that incident.

[32 functions](functions.csv) · [Report scope and exclusions](report-scope.csv) · [Historical runtime checks](historical-runtime.json) · [Incident queue](../ethereum-incident-review/README.md)

## Deployment reconciliation

| Official registry | Ethereum address | Included functions |
|---|---|---:|
| [Historical ClaimCampaigns](https://github.com/hedgey-finance/Locked_VestingTokenPlans/blob/506081ded84c794753faf06ec87bd37bb85a15e6/README.md) | [0xbc452fdc8f851d7c5b72e1fe74dfb63bb793d511](https://etherscan.io/address/0xbc452fdc8f851d7c5b72e1fe74dfb63bb793d511#code) | 10 |
| [Replacement ClaimCampaigns](https://github.com/hedgey-finance/ClaimCampaigns/blob/779a03f929d029f6d82f11acad93c7b11ffee9ce/README.md) | [0x8a2725a6f04816a5274ddd9feadd3bd0c253c1a6](https://etherscan.io/address/0x8a2725a6f04816a5274ddd9feadd3bd0c253c1a6#code) | 22 |

Both registries list a single Ethereum ClaimCampaigns address for the respective generation. The [retirement notice](https://github.com/hedgey-finance/Locked_VestingTokenPlans/blob/e8313c7b63e0c616e4003de244f48d1e6bbb6572/README.md) distinguishes the patched repository from the deployed historical contract. Separate vesting, lockup, delegation products, testnets and other chains are outside this build. User-supplied external plan targets are not fixed deployment identities.

Both contracts have exact Sourcify matches. Eight reads agreed between drpc and MEV Blocker at block 26,392,435, including runtime and proxy slot checks. Both are direct deployments. The compiler versions are 0.8.19 and 0.8.28. At [block 19,685,777](https://etherscan.io/block/19685777), April 18, 2024 at 23:59:59 UTC, both providers also returned identical runtime bytes for the legacy contract and empty code for the replacement. This ties the historical file to a pre-incident snapshot. The replacement first appears at block 21,152,448.

## Report scope

[File bindings, report URLs, hashes, pages and exact quotes](../../data/supplements/full-version-hedgey-claims.v1.json) · [Report search](../../data/supplements/full-version-hedgey-claims-audit-search.v1.json)

| Report | What the evidence supports |
|---|---|
| Consensys Diligence, June 2023 | Appendix 1, page 7 names contracts/Periphery/ClaimCampaigns.sol. The initial revision 6a5ff58 matches the appendix SHA-1 and differs from the deployment. Page 1 describes targeted mitigation review through 8c7679c. The deployed file matches that revision after line-ending normalization. This was a limited follow-up. |
| Consensys Diligence, April 2024 | Page 1 explicitly excludes the exploited ClaimCampaigns contract from the DelegatedTokenClaims engagement. |
| Salus, May 2024 and Resonance Security, July 2024 update | Post-incident reviews. The Salus file hash 023a2db0… matches the patched historical repository. Resonance names the Periphery file on page 14. Neither establishes pre-incident coverage. |
| AuditOne, June 2024 | Page 6 of each report lists the delegated claims or core plan files. Neither list covers the two ClaimCampaigns entry files here. |
| Resonance Security, November 2024 | Page 6 identifies the replacement contracts directory, excludes external and standard libraries, and gives 855476f and latest reviewed hash 1518e2a. Page 11 names ClaimCampaigns.sol. The deployment matches the latter after line-ending normalization. |
| OpenZeppelin Contracts 5.0 | Phase 3 page 8 covers ERC721Holder.sol at b027c35 with matching statements. Phase 2 page 7 covers EIP712.sol at 8fff875 with four normalized statement differences. The 5.4 and 5.6 diff scopes add no executable changes to the respective matches. Nonces.sol appears in prose on page 68 without established file scope. |

## Verification and open work

The site exporter returns 32 of 32 entries, with 30 same-code candidates, one earlier version and one without a report. None is unchecked. All 100 earlier catalog records (104,184 entries) and their build files are unchanged. Neither new address overlaps those builds. There were also zero shared addresses or address/signature pairs with the seven catalog builds in open PRs #46, #47 and #56. PRs #16, #31 and #45 contain no new catalog builds. Recheck the catalog position if other branches merge first.

The production commit-role registry needs both new reports. The classifier treats 1518e2a as a fix based on page 13, which leaves 19 functions blocked even after registering the reports. Page 6 explicitly calls it the latest reviewed hash. [Proposed roles](proposed-roles.json) capture this discrepancy for independent review. In a local test of that proposal, the same-code checker passed all 30 candidates and all 34 role regression pairs. The production registry has not been changed.

Local npm run check and npm run verify passed for release af713a77. The earlier-version and no-report checks each passed one function. The not-confirmed group was empty. The no-report check read all 10 listed documents and 11 library documents.

Before release, independently review the role proposal and scope, rerun all website checks against the approved registry, compare the final website export with main and reconcile pending branches. No deployment or activation is authorized by this draft.
