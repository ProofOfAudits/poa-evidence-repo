# Pine Protocol Ethereum evidence

The initial inventory includes five Ethereum addresses from Pine’s official V3 deployment table and PINE governance documentation. Two Ethereum providers agree on the pinned runtimes and EIP-1967 storage reads for all five. The governance token, router, and rollover router are proxies, with separate implementation addresses recorded. The deployment table’s V3 control-plane address has pinned runtime bytes and needs an exact compiler source and ABI match.

[Official deployment table](https://github.com/pinedefi/pine-v3-contracts-deployment/blob/8936339db781af642655d02e4e338e76c8185809/README.md) · [PINE token registry](https://docs.pine.loans/faqs/usdpine-governance) · [Pinned runtime and routes](../../../drafts/pine-ethereum-versions/registry-runtime-reads.json) · [Creation and implementation candidates](../../../drafts/pine-ethereum-versions/creation-source-index.json)

## Reviewed source leads

Nassec’s V1 report names the three reviewed files and full Git revision. Quantstamp’s V2 report prints separate review checkpoints and whole-file SHA-256 values. The intake found 15 exact checksum matches across four verified compilation bundles. A matching import supplies provenance. Function credit requires a scoped defining contract. Scope and deployment evidence for earlier V1 and V2 routes and later V3 implementations must still be connected before publication.

[Publisher audit archive](https://docs.pine.loans/risk-and-security/smart-contract-audit) · [Report identities](../../../drafts/pine-ethereum-versions/reports.json) · [Quantstamp checksum comparisons](../../../drafts/pine-ethereum-versions/quantstamp-checksums.json)

## Pool registry and upgrade history

The indexed factory events identify 327 separate pool addresses at the pinned block. Their runtime bytes agree between two providers. The 142 minimal proxies embed their target addresses directly. The other 185 have a pinned EIP-1967 beacon slot. The two beacon routes serve 182 ERC-721 event registrations and 3 SFT event registrations. Nine registry boundary events and five EIP-1967 upgrade routes were independently reproduced from Ethereum receipts.

The exact ABI and source graph compiled for 31 verified contracts in the intake. Each pool group needs a verified implementation before its ABI can enter the Explorer. Public verification for additional active and historical implementations is still unresolved. The draft records each address and pinned bytecode hash separately from the compiled ABI inventory.

[Pool registry and runtime hashes](../../../drafts/pine-ethereum-versions/pool-runtime-index.json) · [Pinned beacon routes](../../../drafts/pine-ethereum-versions/pool-beacon-routes.json) · [Event receipts](../../../drafts/pine-ethereum-versions/pool-registration-receipts.json) · [Proxy history](../../../drafts/pine-ethereum-versions/proxy-upgrade-routes.json)

The ERC-721 beacon has three confirmed implementation changes. The first two implementation addresses have verified public compiler inputs. The pinned current target at `0xd3de1104cf61d1f1dc418f9fc93c15f196a6d1c5` has runtime bytes from two providers and no exact source or ABI match from the registries checked. This limits current function coverage for its 182 pools. The three SFT pools point to `0x0bd560f9785cbb3a4b9555fef801b91ff1cae383`, whose verified compiler input matches the pinned runtime.

[Historical beacon routes](../../../drafts/pine-ethereum-versions/beacon-upgrade-history.json)
