# Pine Protocol Ethereum evidence

The initial inventory includes five Ethereum addresses from Pine’s official V3 deployment table and PINE governance documentation. Two Ethereum providers agree on the pinned runtimes and EIP-1967 storage reads for all five. The governance token, router, and rollover router are proxies, with separate implementation addresses recorded. The deployment table’s V3 control-plane address has pinned runtime bytes and needs an exact compiler source and ABI match.

[Official deployment table](https://github.com/pinedefi/pine-v3-contracts-deployment/blob/8936339db781af642655d02e4e338e76c8185809/README.md) · [PINE token registry](https://docs.pine.loans/faqs/usdpine-governance) · [Pinned runtime and routes](../../../drafts/pine-ethereum-versions/registry-runtime-reads.json) · [Creation and implementation candidates](../../../drafts/pine-ethereum-versions/creation-source-index.json)

## Reviewed source leads

Nassec’s V1 report names the three reviewed files and full Git revision. Quantstamp’s V2 report prints separate review checkpoints and whole-file SHA-256 values. The intake found 15 exact checksum matches across four verified compilation bundles. A matching import supplies provenance. Function credit requires a scoped defining contract. Scope and deployment evidence for earlier V1 and V2 routes and later V3 implementations must still be connected before publication.

[Publisher audit archive](https://docs.pine.loans/risk-and-security/smart-contract-audit) · [Report identities](../../../drafts/pine-ethereum-versions/reports.json) · [Quantstamp checksum comparisons](../../../drafts/pine-ethereum-versions/quantstamp-checksums.json)
