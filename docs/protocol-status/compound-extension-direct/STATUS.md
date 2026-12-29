# Compound III extension direct calls

The six Ethereum Comet markets use the extension addresses shown by their `extensionDelegate()` getters. At block 26,392,435, dRPC and Blast agree on all six routes and all 42 direct read-only calls in [the receipt](direct-call-receipt.json). The calls at an extension address read its own storage. Calls delegated by a Comet market use the market's storage.

The seven direct functions per extension fill in its 23-entry verified ABI. The existing market entries stay in place. Compiler ASTs regenerated from the six Sourcify source bundles identify all the new node IDs. `hasPermission` is defined in `contracts/CometCore.sol`. The other six are public getters declared in `contracts/CometStorage.sol`.

The held ChainSecurity report [Code Assessment of the Comet Smart Contracts](https://reports.chainsecurity.com/Compound/ChainSecurity_Compound_Comet_Audit.pdf) has SHA-256 `b6c565b72f0b944ba22818ce471e23bcef68180ebc0ce1b0a54b632a5f658c6d`. Page 5, section 2.1 states “The assessment was performed on the source code files inside the Comet repository” and identifies reviewed commits `71aec025e1fcf9c16a1aeb20a85eddae5a5d5581` and `06ca155a2818c7c4b05356b9df439f6ff43343b5`. The normalized source comparisons find identical code for CometStorage at both reviewed revisions and changed code for CometCore at both revisions. The official market registry is [Compound's Ethereum deployments](https://github.com/compound-finance/comet/tree/f766f51583c23acc33b2a7824654ef2029a96804/deployments/mainnet).

A separate reviewer reproduced the address routing, call receipts, source paths and report conclusions. The final explorer and signing checks are in progress.
