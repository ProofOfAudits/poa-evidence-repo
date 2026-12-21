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

All 10 verified Sourcify inputs compile with their recorded compiler versions and reproduce their verified ABIs. The compiler inventory contains 164 function entries across the 10 distinct root addresses, counted per address. The 11 minimal proxies use the ABI of their verified Pod or TokenDrop implementation. The initial compiler inventory is supplemented below with the standalone library, inherited definitions, and release checks.

[Compiler and ABI verification](../../../drafts/pooltogether-pods-ethereum/compiler-verification.json)

## Draft Explorer configurations

The two source configurations use distinct entry IDs. The Legacy Pods configuration pairs the DAI and USDC proxy addresses with their respective implementations and records the expected shared admin. The Pods V3 configuration includes both factories, the separate registry, both implementation templates, and the 11 verified clone addresses. The clone classes identify their implementation within the same entry.

[Legacy Pods configuration](../../../drafts/pooltogether-pods-ethereum/catalog-sources/pooltogether-legacy-pods.json) · [Pods V3 configuration](../../../drafts/pooltogether-pods-ethereum/catalog-sources/pooltogether-pods-v3.json)

An isolated build produced 101 callable entries for Legacy Pods and 65 for Pods V3. Those counts include two legacy fallback entries. The catalog verifier passed for both builds with the expected catalog IDs set to the two drafts. It verified the two-provider captures, proxy routes, ABI coverage, compiler source spans, and manifest hashes. The structural builds contain zero scope bindings. Direct definition comparisons are recorded for 56 Legacy Pods entries and 37 Pods V3 entries. Every one of those definitions differs from the corresponding named review source. That initial build omitted the standalone linked legacy `FixedPoint` deployment and the ConsenSys finding that names `ProxyFactory.sol`. The current draft adds both below.

[Draft build verification](../../../drafts/pooltogether-pods-ethereum/build-verification.json) · [Legacy pinned capture](../../../drafts/pooltogether-pods-ethereum/pinned-state/pinned-state-pooltogether-legacy-pods-2026-12-21.json) · [Pods V3 pinned capture](../../../drafts/pooltogether-pods-ethereum/pinned-state/pinned-state-pooltogether-pods-v3-2026-12-21.json)

## Linked library and report scope follow-up

The official legacy manifest also lists a standalone `FixedPoint` library. Both RPC providers agree on its runtime, and all four compiler-recorded link references in each of the two legacy Pod implementations point to that address. The recovered link settings were used to recompile the implementation sources for the next catalog build. The rebuilt catalog contains 104 Legacy Pods entries and 65 Pods V3 entries.

The deployed `FixedPoint` library definition matches the normalized definition named in the OpenZeppelin review. The ConsenSys report identifies `ProxyFactory.sol` in a finding, and both deployed factory bundles contain a definition that differs from the one at the reviewed commit. The new supplement candidates bind the citations to the exact defining source and contract. The independent evidence review checked the report digests, scope wording, reviewed revisions, pinned library linkage, and exact binding of each flattened definition.

[Linked library runtime and reference evidence](../../../drafts/pooltogether-pods-ethereum/fixedpoint-deployment.json) · [Legacy scope bindings](../../../drafts/pooltogether-pods-ethereum/function-audit-scope/full-version-pooltogether-legacy-pods.v1.json) · [V3 scope bindings](../../../drafts/pooltogether-pods-ethereum/function-audit-scope/full-version-pooltogether-pods-v3.v1.json)

## Function status verification

The release candidate contains 169 callable entries with zero unchecked. The four status checks passed. The Explorer groups are 3 same-code, 95 earlier-version, and 71 no-report entries. The same-code checker also verified all 34 expected reviewed-commit roles. The status export preserves the 168 existing catalog rows and all prior release assets except the two catalog metadata files that list the additions.

The legacy proxy and ownership definitions match files in OpenZeppelin SDK 2.7.1. Both inherited ERC777 and ReentrancyGuard definitions match the upgradeable Ethereum package pinned by the legacy application. The 2018 LevelK review covers the earlier vanilla ReentrancyGuard. The new initializer is in the upgradeable package. The V3 Ownable and ERC20Upgradeable files match the 3.4.1 dependency sources, and AddressRegistry matches the 1.0.9 package pinned by the registry. The negative searches distinguish these dependency versions from the other release lines in the published audit index.

[Function checks](audit-status-checks.json) · [OpenZeppelin SDK 2.7.1](https://github.com/OpenZeppelin/openzeppelin-sdk/tree/709c0778284255c63bbbee28296c4df8aa5cf3df/packages/lib/contracts) · [Legacy Ethereum package](https://github.com/OpenZeppelin/openzeppelin-contracts-ethereum-package/tree/c5fa02f0c502d9d28bdec601637fc548834c86c5) · [LevelK 2018 review](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/88a64a802e70976fe845370404e4eb4a47ab556d/audits/2018-10.pdf) · [Pods V3 dependency lock](https://github.com/pooltogether/pods-v3-contracts/blob/77644c6871ffff9135d0cac76f99f52707773b8a/yarn.lock) · [Registry dependency lock](https://github.com/pooltogether/pooltogether-pods-registry/blob/b6ed8d0a7f6e6f032559fabc6d6173c27c5ed5e0/yarn.lock)
