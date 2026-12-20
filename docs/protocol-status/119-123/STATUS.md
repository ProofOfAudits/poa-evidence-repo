# DeFiLlama Ethereum protocol batch

This batch follows the five slots claimed in [draft PR #70](https://github.com/ProofOfAudits/poa-evidence-repo/pull/70). TVL is DeFiLlama's Ethereum observation for 2026-12-19. The deployment read is pinned to Ethereum block **26,392,435**, hash `0xb91f33be3eab6abc885f2ef8adfb404f72a328fb053c4a68180b635415222a54`.

| Candidate | Ethereum TVL (USD) | Deployment sources |
| --- | ---: | --- |
| Shift DeFi | 75,500,715 | [DeFiLlama adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/main/projects/shift-defi/index.js), with paired reads for its vault, reporter and private factory dependencies |
| Resupply | 31,793,389 | [Official Ethereum manifest](https://github.com/resupplyfi/resupply/blob/main/deployment/contracts.json) and [address guide](https://docs.resupply.finance/faq/contract-addresses.md) |
| Avant avETH | 23,282,054 | [Official Ethereum avETH, savETH and avETHx addresses](https://docs.avantprotocol.com/security/contract-addresses) |
| IPOR Fusion | 19,694,306 | [IPOR address registry](https://github.com/IPOR-Labs/ipor-abi/blob/HEAD/mainnet/addresses.json), [factory address guide](https://ipor.io/docs/build-on-fusion/developer-guide/addresses), and [official vault API](https://api.ipor.io/v2/fusion/vaults) |
| Bedrock uniETH | 15,930,756 | [Official Ethereum deployment list](https://github.com/RockX-SG/stake#5-official-deployment), reconciled with the [DeFiLlama adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/main/projects/unieth/index.js) |

Huma was screened as an initial candidate. Its Ethereum DeFiLlama methodology aggregates collateral and receivable holdings, including Morpho, Pendle and Obligate positions. The EVM audit links in the official audit index did not return the original PDFs. Bedrock replaced it in this batch. [Huma Ethereum adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/main/projects/huma-v2/index.js) · [Huma audit index](https://docs.huma.finance/ecosystem-resources/security-audits)

| Candidate | Addresses read | Runtime present | Source-matched Solidity builds compiled | Function selectors checked |
| --- | ---: | ---: | ---: | ---: |
| Shift DeFi | 16 | 16 | 15 | 393 |
| Resupply | 79 | 79 | 72 | 2,548 |
| Avant avETH | 11 | 11 | 10 | 252 |
| IPOR Fusion | 604 | 465 | 144 | 1,999 |
| Bedrock uniETH | 8 | 8 | 13 | 266 |
| Total | 718 | 579 | 254 | 5,458 |

The build counts can include implementations, linked libraries and other resolved code addresses beyond the initial registry entries. The counts treat each callable as a code-address and signature pair. They do not count proxy-routed duplicates.

## Deployment and audit evidence

Each inventory receipt records the runtime hash and pinned EIP-1967 slots for the registered entries, with a separate list of fetched dependency source results. The callable files compare verified ABIs to checksum-pinned Solidity compiler method identifiers. Canonical clone routes and the matched Shift proxy class are recorded in [route-proofs.json](route-proofs.json). The [source comparisons](reviewed-source-comparisons.json) record report digests, reviewed commit roles and defining-file comparisons for the reviewed files sampled so far.

- **Shift DeFi.** The deployed Vault source matches the platform re-audit revision `79ca6dc8623bbdd1a4aa9d616a1a4514f9799b72`. The report lists Vault on page 8 and labels the revision as the second platform re-audit on page 9. Paired reads identified two containers, three strategies and the private factory clone routes. Four private clones route to the same verified template. One container proxy matches a verified class outside its declared admin field, with identical metadata. Three strategy shells remain without qualifying source, as do some of the private-route targets. [Platform report](https://github.com/ShiftDeFi/shift-defi-platform/blob/3fb8495b364376d5c6b9b430949517fb923781d5/audits/Shift%20DeFi%20Platform%20Security%20Audit%20Report.pdf)
- **Resupply.** All 79 distinct manifest addresses had code at the pinned block. Six were external Curve pools or gauges with verified Vyper source. Three protocol receiver addresses are canonical clones of a verified template. The Treasury Manager implementation is source-matched, while the listed Treasury Manager proxy shell has no qualifying registry record. The original ChainSecurity assessment lists `7fe8a2921d70bb75bd22277aced5b991373138de` as the initial version and scopes the core and protocol folders. The initial-revision source comparisons do not establish the status of later assessed revisions. [ChainSecurity report](https://github.com/resupplyfi/resupply/blob/main/audits/ChainSecurity_Resupply_Resupply_audit.pdf)
- **Avant avETH.** The avETHx token and whitelist files are byte-identical to Cyfrin's August 2025 reviewed revision `1e2f0ad6ca387503fc63a8eb648cfcc78868bdf7`. PriceStorage matches under the repository's normalized comparison. RequestsManagerV2 differs from the June 2026 assessed revision `0738f33ebc960522187546446e62e7037413abbc`. The three listed Ethereum CCIP pool addresses and their explorer reference lack qualifying source records. [Cyfrin MAX report](https://github.com/Cyfrin/cyfrin-audit-reports/blob/main/reports/2025-08-28-cyfrin-avant-max-v2.0.pdf) · [Cyfrin V2 formal-verification report](https://github.com/Cyfrin/cyfrin-audit-reports/blob/main/reports/2026-06-25-cyfrin-avant-requestmanagerv2-FV-v2.0.pdf)
- **IPOR Fusion.** The registry and vault API supplied 604 candidate addresses, of which 465 had runtime at the historic boundary. The factory proxy routed to the source-matched `0xcdc4429cc74b0878c7cb47685c01d21c8bac0a1f` at the pinned block. Its shell returned Sourcify 404 on a targeted follow-up. Registry rate limits leave some other addresses unresolved, and 404 responses are recorded separately. BlockSec identifies `0edde73448888c4cd0e730292d1a99799d091f9f` as Version 1 and Protofire names `f62b4d43fcebdb3409ed7a5f6327107c482b8c4a` as an audited revision. [IPOR audit index](https://ipor.io/docs/build-on-fusion/developer-guide/security-and-audits)
- **Bedrock uniETH.** The eight listed code addresses and seven proxy or beacon slots were read with two providers. The two Pectra proxy shells have identical live runtime and resolved implementation slots. An independent build from the official repository reproduced the executable proxy bytes with a different metadata digest. Both shells remain without Sourcify or full Blockscout verification. The public PeckShield Pectra report names reviewed revision `1b82d389b4816ea9c0f1ee32c1766e6cb7a9bc09` and separately lists its fixes. [PeckShield report](https://github.com/RockX-SG/stake/blob/main/PeckShield-Audit-Report-Bedrock-Stake-v1.0.pdf)

The receipts record evidence for a draft. Catalog-wide status classification for the five builds, the four status checkers, and merge approval await closure of the source and deployment gaps above.
