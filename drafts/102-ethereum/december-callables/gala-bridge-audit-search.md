# Gala Bridge audit scope search

The Ethereum GalaConnect bridge proxy is `0x9f452b7cC24e6e6FA690fe77CF5dD2ba3DbF1ED9`. The address appears in Gala’s published `@gala-chain/gala-core-sdk` 1.2.1 bridge package (package SHA-256 `4796b8c7b0808bf24345bfc1b1d40fda8e482d76e26fb7304e6951a90759c921`). At the checked Ethereum block, the two-provider ERC-1967 evidence points at implementation `0x137d4247fe6dda542ded9e1eb617726a90f2d975`. [Gala SDK documentation](https://docs.gala.com/gala-core-sdk/next/api/bridge/functions/getEthereumBridgeContractByEnvironment/) · [Pinned SDK package](https://registry.npmjs.org/@gala-chain/gala-core-sdk/-/gala-core-sdk-1.2.1.tgz)

Gala’s official audit announcement says the AnChain and CertiK reports assess the new GALA token contract. The CertiK project page points to the Gala V2 token deployment at `0xd1d2eb1b1e90b638588728b4130137d262c87cae`. These reports do not establish the reviewed source of the bridge proxy or implementation. [Official audit announcement](https://news.gala.com/gala-games/galav2-contract-audits-and-details/) · [CertiK project](https://skynet.certik.com/projects/gala-games)

| Report lead | Document SHA-256 |
| --- | --- |
| [AnChain Gala V2 token audit](https://static.gala.games/audit/Anchain_Audit_GALAV2.pdf) | `f399bc7709e0bb245bcaffc4f0bf0db324725b772225d6483bcaeb7a243f3aec` |
| [CertiK Gala V2 token audit](https://static.gala.games/audit/Certik%20Audit%20Report%20-%20GALA%20v2.pdf) | `af3ae62ce11ec215337b8d2d15ba48f7262ef965ec4887f04c276cacc76399e7` |

The official GalaConnect launch and bridge update describe the product without identifying a matching bridge audit or reviewed commit. A separate GalaChain security notice describes unpublished audit records for its own incident. No public bridge report naming a reviewed source revision was located in these sources. The 39 verified Ethereum callables remain in the draft with the checked status “No report found yet.” [GalaConnect launch](https://news.gala.com/gala-games/galaconnect-is-here-your-gateway-to-galachain/) · [Bridge update](https://news.gala.com/gala-games/seamless-bridging-and-enhanced-galaconnect-capabilities/) · [GalaChain notice](https://news.gala.com/gala/galachain-security-incident-18-august-2026/) · [Callable inventory](gala-bridge-callables.json)
