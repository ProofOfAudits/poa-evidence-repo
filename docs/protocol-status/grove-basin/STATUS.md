# Grove Basin on Ethereum

DefiLlama reports Ethereum TVL for the parent Grove Finance protocol. This catalog scope is Grove Basin, the liquidity-pool product in the [official Grove address registry](https://github.com/grove-labs/grove-address-registry/blob/d1b53214a549a8b628033fdd585ddbb486d36274/src/Ethereum.sol). The reference is Ethereum block 26,392,435.

| Registered deployment | Address |
| --- | --- |
| JTRSY Basin | `0xf08943f817e1F902dEbC884c7B19Ea5764594Ac9` |
| BUIDL Basin | `0xCBa428fB052B365557DAf52b744DFfF20d5FbEdD` |

Sourcify identifies direct, exact runtime matches for both deployments. [ChainSecurity's public Basin report](https://reports.chainsecurity.com/GroveLabs/ChainSecurity_GroveLabs_Basin_Audit.pdf) lists reviewed revisions and source scope. Its SHA-256 is `b9614a98ba251b53a11158d61a7e6fca42be6548cf2f0781051063e293d2ec2b`.

The dependency inventory, pinned runtime comparison, four status checks and independent review are in progress.

## Deployment verification gap

The [pinned deployment-verification inventory](https://github.com/ChainSecurity/dv-files/tree/41c17c09dca1ac408cb605e4852b4eb397e24a80/sky/grove-basin/ethereum) identifies 12 Basin deployments. Nine returned exact matches from Sourcify. Three dependencies had no Sourcify record and Blockscout returned HTTP 403:

| Required dependency | Address |
| --- | --- |
| JTRSY Chronicle rate provider | `0x29209ceCFeFa6f675E6f1f829320D67cE2b025E5` |
| BUIDL token redeemer | `0x73414528187A4986E2Af5D551fD14871b723E506` |
| JTRSY timelock | `0xA52dC9876aB4A9DB6dAfbb83410554086054d140` |

Two providers agree that JTRSY Basin routes to that rate provider at the pinned block. The protocol addition skill requires verified sources for its in-scope dependencies. The PR will stay in draft until those sources can be verified.
