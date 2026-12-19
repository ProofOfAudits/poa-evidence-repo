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

[PR #53](https://github.com/ProofOfAudits/poa-evidence-repo/pull/53) targets
[PR #54](https://github.com/ProofOfAudits/poa-evidence-repo/pull/54). The current comparison pins #54 at
`a46ce336cf95843c695fbeedc92cb275e0ce88d4`. The two drafts share 14 stake.link deployment addresses and
340 address-and-signature pairs with matching deployed runtime and defining source paths. The single
`stakedotlink-link` build retains all 397 entries from #54, including their exported statuses and sources.
It adds 136 unique callable entries from the stake.link inventory and 71 from the vault classes and implementations.
It covers 32 catalog contract entries and 604 callables. All 432 vault instances have two-provider bytecode and
implementation-slot evidence, with Sourcify-verified representatives for all four runtime classes.
[Current overlap receipt](overlap-with-54-current.json) ·
[Integration summary](../../../data/drafts/96-100/integration/summary.json)

The combined candidate contains 104 builds and 103,452 callable entries. The catalog files and supplements remain
in the draft evidence directory. The website export covers 1,794 callables across the five candidate products,
including the 397 inherited stake.link rows. There are 545 unchecked callables.

| Product | Same code | Earlier version | Code not confirmed | No report found yet | Unchecked |
|---|---:|---:|---:|---:|---:|
| Coinbase cbETH | 0 | 0 | 28 | 0 | 62 |
| stake.link LINK staking | 25 | 248 | 124 | 77 | 130 |
| Saturn USDat | 74 | 3 | 0 | 0 | 80 |
| Circle Gateway | 76 | 0 | 0 | 0 | 67 |
| Flux Finance | 0 | 0 | 594 | 0 | 206 |
| **Total** | **175** | **251** | **746** | **77** | **545** |

The ChainSecurity September 2026 Circle Gateway report supplies 21 identical source bindings at its public reviewed
release. Saturn's OpenZeppelin bindings use the matching reviewed phases for AccessControl, ERC1155Holder and
ProxyAdmin. Flux's Code4rena links identify files and a code reference. The report leaves its reviewed revision
unresolved, so the 594 linked rows remain code unconfirmed.

| Website check | Pass | Fail | Unavailable |
|---|---:|---:|---:|
| Same code | 175 | 0 | 0 |
| Earlier version | 248 | 3 | 0 |
| Code unconfirmed | 746 | 0 | 0 |
| No report found | 77 | 0 | 0 |

The earlier-version failures are the FundFlowController, WithdrawalPool and POL StakingPool proxy fallbacks
inherited from #54. Each matches OpenZeppelin's reviewed `Proxy.sol` at `adbb8c9d27e7`. Their unchanged
baseline rows and the checker findings are recorded for an explicit status correction on the base.
The 545 unchecked rows sit outside the four checker totals.

[Checker results and unchecked source paths](../../../data/drafts/96-100/integration/status-evidence/status-checkpoint.json) ·
[Publisher report inventory](../../../data/drafts/96-100/integration/status-evidence/report-discovery.json) ·
[Remaining file mentions and pages](../../../data/drafts/96-100/integration/status-evidence/search-triage.json)

The release gate remains open for the unchecked entries, unresolved deployment coverage, independent approval of
the complete submission, and integration of the draft base stack. The public release has not been activated from
this PR.
