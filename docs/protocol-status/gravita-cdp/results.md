# Gravita CDP on Ethereum

The build records all 14 CDP Ethereum addresses from the [official registry](https://docs.gravitaprotocol.com/gravita-docs/about-gravita-protocol/smart-contracts.md) and [pinned deployment output](https://github.com/Gravita-Protocol/Gravita-SmartContracts/blob/239bf1e3c7b0f9e13684c97ae727fe9e0eb77fb2/scripts/deployment/output/mainnet.json), the 11 implementations serving those proxies, and two protocol-owned pricing adapters. The cutoff is Ethereum block 26,392,435. The capture reads 242 responses from Blast and dRPC and checks chain ID, runtime bytecode, slots and contract routes for agreement. The callable inventory comes from the matched Solidity sources and checksum-pinned compiler ABI and AST. There are 27 address records and 572 callable entries. The build ID is `94a02973012250a21f7f8bfad807c485e6b54c3bc44a43ec32d76987e8dc1834`.

| Contract key | Address | Role | Callable entries |
| --- | --- | --- | ---: |
| borroweroperations-proxy | [`0x2bCA0300c2aa65de6F19c2d241B54a445C9990E2`](https://etherscan.io/address/0x2bCA0300c2aa65de6F19c2d241B54a445C9990E2) | proxy surface | 2 |
| borroweroperations | [`0x9C4e709632B752b4744A37BD991Ba31F320fA82b`](https://etherscan.io/address/0x9C4e709632B752b4744A37BD991Ba31F320fA82b) | implementation | 38 |
| activepool-proxy | [`0x2b0024ecee0626E9cFB5F0195F69DCaC5b759Dc9`](https://etherscan.io/address/0x2b0024ecee0626E9cFB5F0195F69DCaC5b759Dc9) | proxy surface | 2 |
| activepool | [`0x2151e8b46642452Fa1bEDf985dF564b29aDA62eE`](https://etherscan.io/address/0x2151e8b46642452Fa1bEDf985dF564b29aDA62eE) | implementation | 32 |
| admincontract-proxy | [`0xf7Cc67326F9A1D057c1e4b110eF6c680B13a1f53`](https://etherscan.io/address/0xf7Cc67326F9A1D057c1e4b110eF6c680B13a1f53) | proxy surface | 2 |
| admincontract | [`0xF0e0915D233C616CB727E0b2Ca29ff0cbD51B66A`](https://etherscan.io/address/0xF0e0915D233C616CB727E0b2Ca29ff0cbD51B66A) | implementation | 65 |
| collsurpluspool-proxy | [`0x09dfdF392a56E4316e97A13e20b09C415fCD3d7b`](https://etherscan.io/address/0x09dfdF392a56E4316e97A13e20b09C415fCD3d7b) | proxy surface | 2 |
| collsurpluspool | [`0xdC44093198ee130f92DeFed22791aa8d8df7fBfA`](https://etherscan.io/address/0xdC44093198ee130f92DeFed22791aa8d8df7fBfA) | implementation | 31 |
| defaultpool-proxy | [`0x84446698694B348EaeCE187b55df06AB4Ce72b35`](https://etherscan.io/address/0x84446698694B348EaeCE187b55df06AB4Ce72b35) | proxy surface | 2 |
| defaultpool | [`0x53525a62e55B6002792B993a2C27Af70d12443e4`](https://etherscan.io/address/0x53525a62e55B6002792B993a2C27Af70d12443e4) | implementation | 32 |
| feecollector-proxy | [`0x4928c8F8c20A1E3C295DddBe05095A9aBBdB3d14`](https://etherscan.io/address/0x4928c8F8c20A1E3C295DddBe05095A9aBBdB3d14) | proxy surface | 2 |
| feecollector | [`0x1C0515190d651BB1714D699C71a92a1Ce96C6F25`](https://etherscan.io/address/0x1C0515190d651BB1714D699C71a92a1Ce96C6F25) | implementation | 39 |
| pricefeed-proxy | [`0x89F1ecCF2644902344db02788A790551Bb070351`](https://etherscan.io/address/0x89F1ecCF2644902344db02788A790551Bb070351) | proxy surface | 2 |
| pricefeed | [`0x783c9c9632E94E5E8056F0f2683b4307065B1Be5`](https://etherscan.io/address/0x783c9c9632E94E5E8056F0f2683b4307065B1Be5) | implementation | 31 |
| sortedvessels-proxy | [`0xF31D88232F36098096d1eB69f0de48B53a1d18Ce`](https://etherscan.io/address/0xF31D88232F36098096d1eB69f0de48B53a1d18Ce) | proxy surface | 2 |
| sortedvessels | [`0x5645788ac6eC2f2c6B3f831eB7e0c3685e53f360`](https://etherscan.io/address/0x5645788ac6eC2f2c6B3f831eB7e0c3685e53f360) | implementation | 39 |
| stabilitypool-proxy | [`0x4F39F12064D83F6Dd7A2BDb0D53aF8be560356A6`](https://etherscan.io/address/0x4F39F12064D83F6Dd7A2BDb0D53aF8be560356A6) | proxy surface | 2 |
| stabilitypool | [`0xfd0a258DE0C214b865aF502F3ADA72a9a9551853`](https://etherscan.io/address/0xfd0a258DE0C214b865aF502F3ADA72a9a9551853) | implementation | 52 |
| vesselmanager-proxy | [`0xdB5DAcB1DFbe16326C3656a88017f0cB4ece0977`](https://etherscan.io/address/0xdB5DAcB1DFbe16326C3656a88017f0cB4ece0977) | proxy surface | 2 |
| vesselmanager | [`0xF2f6dD29A5fdaa4e8443f195f06f400A592eB15e`](https://etherscan.io/address/0xF2f6dD29A5fdaa4e8443f195f06f400A592eB15e) | implementation | 87 |
| vesselmanageroperations-proxy | [`0xc49B737fa56f9142974a54F6C66055468eC631d0`](https://etherscan.io/address/0xc49B737fa56f9142974a54F6C66055468eC631d0) | proxy surface | 2 |
| vesselmanageroperations | [`0xA4eD0e150108ffD481bfa14367516e9f831CA944`](https://etherscan.io/address/0xA4eD0e150108ffD481bfa14367516e9f831CA944) | implementation | 40 |
| gaspool | [`0x40E0e274A42D9b1a9D4B64dC6c46D21228d45C20`](https://etherscan.io/address/0x40E0e274A42D9b1a9D4B64dC6c46D21228d45C20) | direct contract | 4 |
| timelock | [`0x57a1953bF194A1EF73396e442Ac7Dc761dCd23cc`](https://etherscan.io/address/0x57a1953bF194A1EF73396e442Ac7Dc761dCd23cc) | direct contract | 15 |
| debttoken | [`0x15f74458aE0bFdAA1a96CA1aa779D715Cc1Eefe4`](https://etherscan.io/address/0x15f74458aE0bFdAA1a96CA1aa779D715Cc1Eefe4) | direct contract | 33 |
| fixedpriceaggregator | [`0x894134a25a5faC1c2C26F1d8fBf05111a3CB9487`](https://etherscan.io/address/0x894134a25a5faC1c2C26F1d8fBf05111a3CB9487) | direct contract | 5 |
| wsteth2usdpriceaggregator | [`0xCA68ad4EE5c96871EC6C6dac2F714a8437A3Fe66`](https://etherscan.io/address/0xCA68ad4EE5c96871EC6C6dac2F714a8437A3Fe66) | direct contract | 7 |

One of the two protocol-owned adapters serves bLUSD and the other serves wstETH. Both appear in the [official deployment script](https://github.com/Gravita-Protocol/Gravita-SmartContracts/blob/239bf1e3c7b0f9e13684c97ae727fe9e0eb77fb2/scripts/deployment/deploy-pricefeeds.js) and match the pinned PriceFeed getter. All nine collateral oracle routes agreed between providers. The remaining feeds are external. The timelock is in scope. Its administrator, the DebtToken owner and the treasury lead to standard Safe accounts, which are shared governance infrastructure. Constellation is separately documented as a Rocket Pool staking product. The scope is the active Ethereum CDP system, excluding external collateral tokens, shared infrastructure, superseded proxy implementations and other chains.

| Collateral address | Primary oracle address at the pin |
| --- | --- |
| 0x7f39c581f595b53c5cb19bd0b3f8da6c935e2ca0 | 0xca68ad4ee5c96871ec6c6dac2f714a8437a3fe66 |
| 0xa35b1b31ce002fbf2058d22f30f95d405200a15b | 0xfabeb1474c2ab34838081bfddce4132f640e7d2d |
| 0xac3e018457b222d93114458476f3e3416abbe38f | 0x807502c8eadac82c3227249f8acf54d9d98f76d1 |
| 0xae78736cd615f374d3085123a210448e74fc6393 | 0x536218f9e9eb48863970252233c8f271f554c2d0 |
| 0xb9d7dddca9a4ac480991865efef82e01273f79c3 | 0x894134a25a5fac1c2c26f1d8fbf05111a3cb9487 |
| 0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2 | 0x5f4ec3df9cbd43714fe2740f5e3616155c5b8419 |
| 0xcd5fe23c85820f7b72d0926fc9b05b43e359b7ee | 0x5c9c449bbc9a6075a2c061df312a35fd1e05ff22 |
| 0xf1c9acdc66974dfb6decb12aa385b9cd01190e38 | 0x66ac817f997efd114edfcccdce99f3268557b32c |
| 0xf951e335afb289353dc249e82926178eac7ded78 | 0xec21b3e882ce09928cb397dcff31b15cbbd1e1c3 |

## Audit scope and status

[Dedaub’s April 3, 2023 assessment](https://raw.githubusercontent.com/Gravita-Protocol/Gravita-SmartContracts/239bf1e3c7b0f9e13684c97ae727fe9e0eb77fb2/Audit%20Reports/Dedaub%20Audit%20Report%20-%2023%20Apr%202023.pdf) has SHA-256 `373d4343c268be567c65c1fba40c088281a30ad4244661ce7822002c38e700b9`. PDF page 2 explicitly names Gravita revision `bfa97cb37dc0e2927e75b36753585140f25a26dd` and eight scoped Solidity files. All eight differ from the defining sources in the deployed build after the comparison normalization. PDF page 3 describes a delta audit relative to trusted Liquity revision `26ff1ce48b00d7632c459a9176574133b955b7be`. The Liquity revision is comparison material only. The same page specifically describes ActivePool as trusted and consulted outside the named scope. Issue-specific update commits do not expand the reviewed baseline.

[Omniscia’s May 17, 2023 Core Protocol Security Audit](https://web.archive.org/web/20240128054920id_/https://www.gravitaprotocol.com/audits/gravita-audit-report-omniscia-may-17-2023.pdf) was recovered from an Internet Archive capture of the official PDF. Its SHA-256 is `29b9366f1327325b914da645b80346df88391e1de8c113d90f4580d82572cfcc`. PDF page 2 identifies reviewed commit `5e45123d169a126a3055945373421e1bda5515b9` and follow-up revision `1f8d3c80e7`. Pages 3–4 list the scoped files against the May review and the earlier Gravita revision `bfa97cb37dc0e2927e75b36753585140f25a26dd`. Comparison at the assessed revisions supports five same-code entries defined in GasPool and BaseMath. The follow-up revision receives no reviewed credit. The separate June [Omniscia Crosschain OFT report](https://omniscia.io/reports/gravita-protocol-crosschain-oft-6495fb763fcbed001452a3e6/) covers a LayerZero repository. The Hats competition write-up does not provide a qualifying reviewed CDP revision. The status search included the held library reports and documented version rules.

| Status | Callable entries | Checker |
| --- | ---: | --- |
| Audited, same code | 5 | 0 failed, 0 unavailable |
| Audited earlier version, code changed | 265 | 0 failed, 0 unavailable |
| Audit found, code not confirmed | 0 | 0 failed, 0 unavailable |
| No report found yet | 302 | 0 failed, 0 unavailable |

An independent reviewer confirmed both assessments and their revisions and checked the 27-contract inventory, proxy routes, scope comparisons and callable-function totals.
