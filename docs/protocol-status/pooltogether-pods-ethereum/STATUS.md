# PoolTogether legacy Pods on Ethereum

The legacy DAI and USDC Pod proxy routes match the official deployment manifest at the pinned Ethereum block 26,392,435 (11 November 2026, before the reported December incident). The official Pods V3 PodFactory, TokenDropFactory, and separate PodsRegistry each match their published runtime bytes. Two archive RPC providers agree on the pinned reads. All six indexed Pod creation receipts matched both providers. The pinned registry returns 2 addresses, and the combined factory and registry inventory records 11 distinct routes.

[Legacy Pod deployment manifest](https://github.com/pooltogether/pooltogether-pod-contracts/blob/3e60c1f9b974e931feded3236d15b3e0598d958d/.openzeppelin/mainnet.json) · [Pods V3 factory deployments](https://github.com/pooltogether/pods-v3-contracts/tree/77644c6871ffff9135d0cac76f99f52707773b8a/deployments/mainnet) · [Pods registry deployment](https://github.com/pooltogether/pooltogether-pods-registry/tree/b6ed8d0a7f6e6f032559fabc6d6173c27c5ed5e0/deployments/mainnet) · [Ethereum runtime and proxy receipts](../../../drafts/pooltogether-pods-ethereum/pinned-roots.json) · [Factory and registry routes](../../../drafts/pooltogether-pods-ethereum/pinned-children.json)

OpenZeppelin names the 2020 Pod, ExchangeRateTracker, FixedPoint, and ScheduledBalance files and separately identifies one callable in the underlying original protocol. The report prints an abbreviated revision and links the full immutable revision for its contract scope. ConsenSys Diligence names the four Pods V3 contracts at revision 879dc8b911fc506dd6bead1f36eade919ccfea57. These sources cover different code generations. The deployed defining sources have been collected for both code generations.

[OpenZeppelin legacy Pods audit](https://www.openzeppelin.com/news/pooltogether-pods-audit) · [ConsenSys Diligence Pods V3 audit](https://diligence.security/audits/2021/03/pooltogether-pods/) · [Audit source and scope record](../../../drafts/pooltogether-pods-ethereum/reports.json)

## Verified defining sources

Sourcify's runtime bytes match all 10 distinct root addresses at the pinned block, including the two legacy Pod implementations. All 11 observed minimal proxies match the runtime for their recorded Pod or TokenDrop implementation. The published deployment revision contains the exact Sourcify files for `Pod.sol`, `TokenDrop.sol`, `PodFactory.sol`, and `TokenDropFactory.sol`. Each of those files differs after normalization from the earlier revision named in the ConsenSys Diligence review. This comparison establishes lineage for those four files. The legacy OpenZeppelin review names individual source files, while Sourcify supplies the two deployed legacy Pod implementations as flattened files. The compiler AST identifies each reviewed definition inside the flattened source for comparison.

[Source and runtime comparisons](../../../drafts/pooltogether-pods-ethereum/source-comparison.json) · [Reviewed-to-deployment revision history](https://github.com/pooltogether/pods-v3-contracts/compare/879dc8b911fc506dd6bead1f36eade919ccfea57...77644c6871ffff9135d0cac76f99f52707773b8a)

| Proposed explorer entry | Deployment evidence at the pinned block | Review comparison |
| --- | --- | --- |
| PoolTogether Legacy Pods · Ethereum | DAI and USDC Pod proxies, their two implementations, and the shared ProxyAdmin | On both implementations, `FixedPoint` matches the normalized OpenZeppelin review source. `Pod`, `ExchangeRateTracker`, and `ScheduledBalance` differ. All four definitions match the normalized files at the published deployment manifest revision. |
| PoolTogether Pods V3 · Ethereum | PodFactory, TokenDropFactory, PodsRegistry, the Pod and TokenDrop templates, and 11 factory-created minimal proxies | The ConsenSys Diligence comparison covers the four files the report names. The deployed source for each differs from the reviewed revision. The registry is a separate deployment. |

[Legacy reviewed-to-manifest revision history](https://github.com/pooltogether/pooltogether-pod-contracts/compare/8041b3dc72efd02b94d49fb37b9b308603af5ce9...3e60c1f9b974e931feded3236d15b3e0598d958d)

## Callable verification

All 10 verified Sourcify inputs compile with their recorded compiler versions and reproduce their verified ABIs. The compiler inventory contains 164 function entries across the 10 distinct root addresses, counted per address. The 11 minimal proxies use the ABI of their verified Pod or TokenDrop implementation. Function-level evidence still needs to account for inherited definitions and review scope for the registry and proxy administration contracts. The catalog export, four function-status checks, and independent review are pending.

[Compiler and ABI verification](../../../drafts/pooltogether-pods-ethereum/compiler-verification.json)

## Draft Explorer configurations

The two source configurations use distinct entry IDs. The Legacy Pods configuration pairs the DAI and USDC proxy addresses with their respective implementations and records the expected shared admin. The Pods V3 configuration includes both factories, the separate registry, both implementation templates, and the 11 verified clone addresses. The clone classes identify their implementation within the same entry.

[Legacy Pods configuration](../../../drafts/pooltogether-pods-ethereum/catalog-sources/pooltogether-legacy-pods.json) · [Pods V3 configuration](../../../drafts/pooltogether-pods-ethereum/catalog-sources/pooltogether-pods-v3.json)
