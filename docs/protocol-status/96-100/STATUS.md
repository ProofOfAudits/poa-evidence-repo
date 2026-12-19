# Ethereum protocol expansion from the 95-build base

[Current integration and release status](#current-integration-and-release-status)

The candidates below come from DefiLlama's Ethereum TVL listing. Their slots follow the open batch for 91–95. The reference catalog uses Ethereum block 26,392,435.

| Slot | Candidate | Ethereum TVL at selection | Deployment and audit references |
|---|---|---:|---|
| 96 | Coinbase Wrapped Staked ETH (cbETH) | $283.49M | [Coinbase white paper](https://www.coinbase.com/cbeth/whitepaper) and [OpenZeppelin review](https://www.openzeppelin.com/news/coinbase-liquid-staking-token-audit) |
| 97 | stake.link LINK Staking | $52.41M | [Mainnet deployment registry](https://github.com/stakedotlink/contracts/blob/fea9c3db03524dd1777db1ef9ec6e0e718058a8d/deployments/mainnet.json) and [reports](https://docs.stake.link/guides/security-and-audits/) |
| 98 | Saturn USDat | $104.41M | [Token deployment and reports](https://github.com/saturn-organization/saturn-dollar/tree/d66431da702f9ef54d548a74e98544c275c48f03) |
| 99 | Circle Gateway | $63.72M | [Circle deployment list](https://developers.circle.com/gateway/references/contract-addresses) and [ChainSecurity report](https://www.chainsecurity.com/reports/Circle/ChainSecurity_Circle_CircleGateway_Audit.pdf) |
| 100 | Flux Finance | $43.27M | [Flux address list](https://docs.fluxfinance.com/addresses) and [Code4rena report](https://code4rena.com/reports/2023-01-ondo) |

Saturn's TVL is the DefiLlama figure for the broader Saturn product. The scope here starts with the USDat token deployment. The draft inventory and source comparisons below record progress toward the four-status release.

## Initial draft inventory

The [address inventory](../../../data/drafts/96-100/address-inventory.csv) has 61 verified contracts and proxy or implementation entries. The [callable inventory](../../../data/drafts/96-100/callable-inventory.csv) has 1,666 entries with source spans. The same signatures can occur on distinct contracts. The repository's normal release index still has the 95 inherited entries.

| Candidate | Catalog contract entries | Callable entries | Reconciliation |
|---|---:|---:|---|
| Coinbase cbETH | 4 | 90 | Token proxy, implementation, active MintForwarder and exchange-rate updater. The audit names the Coinbase files in a privately shared archive. The Centre token and proxy files need separate audit sources. |
| stake.link LINK Staking | 24 | 476 | The core builds include LINK staking, priority, withdrawal and flow components. Two providers agreed on the runtimes and implementation slots for all 432 listed vaults. The vault classes are recorded separately and await incorporation into the callable build. |
| Saturn USDat | 5 | 157 | The USDat proxy, active implementation, ProxyAdmin and two timelocks are captured. The Saturn review covers its stated source tree. Separate OpenZeppelin comparisons cover the shared timelock and proxy files. The listed M token, PYUSDx, SwapFacility and M0 solver are separately deployed components. |
| Circle Gateway | 8 | 143 | Captured four officially listed proxies and their implementations. The ChainSecurity report's wallet and minter scope requires a separate comparison from the executor and deposit handler. |
| Flux Finance | 20 | 800 | The official markets, governance, oracle and lens are captured. The inventory also includes the active Comptroller, KYC registry and two rate models. The paired Unitroller getter reads confirm the active Comptroller. Downstream permissions and oracle dependencies are still being reconciled. |
| **Total** | **61** | **1,666** | Draft callable inventory at block 26,392,435. |

The [evidence folder](../../../data/drafts/96-100) preserves compiler and source provenance, paired historical runtime captures, deployment getter responses and report candidates. The Circle report candidate and Saturn report candidate support 69 callable entries whose defining files compare byte for byte. The Coinbase scope identifies functions in the private review tree. Scope and version searches across the full inventory, the four status checks, and independent approval of the complete batch are still open.

The baseline is [PR #52](https://github.com/ProofOfAudits/poa-evidence-repo/pull/52). This work uses its 95-entry index and targets the next five slots. No new product appears in the release catalog until the evidence gates pass.


## Initial review results

- **cbETH.** An independent reviewer confirmed the two active helper contracts. The [OpenZeppelin scope record](../../../data/drafts/96-100/review/cbeth-scope.json) maps 28 callable entries to files from the private Coinbase review. The review commit is unavailable from the cited repository. The inherited Centre token and proxy remain a separate scope question.
- **stake.link.** The [vault reads](../../../data/drafts/96-100/discovery/stake-link-vault-runtime-and-slots.json) divide 15 operator vaults and 417 community vaults into four proxy bytecode groups. Sourcify now provides a match for the 170-deployment group. Sourcify now also verifies the representative for the 177-deployment group. The draft also records 26 reviewed-file comparisons from the published reports, with differential-scope checks still open.
- **Saturn USDat.** The draft contains the [Adevar evidence](../../../data/drafts/96-100/review/saturn-usdat-source-proofs.json) and [OpenZeppelin file comparisons](../../../data/drafts/96-100/review/saturn-openzeppelin-file-comparisons.json), including checks for substantive changes in differential scope.
- **Circle Gateway.** The draft records the [56 byte-for-byte callable matches](../../../data/drafts/96-100/review/circle-gateway-source-proofs.json) and comparisons across the three revisions on page 5 for Wallet and Burns. GenericExecutor's CCTP v3 transport is a separate dependency. A later report is needed to resolve the executor and deposit handler's native files.
- **Flux.** The [Code4rena file comparisons](../../../data/drafts/96-100/review/flux-linked-file-comparisons.json) cover 594 callable rows directly named by report source links. Of these, 565 match under the repository's source normalizer, 11 differ only by imports, and 18 differ in code. These are comparison results pending audit-status checks and completion of the remaining file scope.

The draft's 1,666 ABI entries were checked against the preserved source bundles, captured runtime hashes and Solidity source spans. The catalog verifier passed on all 95 inherited builds and 100,052 existing callable entries. The independent review covered cbETH, Circle Gateway and Saturn USDat and identified the remaining scope gaps. The five new catalogs are held in the draft directory while deployment and status gates remain open.


## Initial comparison with PR #54

Codex owns the release checks for this batch. [PR #54](https://github.com/ProofOfAudits/poa-evidence-repo/pull/54)
also targets the 95-build branch and uses slots 96–100. It shares the LINK StakingPool and PriorityPool proxy and
implementation addresses with this batch. At the pinned block, all four runtime hashes and all 111 shared signatures
and defining Solidity files match. The [overlap receipt](overlap-with-54.json) pins both PR heads and records the
compared hashes. The 111 shared rows belong in one stake.link catalog build. The other 365 stake.link draft rows,
including those that call vault code, remain subject to deployment and status verification.

The release still needs the full four-status export and integration of the pending base stack.


### Vault source rerun

A search across all 347 vaults in the two missing groups returned ten Sourcify matches in the 170-vault group
and zero in the 177-vault group. Blockscout returned five partial matches for the 177-vault group. The other
Blockscout requests returned errors or timed out.

The [source and compiler receipts](../../../data/drafts/96-100/discovery/stake-link-vault-sources/index.json)
preserve one representative of each group. The checksum-verified Solidity 0.8.15 build reproduced each ABI and
all executable runtime bytes. The compiler metadata differs in both cases. Each representative’s captured
runtime matches both providers’ full runtime bytes for every vault in its group. The 170-vault group meets the
Sourcify evidence criterion and is ready for catalog integration. A subsequent Sourcify verification confirmed the 177-vault representative, as recorded below.

### First reconciled catalog candidate

The [integration artifact](../../../data/drafts/96-100/integration/summary.json) is based on PR #54 at
`1fdf2d67`. The stake.link candidate retains all four of its existing contract entries, 111 callable entries, and
250 source nodes verbatim. It adds 365 other callable entries and 71 vault entries. The four proxy classes and
two shared implementations represent 432 pinned vault addresses. The resulting stake.link candidate has 30 contract
entries and 547 callable entries. Adding the four other protocols would bring that pending base to 104 builds and
102,535 callable entries.

The [Sourcify verification receipt](../../../data/drafts/96-100/integration/vault-698-sourcify-verification.json)
confirms the 698-byte representative’s runtime and creation matches. Both providers’ previously pinned full runtime
bytes agree for all 177 vaults represented by that class. The other three classes also have Sourcify representatives
with matching full on-chain runtime bytes. The checks distinguish each representative’s verified source from the
observed bytecode identity of the other class members.


## Current integration and release status

[PR #53](https://github.com/ProofOfAudits/poa-evidence-repo/pull/53) is based on
[PR #54](https://github.com/ProofOfAudits/poa-evidence-repo/pull/54) at `b7d90608dfc4d1098b8431855d836d665728acab`.
The single stake.link build preserves the 1,021 baseline rows, including all 987 previously compared rows and the 34 new adapter callables.
It adds 207 distinct callables, including 71 for four vault proxy classes and two implementations. Two providers
agreed on the pinned runtime and implementation slots for all 432 vault instances. The combined stake.link
catalog has 1,228 callables. [Integration summary](../../../data/drafts/96-100/integration/summary.json)

The combined candidate has 104 builds and 105,602 callables. The five affected product exports have 2,439
callables and zero unchecked rows.

| Product | Same code | Earlier version | Code not confirmed | No report found yet | Total |
|---|---:|---:|---:|---:|---:|
| Coinbase cbETH | 0 | 0 | 28 | 62 | 90 |
| stake.link | 60 | 469 | 292 | 407 | 1,228 |
| Saturn USDat | 56 | 30 | 34 | 37 | 157 |
| Circle Gateway | 84 | 2 | 0 | 57 | 143 |
| Flux Finance | 0 | 14 | 767 | 40 | 821 |
| **Total** | **200** | **515** | **1,121** | **603** | **2,439** |

The three proxy fallback failures reproduced on #54 and passed after applying the checker’s existing
library-scope phase rule. OpenZeppelin’s 5.0 review names `Proxy.sol` at the Phase 2 revision
`8fff875589443c607ac4ef2d201a6d8bec5a43c8`. Later phases matched the deployment but scoped other files.
The corrected check preserves the earlier-version labels. [Stake.link library-phase correction](../core-defi/stake-link-library-phase.patch)

Saturn’s OpenZeppelin bindings use the phases that list the defining files. ChainSecurity names the Saturn
PYUSDx dependency files at its initial review revision. The cited repository does not publicly serve the review
tree, so the code remains unconfirmed. The two Circle post-mint source bundles use a local Pausing module.
The two Gateway reports list the module under `modules/common`, a different defining source path.
[Status evidence and scope records](../../../data/drafts/96-100/integration/status-evidence/)

Flux’s ten Ethereum registry addresses are present. The active Comptroller points to FluxOracle at
`0xa42e17f72aefc6ae585a08e6058a38ec036d37ec`. Providers agreed on the runtime and the configured price
route for all five markets. Sourcify verified the full runtime. The checksum-pinned compiler reproduced its ABI,
adding 21 callable entries. Nethermind names the oracle’s defining file and initial reviewed revision. The cited
Git tree remains unavailable, so the code is unconfirmed. The OUSG oracle routes pricing through an external
Chainlink aggregator proxy. [Flux registry](https://docs.fluxfinance.com/addresses) ·
[FluxOracle pinned proof](../../../data/drafts/96-100/integration/flux-oracle/)

All four website status checkers passed on the 2,405-callable export, with zero failures and zero unavailable
entries. The 34 added adapter callables passed the same checkers. The new export preserves the 2,405 prior rows
verbatim. The repository catalog verifier passed on the reconciled 104-build candidate with 105,602 callables.
The checker checkpoint records both scopes and the latest catalog comparison.

PR #54’s latest commit adds the two stake.link ixETH adapters after the official sources reproduced their
runtime bytecode. They add 34 callables. None overlap with #53’s 207 stake.link additions.
The release stack still includes open drafts #48–#52 and #54. Four CIAN implementations have no qualifying
verified source in the current census. Fresh registry checks did not return verified source for those addresses.
The release has not been activated. [PR #54 deployment verification](../core-defi/remaining-implementation-verification.json) ·
[Registry recheck](../../../data/drafts/96-100/integration/status-evidence/release-stack-unverified-source-check.json) ·
[Checker checkpoint](../../../data/drafts/96-100/integration/status-evidence/status-checkpoint.json)

## Follow-up on main

[PR #53](https://github.com/ProofOfAudits/poa-evidence-repo/pull/53) and
[PR #54](https://github.com/ProofOfAudits/poa-evidence-repo/pull/54) merged into the release stack. Main at
`9d4269acd84ab58a4c2ef699e4e15cd426c7ac3f` still indexes 100 builds. This draft prepares the 104-build,
105,602-callable candidate against that head. It leaves the other 99 published catalog payloads byte-for-byte
identical and retains all 1,021 published stake.link callable rows. The 34 ixETH adapter entries in #54 retain
the same exported statuses as the preceding draft.

The wider CIAN replay found 30 earlier-version rows whose defining source was OpenZeppelin's `Proxy.sol`.
The checker compared them against later audit phases which scoped other files. Page 7 of the OpenZeppelin
5.0 audit names `Proxy.sol` under Phase 2 at `8fff875589443c607ac4ef2d201a6d8bec5a43c8`.
The [checker patch](../core-defi/cian-library-phase.patch) applies the existing library-phase selection rule to
CIAN. All 30 rows passed the replay with their existing earlier-version status.

The [checker summary](./status-rerun.json) covers 3,902 callable rows including CIAN, with zero unchecked
rows. Same code passed 200, earlier version passed 545, code unconfirmed passed 1,935, and no report found
passed 1,222. These totals combine the initial full run and the CIAN replay after applying the phase rule.

Four CIAN implementations still need source that reproduces their Ethereum runtime at block 26,392,435.

| Deployment | Implementation |
| --- | --- |
| uniBTC Pendle strategy | `0x2f215028f80d4e070b8b2b12528ac6887d62a4c8` |
| FBTC vault | `0x616a41f3631738e5d868653cd7d569ae830cf942` |
| FBTC Aave V3 strategy | `0x93d3d4c4549346738223a329194394dac81aca62` |
| ezETH Aave V3 strategy | `0xa657da7ccfcc97b572b67c4c01c88e79cd93f7a5` |

Two Ethereum providers returned identical pinned runtime bytes for the four addresses. The public contract
registries did not provide verified source for those runtimes. The candidate remains a draft pending source
verification and a separate review.
