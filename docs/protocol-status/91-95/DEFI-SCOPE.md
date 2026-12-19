# DeFi product scope

DefiLlama ranked CAP 93rd of projects with positive Ethereum TVL in the December 17 snapshot, at about $117.9 million. The adapter reads available asset balances from the cUSD vault. The CAP entry in this draft covers the distinct governance token. Its 21 classified entries apply to that deployment only. [DefiLlama API](https://api.llama.fi/protocol/cap) · [TVL adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/main/projects/cap-money/index.js) · [Official Ethereum addresses](https://docs.cap.app/developers/addresses.md)

| CAP product contract | Live proxy | Callable implementation ABI entries |
| --- | --- | ---: |
| cUSD | `0xcCcc62962d17b8914c62D74FfB843d73B2a3cccC` | 65 |
| stcUSD | `0x88887bE419578051FF9F4eb6C858A951921D8888` | 38 |
| Lender | `0x15622c3dbbc5614E6DFa9446603c1779647f01FC` | 36 |

dRPC and MEV Blocker returned identical code and proxy slots at block 26,650,877 for these three proxies, their implementations, and eight linked libraries. All runtime bytes matched the corresponding Sourcify on-chain records. The receipt includes full addresses, pinned runtime hashes, compilation targets and linked addresses. The 139 ABI entries still need defining-file report citations and all four status checks. [Live verification receipt](cap-core-live.json) · [CAP audit archive](https://docs.cap.app/resources/audits.md)

The 1inch entry covers the standalone v2 trading contract. The DefiLlama listing covers the wider 1inch Swap product. Axelar's Gas Service takes cross-chain fee payments, ENS covers name registration, and the Optimism entry covers L1 bridge transfers. The draft records the four statuses for those specific deployments. [Draft scope and function counts](STATUS.md)
