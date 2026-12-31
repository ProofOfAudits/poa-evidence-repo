# Fluid Lite on Ethereum

The [DefiLlama adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/7cd53db49ea935b9aa64794690629250d96c716b/projects/instadapp-lite/index.js) lists six Ethereum vaults spanning the original Instadapp Lite and the two Fluid Lite vaults. This package tracks the vault product identified as excluded from the released Fluid lending catalog. Pinned runtimes, selector routing and report scope are tracked as draft evidence.

The official [ETH vault API](https://api.instadapp.io/v2/mainnet/lite/users/0x0000000000000000000000000000000000000000/vaults) and [USD vault address page](https://docs.fluid.instadapp.io/lite-usd/addresses.html) corroborate the two newer vault roots. Both Ethereum providers agreed on all six roots, seven initial route targets and 20 selector modules at block 26,392,435. Each has matching verified source. Their [ABI inventory](verified-callables.json) records 768 function, receive, or fallback entries across 33 distinct addresses.

The four infinite proxies returned matching routes for 228 selectors taken from their dummy ABIs. The module getters independently returned 228 active selector routes across 30 vault-module pairs. One module selector lacks a signature in that module's verified ABI, and the full historical registration-event inventory remains open.

The [report receipts](official-source-and-report-receipts.json) document the scope checks for the PeckShield, Statemind and MixBytes reports listed in Fluid's official audit index. The receipts do not establish scope for the Lite defining files. The older roots and selector modules still need deployment reconciliation and per-function report binding before release.
