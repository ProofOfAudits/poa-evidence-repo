# 88mph V3 on Ethereum

The official V3 registry contains 193 distinct Ethereum addresses. Two independent Ethereum RPC providers agreed on the runtime at each address at block 26,392,435. They also agreed on the implementation slots of all 137 registry proxies. Three observed proxy implementations lie outside the registry. Both providers agreed on their runtime as well.

The 196 observed addresses represent 26 distinct runtimes. Sourcify exact matches cover 24 runtimes. The remaining two are the canonical ERC-1167 clone runtime and the independently reproduced NFTWithSVG runtime. Thirty-three clones embed the same verified EMAOracle implementation. Both NFTWithSVG deployments match the published compiler input after linking the verified NFTDescriptor library at the compiler-declared offset.

[Official deployment registry](https://github.com/88mphapp/88mph-contracts/tree/f4886f318d07e46e0f947d93354413711be1921c/deployments/mainnet) · [Pinned Ethereum observations](../../../drafts/130-88mph-v3/Ethereum-deployment-evidence.json)

## Public audit evidence

Trail of Bits identifies the 88mph V3 repository and reviewed commit 76cd9d1f on pages 4 and 8. The firm already has a directory entry. Function-level report bindings and status checks are pending.

[Trail of Bits report](https://raw.githubusercontent.com/trailofbits/publications/cea8fdcf4e28d7ded3571137157fe7e6afaf6e70/reviews/88mph.pdf) · [Reviewed source](https://github.com/88mphapp/88mph-contracts/tree/76cd9d1fc45e65f5d0f686621fe6af85c40aa140)

## Implementation history samples

Two providers agreed on the deployment-block implementation of the three proxies whose pinned targets fall outside the registry. For one proxy, the providers agreed on a change at adjacent blocks and on the upgrade event at that block. For the other two, the pinned target was already present at deployment. These observations leave other times between deployment and the pinned block open.

[Implementation history observations](../../../drafts/130-88mph-v3/Ethereum-implementation-history.json)

## Callable interface inventory

The verified interfaces contain 541 callable entries across 26 distinct runtimes, including each current implementation. The inventory resolves all 170 proxy routes, including 137 EIP-1967 proxies and 33 ERC-1167 clones.

[Verified callable interfaces](../../../drafts/130-88mph-v3/Verified-callable-interfaces.json) · [ERC-1167 routes](../../../drafts/130-88mph-v3/EMAOracle-clone-routes.json) · [NFTWithSVG reproduction](../../../drafts/130-88mph-v3/NFTWithSVG-reproduction.json)

The Trail of Bits comparison covers 53 repository paths present at the reviewed revision and observed in the verified deployment source bundles. The comparison records raw file hashes for each observation. Function-level scope still needs to be bound and checked.

[Trail of Bits source comparisons](../../../drafts/130-88mph-v3/Trail-of-Bits-source-comparisons.json)

## Defining source and reviewed revision

Each of the 541 callable entries has a defining file from the compiler AST. Against the Trail of Bits revision, 66 entries have identical normalized file contents, 267 have changed file contents, and 208 have defining paths absent from the reviewed checkout. These counts describe the comparison to this one report revision. The remaining report and dependency comparisons are pending before assigning Explorer statuses.

[Callable source comparisons](../../../drafts/130-88mph-v3/Trail-of-Bits-callable-source-comparisons.json)

## Additional report comparisons

The PeckShield V3 report identifies 93bbd88 as the audit revision on page 4. Page 5 identifies 24b9fcb as the post-fix revision. The Code4rena contest repository names seven priority contracts. Its source snapshot was present before the contest opened and its repository head remained the same through the contest window.

The provisional comparisons preserve the reviewed repository paths and file hashes for testing function-level scope.

[PeckShield V3 report](https://raw.githubusercontent.com/peckshield/publications/27204bfd8057a3f37a4c6d7593039e37288327dd/audit_reports/PeckShield-Audit-Report-88mphv3-v1.0.pdf) · [Code4rena contest report](https://code4rena.com/reports/2021-05-88mph) · [Contest scope](https://github.com/code-423n4/2021-05-88mph/blob/02675d672f7cc17e6bef95830f20443616f92f93/README.md) · [Source comparisons](../../../drafts/130-88mph-v3/PeckShield-and-Code4rena-source-comparisons.json)

## Catalog deployment reconciliation

The registry and pinned implementation routes identify 196 Ethereum addresses across 26 runtime classes. The direct and routed interfaces include 137 EIP-1967 proxies and 33 EIP-1167 clones. A comparison with the published catalog found three existing addresses, all in the xMPH entry. The xMPH proxy is the sole registered route to its implementation. The remaining 193 addresses are recorded with their exact direct runtime class, current implementation address where applicable, and callable interface counts.

[Address and implementation reconciliation](../../../drafts/130-88mph-v3/Catalog-deployment-reconciliation.json)

## Ethereum Functions Explorer catalog

The catalog adds the 193 reconciled Ethereum addresses and two earlier Vesting implementations, across 60 source and clone entries. The EIP-1967 class records all 136 remaining proxy addresses and each address’s pinned implementation. Thirty-three EMAOracle EIP-1167 clones use their own storage addresses and the verified implementation’s ABI. The source bundle preserves both independently reproduced NFTWithSVG deployments and their linked NFTDescriptor library.

The build has 989 callable rows. Trail of Bits’ repository scope and the explicitly named PeckShield and Code4rena targets are tied to their original reviewed revisions. The Trail of Bits manual coverage limitation for DInterestLens is recorded on its rows. Three Ownable rows match the shared OpenZeppelin file reviewed in a separate Chainsulting engagement. The earlier Vesting implementation at `0x6a5ad7216e11157eb0fb26174196b06abb3859f4` has confirmed runtime and historical slot evidence. Its exact source and ABI remain unresolved, so the build records the address and the outstanding provenance. The strongest evidence groups are 109 **Audited, same code**, 626 **Audited earlier version, code changed**, and 254 **No report found yet**.

[Pinned runtime and routing reads](../../../data/catalog/pinned-state-mph-v3-core-2026-12-21.json) · [Reviewed source scope](../../../data/supplements/full-version-mph-v3-core.v1.json) · [Unresolved audit search](../../../data/supplements/full-version-mph-v3-core-audit-search.v1.json)
