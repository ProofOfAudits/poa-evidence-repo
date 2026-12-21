# Panoptic V2 on Ethereum

The deployment snapshot is Ethereum block **26,670,972**. Its sources are the [pinned Panoptic deployment manifests](https://github.com/panoptic-labs/panoptic-v2-core/tree/b57275db136bb041f22ef70b761f1ae5a188a304) and the factory-event inventory. See the [deployment inventory](deployment-inventory.json) for each address and source disposition.

- The release contains 32 source-backed code entries, 576 verified market and collateral-tracker clone routes, and one additional verified reserved risk-engine proxy instance. Tenderly and Blast agree on the code and routing reads.
- Fourteen addresses are metadata data stores without callable interfaces. The [market and metadata receipt](market-routes.json) records the one observed payload that differs from the published initialization recipe.
- Etherscan's published V4 input reproduces the creation input and live runtime, including compiler metadata. The V4 manager's 20 compiler-derived selectors are in the catalog. [Sourcify exact match and independent rebuild](v4-source-verification.json)
- The Code4rena contest scope names the V4 manager for diff review. It explicitly excludes three defining files relevant to the audit search. [Published scope exclusions](competition-scope-exclusions.json)
- The four audit-status checks passed for all 620 callable entries, with zero unchecked. The 135 existing catalog entries retain their original content. [Audit-status checks](audit-status-checks.json)
- The runtime observation follows the reported incident. It establishes deployed code identity at the observation block.

[Incident research draft](https://github.com/ProofOfAudits/poa-evidence-repo/pull/57)
