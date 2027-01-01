# K3 Capital sBOLD on Ethereum

The [deployment references](registry-references.json) identify the sBOLD product and its Ethereum vault in the K3 DefiLlama adapter. This draft covers the sBOLD system. The adapter also includes externally curated vaults with separate deployment and audit scopes.

At Ethereum block 26,392,435, [the vault's price oracle getter](dependencies.json) resolves to the on-chain registry. The [registry history and reads](oracle-routes.json) confirm four active registered oracle addresses. This gives six observed in-scope deployment addresses with [runtime-matched source](runtime-screen.json) and **92 direct address–callable pairs** in their [ABIs](callables.json).

The [ChainSecurity receipt](report-source-comparisons.json) records its three named public source versions. The deployed sBOLD, Registry, ChainlinkOracle and ChainlinkLstOracle primary files match the third named version after normalization. The PythOracle differs, and WstEthOracle has no matching primary file in those reviewed trees. ChainSecurity excludes Liquity V2 and third-party libraries. Per-callable dependency scope and the release gates remain open.

The [dependency scope receipt](dependency-scope-review.json) traces 49 unique deployed source file versions across the six bundles. 18 file versions are explicitly in the report scope; 15 match the third reviewed snapshot after normalization. The receipt includes the differences and unresolved imports for callable-level review.

The [callable source map](callable-provenance.json) resolves all 92 ABI entries to their defining Solidity declarations. Sixty-five entries have a file comparison against the ChainSecurity scope. The remaining 27 and the changed or excluded dependencies keep full callable audit classification open.

The [draft status bindings](draft-status-bindings.json) record **Audited, same code** for the Registry read functions `baseToOracle(address)` and `isBaseSupported(address)`. The exact deployed Registry source matches ChainSecurity’s third reviewed GitHub revision byte for byte. Both entries passed the true-positive gate and the same-code checker. The 34 baseline report–revision roles also reproduced. Ninety other address–callable pairs still need full status evidence, including functions that call external oracles or use excluded third-party dependencies.
