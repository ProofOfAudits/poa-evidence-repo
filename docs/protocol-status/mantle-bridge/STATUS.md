# Mantle Bridge on Ethereum

DefiLlama reported $300.7 million of Ethereum TVL on December 28, 2026. The scope is the Mantle Bridge product on Ethereum at block 26,392,435. The official [Mantle GitHub deployment artifacts](https://github.com/mantle-xyz/mantle-v2/tree/de24e0e696955e8e45d4f4fcba9cc220331fbefa/packages/contracts-bedrock/deployments/mantle-mainnet) list the gateway proxies and historical implementations.

| Role | Pinned Ethereum address |
| --- | --- |
| Optimism Portal proxy | `0xc54cb22944F2bE476E02dECfCD7e3E7d3e15A8Fb` |
| Optimism Portal implementation | `0xe1399f54ba2597b4EaDA9E3450c34D393fb131A7` |
| L2 Output Oracle proxy | `0x31d543e7BE1dA6eFDc2206Ef7822879045B9f481` |
| Current OP Succinct output oracle implementation | `0x4059509ffb703b048d1e9ce3118f90e759076f50` |
| SystemConfig proxy | `0x427Ea0710FA5252057F0D88274f7aeb308386cAf` |
| Current SystemConfig implementation | `0x9ca047689261e35c9e507b1bb0b7443c2a436310` |
| Active oracle verifier gateway | `0x3b6041173b80e77f038f3f2c0f9744f04837185e` |

Two providers resolved the active oracle and SystemConfig implementations. Both have Sourcify matches. The registered historical oracle implementation `0xD1230865641561653406906Fb08873F011c19080` and SystemConfig implementation `0x6Dbb7D9C5dC60844B8CF442ddC6Be081c060B2E3` differ from the active destinations.

OpenZeppelin's [Mantle V2 Solidity report](https://www.openzeppelin.com/news/mantle-v2-solidity-contracts-audit) identifies `e29d360904db5e5ec81888885f7b7250f8255895` as a reviewed base. The deployed oracle source file matches the official [Mantle OP Succinct fork](https://github.com/mantle-xyz/op-succinct/blob/d23aeb72126ae7fa87b43ac09fde6428ab7dcf8a/contracts/src/validity/OPSuccinctL2OutputOracle.sol). Zellic’s [OP Succinct v3.0.0 report](https://github.com/mantle-xyz/op-succinct/blob/d23aeb72126ae7fa87b43ac09fde6428ab7dcf8a/audits/OP%20Succinct%20Zellic%20v3.0.0.pdf) cites upstream revision `530df8630562292a9629303528d51307df954aec`. The [source comparison](oracle-source-comparison.json) records 118 differing normalized statements between that reviewed file and the deployed file. The report SHA-256 is `82a69adc91dfde4a3cfe9eabba101dfc480dc4038cedaaa7fbb24463b6b6239a`. Two providers resolved the verifier gateway from the oracle. The expanded bridge dependencies, current report scope and normalized comparisons still need reconciliation. The register, callable inventory and four status checks remain open.
