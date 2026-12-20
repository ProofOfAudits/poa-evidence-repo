# Nomad on Ethereum

Two Ethereum providers agreed on the pinned runtime at all 26 addresses in Nomad's Ethereum core and bridge registry. The ten live proxy routes name six implementations outside those registry addresses. Two providers agreed on the six implementation runtimes, the exact beacon routes, and the beacon's returned implementation at block 26,392,435.

The verified proxy source records an immutable beacon address in the runtime. The deployment evidence records its matched runtime hash and byte offset, the official beacon address, and two Ethereum providers' reads of the implementation stored at the beacon. All 32 observed addresses have a Sourcify source representative for the observed runtime hash.

[Official Ethereum deployment registry](https://github.com/nomad-xyz/config/blob/95881d0ed973e353a408abd141349c40ad39194d/production.json) · [Pinned deployment evidence](../../../drafts/131-nomad-ethereum/Ethereum-deployment-evidence.json)

## Audit evidence

Quantstamp's report identifies monorepo revision `17f055736e36a4b5b98ea767067b33305f985a8a` on page 1. The named auditors are Souhail Mssassi, Andy Lin and Alejandro Padilla Gaeta. The checksum appendix starting on page 17 identifies reviewed file paths and SHA-256 values. The comparison records that evidence separately from the published Git revision because some report checksums differ from the corresponding file bytes at that revision. Quantstamp already has an auditor directory record.

[Quantstamp report](https://raw.githubusercontent.com/nomad-xyz/docs/9df8b2b54514ba688f404f20adfa7ab460d7c2b5/docs/public/Nomad-Audit.pdf)

## Callable interface inventory

The matched source ABIs contain 318 callable entries across 24 distinct runtimes. All 32 observed deployments have verified runtime interfaces and all ten live proxy targets have verified implementation interfaces.

[Verified callable interfaces](../../../drafts/131-nomad-ethereum/Verified-callable-interfaces.json)

## Defining source comparison

Solidity 0.7.6 identifies the defining source for every callable entry across the 24 distinct verified runtimes. The comparison includes compiler selectors for 301 entries and compiler call kinds for 17 fallback or receive entries. Sixteen entries have defining files whose complete SHA-256 matches the report appendix. Another 275 have a named appendix file with different raw bytes at deployment, and 27 inherited entries have no located appendix path or matched source scope. Raw file differences establish different bytes. The companion Git-revision comparison records whether normalized statements changed and whether that revision matches the appendix checksum.

Catalog routing for the ten immutable-beacon proxies and the final four-status bindings remain pending.

[Defining source and Quantstamp report comparison](../../../drafts/131-nomad-ethereum/Quantstamp-reviewed-source-comparison.json)
