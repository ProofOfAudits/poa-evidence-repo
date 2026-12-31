# PancakeSwap V3 on Ethereum

The [official Ethereum deployment file](https://github.com/pancakeswap/pancake-v3-contracts/blob/986847948755cba528324d41be19480731c36c2a/deployments/eth.json) identifies the same pool factory as [DefiLlama](https://github.com/DefiLlama/DefiLlama-Adapters/blob/7cd53db49ea935b9aa64794690629250d96c716b/projects/pancakeswap-v3/index.js).

## Pinned deployment and callable evidence

The [factory inventory](factory-inventory.json) includes **1,580 pools** at Ethereum block 26,392,435. The pool deployer nonce agrees across two providers and reconciles to 1,580 creations. Historical nonce deltas identified three blocks where the indexer omitted a distinct pool. Exact-block logs on two Ethereum providers recovered all three addresses. Both providers agreed on the factory lookup for every pool.

Both providers returned identical runtime bytes for all 1,580 pools. Every runtime matched the verified pool representative outside its compiler-declared immutable slots. The [runtime receipt](all-pool-runtime-receipt.json) records the address and code hash for each instance. Compilation with the checksum-pinned Solidity 0.7.6 binary reproduced the verified ABI and mapped all **28** pool entries to their [defining source](compiler-callable-source-map.json). Those entries represent **44,240 distinct address and callable pairs** across the pool inventory. The 11 registry contracts and two descriptor proxy targets also have pinned matching source records. The pool getters identify 95 separate liquidity-mining addresses at the pin.

## Report and release checks

The [report receipts](checked-report-scope.json) record the original report hashes, physical page quotes and reviewed references. SlowMist’s reviewed core and periphery revision resolves in the public GitHub archive. All 19 [SwapRouter ABI entries](swaprouter-callable-scope-receipt.json) map to defining files that match the reviewed source after normalization. The deployed pool source differs by 31 normalized statements from the SlowMist reviewed revision. The newer public source snapshot matches the pool source, and other cited review revisions still require reconciliation before assigning a pool status.

The 95 liquidity-mining routes still need a full deployed-source reconciliation, including historical instances and their defining files. The remaining contracts also need report scope and per-callable checks. The production evaluator and release gates have not run for this draft.

The liquidity-mining replay has now confirmed code at all 95 addresses returned by the pool getters. Thirty-four match individual verified source bundles. Sixty more match a compiler-verified runtime family outside its declared immutable slots. These [family comparisons](lm-family-receipt.json) and [individual source ABIs](lm-combined-callables.json) establish 1,307 callable entries attributable to 94 liquidity-mining deployments. The [remaining address](unmatched-lm-source-receipt.json) has code at the pin and lacks an applicable verified source or runtime template. Blockscout returned HTTP 403 for that address.

Across the reconciled scope so far, **1,687 of 1,688 observed contracts have callable source evidence**, covering **45,725 address and callable pairs**. SlowMist's stated farming review revision resolves in the public archive. The [deployed comparisons](farming-report-comparisons.json) show changes for MasterChef V3 and each of the three liquidity-mining source families compared. The cited fixed-version commit remains unavailable in that archive, and neither a current source match nor an evidence-backed status has been established for the full release.
