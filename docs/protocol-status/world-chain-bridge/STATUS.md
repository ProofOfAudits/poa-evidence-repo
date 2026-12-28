# World Chain Bridge on Ethereum

DefiLlama reported $217.2 million of Ethereum TVL on December 28, 2026. The scope is the World Chain Bridge product on Ethereum at block 26,392,435.

The [official Ethereum deployment list](https://docs.world.org/world-chain/developers/world-chain-contracts.md#ethereum-mainnet) extends beyond the four bridge proxies in the [pinned Superchain Registry](https://github.com/ethereum-optimism/superchain-registry/blob/f03068f75ce200dd39c6f77639015cc6fc413d34/superchain/configs/mainnet/worldchain.toml). Pinned reads confirmed the bridge messenger, common ProxyAdmin, AnchorStateRegistry and SuperchainConfig as part of the deployment graph. The [registry receipt](registry-and-game-samples.json) records all 20 rows listed in the official Ethereum table.

Two providers read 16,077 game instances from DisputeGameFactory `0x069c4c579671f8c120b1327a73217D01Ea2EC5ea`. They agreed on the runtime of the first and last addresses, which represent two distinct bytecode layouts.

| Game sample | Ethereum address | Runtime size |
| --- | --- | ---: |
| First factory index | `0xDd92B0285Ff79A0268b2aA425Ab5247E0fB01c8e` | 216 bytes |
| Last factory index | `0x47599B1A2C86323f2e4B558c586AC049490De7f4` | 384 bytes |

Sourcify returned 404 and Blockscout returned 403 for both samples. The deployment-class inventory and source matching are incomplete. Scope evidence for the shared Bedrock Standard Bridge implementation applies to that source file. The dispute game verification and four status checks remain open.
