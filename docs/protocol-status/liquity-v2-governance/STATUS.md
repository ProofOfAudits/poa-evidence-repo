# Liquity V2 Governance on Ethereum

The official [Liquity deployment registry](https://docs.liquity.org/v2-documentation/technical-docs-and-audits#governance) lists Governance at `0x807def5e7d057df05c796f4bc75c3fe82bd6eee1`. The BOLD deployment manifest names the same address as the interest router on all three borrowing branches. At Ethereum block 26,392,435, Governance's `userProxyImplementation()` getter returned `0x65f9a98009aecaa3fc8a3a83fef44e2b6931a7b2` on dRPC and Blast. Both runtimes match the Sourcify-preserved deployments.

The January 2025 [Coinspect Governance audit](https://www.coinspect.com/doc/Coinspect%20-%20Smart%20Contract%20Audit%20-%20Liquity%20-%20Bold%20Governance%20-%20v250120.pdf) names the repository at `1c379b59f184f5805cf851d3969c6d0f800626b1` on physical page 7, section 3. The report's SHA-256 is `e4b665f31ce32759ed620ec66cc6d4ec73183146695ba6b4c14d1ba6a35b0fc4`. The compiler AST and full deployed ABI resolve 52 Governance entries, 9 UserProxy implementation entries and 18 entries at each of the two Curve reward initiatives to exact byte matches of their defining source files at that report revision. See [the per-callable source receipt](coinspect-source-receipt.json).

Two RPC providers agreed on ten sampled block windows for the factory’s `DeployUserProxy` event. The five distinct proxy addresses in those windows have exact EIP-1167 runtime pointing to the verified implementation. Two providers independently agreed on each runtime. See [the event and bytecode receipt](user-proxy-event-samples.json).

The [official initiative registry replay](initiative-registry-receipt.json) also verified two Curve pool addresses and two Curve gauge addresses running third-party Vyper code. The [DeFi Collective route receipt](defi-collective-safe-route.json) confirms that the registry address delegates to the already-cataloged Safe singleton at `0x41675c099f32341bf84bfc5382af534df5c7461a`.

The governance product remains in draft while the deployment inventory is reconciled. Remaining work includes the factory-created user proxies, registered incentives and the source and scope checks for their callable entries.
