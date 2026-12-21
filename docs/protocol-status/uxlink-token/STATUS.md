# UXLINK Ethereum token deployments

The Functions Explorer catalog covers six Ethereum addresses. Two deploy the legacy and replacement ERC-20 tokens, three deploy the report-listed V2 NFTs, and one is the UXUY token from UXLINK’s official Ethereum registry. All six deployments have verified source and compiler ABIs. The pinned runtimes and storage-slot reads match across two Ethereum providers.

| Ethereum contract | Address | Callable rows |
|---|---|---:|
| UXLINKToken legacy | `0x1a6b3a62391eccaaa992ade44cd4afe6bec8cff1` | 31 |
| UXLINKToken replacement | `0x3991b07b2951a4300da8c76e7d2c7edde861fef3` | 32 |
| UXMOONV2 | `0x096b7c2ff53c9c189049effb05bf962bb25bd464` | 37 |
| UXTRUSTV2 | `0x154aa6a67ff5c0c5fe65a71ab35927b92642b492` | 37 |
| UXFRENSV2 | `0xec43373d9eb8e60dc32cd03d70874ef01b134805` | 37 |
| UXUYTokenV2 | `0x7d1ffb62457442cb4ea07cd365e9eac947b9b8c5` | 40 |

[Official Ethereum token addresses](https://docs.uxlink.io/layer/api-and-sdk/smart-contracts-and-security/contracts) · [Pinned Ethereum reads](../../../data/catalog/pinned-state-uxlink-token-2026-12-21.json)

## Audit scope

PeckShield identifies the audit reference deployments for each ERC-20 token. The legacy and replacement defining UXLINKToken files match their separately cited testnet references. Exvul identifies the earlier replacement testnet deployment and expressly reviews its defining Manager file. The two Ethereum ERC-20 deployments use that same Manager source. Exvul’s review took place in September 2025, after the legacy token deployment. Its earlier UXLINKToken source differs from the replacement Ethereum file.

PeckShield’s NFT report names the three Ethereum NFT variants and identifies UXLINKV1 on Arbitrum as the reviewed representative. The variants share the reviewed representative’s exact UXNFTBASE and Manager source. The later constructor details are separate from those defining files. OpenZeppelin’s v4.9 release audit separately scopes ERC20Votes at `ca822213f2275a14c26167bd387ac3522da67fe9` and EIP712 at `91df66c4a9dfd0425ff923cbeb3a20155f1355ea`. Their deployed defining files differ from the scoped revisions.

The strongest status counts are 78 **Audited, same code**, 22 **Audited earlier version, code changed**, and 114 **No report found yet**. The report search found no public audit for UXUY’s own defining file. The older ERC721A v3 and OpenZeppelin v2 reports cover different major versions from the deployed dependency sources.

[Exact audit bindings](../../../data/supplements/full-version-uxlink-token.v1.json) · [Reviewed deployment receipts and source](../../../data/supplements/uxlink-token-reviewed-deployments.v1.json) · [Audit search records](../../../data/supplements/full-version-uxlink-token-audit-search.v1.json)
