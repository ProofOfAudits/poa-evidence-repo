# Hop V1 on Ethereum

The Hop SDK registry and its pinned Ethereum routes support **51 live deployments and 1059 callable entries** at block **26,392,435**. The deployment census covers the ten L1 bridge endpoints, 37 messenger wrappers, the Ethereum CCTP adapter, the HOP token and two timelocks. It includes SDK-listed wrappers even when they are outside the current mapping at the pinned block. [Hop SDK registry](https://github.com/hop-protocol/hop/blob/3ae90badbed5708d72cec46d0efeb004a4d0c587/packages/sdk/src/addresses/mainnet.ts) · [DefiLlama](https://defillama.com/protocol/hop-protocol)

Blast and dRPC agreed on 266 release reads and 288 route and contract getter reads. All 51 deployments have Sourcify records. Fifty are exact matches and the original Timelock has a metadata-only match. No EIP-1967 or beacon route was present in the verified inventory. The mapped destinations, third-party bridge and messaging dependencies, protocol governance, and token references are in the getter receipts. The CCTP fee recipient is an externally owned account, with empty runtime from both providers. [Getter receipts](getter-receipts.json)

| Deployment | Ethereum address | Callables | Verified source |
| --- | --- | ---: | --- |
| L1_ERC20_Bridge | `0x3666f603cc164936c1b87e207f36beba4ac5f18a` | 46 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x3666f603cc164936c1b87e207f36beba4ac5f18a) |
| ArbitrumMessengerWrapper | `0x2d6fd82c7f531328bcaca96ef985325c0894db62` | 14 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x2d6fd82c7f531328bcaca96ef985325c0894db62) |
| ArbitrumMessengerWrapper | `0x39bf4a32e689b6a79360854b7c901e991085d6a3` | 14 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x39bf4a32e689b6a79360854b7c901e991085d6a3) |
| ArbitrumMessengerWrapper | `0x7feb7af8d5b277e249868acf7644e7bb4a5937f8` | 14 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x7feb7af8d5b277e249868acf7644e7bb4a5937f8) |
| ArbitrumMessengerWrapper | `0x9051dc48d27dab53dbab9e844f8e48c469603938` | 14 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x9051dc48d27dab53dbab9e844f8e48c469603938) |
| ArbitrumMessengerWrapper | `0xebc49b236ff1920c788ef3c0687a3a1b6fcb35f1` | 14 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0xebc49b236ff1920c788ef3c0687a3a1b6fcb35f1) |
| ArbitrumMessengerWrapper | `0xdd378a11475d588908001e0e99e4fd89abda5434` | 14 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0xdd378a11475d588908001e0e99e4fd89abda5434) |
| ArbitrumMessengerWrapper | `0xa0c37738582e63b383e609624423d052bfa4b316` | 14 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0xa0c37738582e63b383e609624423d052bfa4b316) |
| ArbitrumMessengerWrapper | `0x967f8e2b66d624ad544cb59a230b867ac3dc60dc` | 14 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x967f8e2b66d624ad544cb59a230b867ac3dc60dc) |
| ArbitrumMessengerWrapper | `0x468f5e5a77c78275c3a6df6a59ff5dbed2559f74` | 14 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x468f5e5a77c78275c3a6df6a59ff5dbed2559f74) |
| ArbitrumMessengerWrapper | `0x41bf5fd5d1c85f00fd1f23c77740f1a7eba6a35c` | 14 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x41bf5fd5d1c85f00fd1f23c77740f1a7eba6a35c) |
| BaseMessengerWrapper | `0x86ed3b8ad6b721fd3a2fa73c227987fb9ad3d1ae` | 16 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x86ed3b8ad6b721fd3a2fa73c227987fb9ad3d1ae) |
| BaseMessengerWrapper | `0x17b5ace1cd6b0d033431873826937f499eec2c95` | 16 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x17b5ace1cd6b0d033431873826937f499eec2c95) |
| BaseMessengerWrapper | `0x4a55e8e407609a3046804ca500bef6f5ebacb6f9` | 16 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x4a55e8e407609a3046804ca500bef6f5ebacb6f9) |
| HOPToken | `0xc5102fe9359fd9a28f877a67e36b0f050d81a3cc` | 33 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0xc5102fe9359fd9a28f877a67e36b0f050d81a3cc) |
| L1_ERC20_Bridge | `0x893246facf345c99e4235e5a7bbee7404c988b96` | 46 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x893246facf345c99e4235e5a7bbee7404c988b96) |
| L1_ERC20_Bridge | `0x22b1cbb8d98a01a3b71d034bb899775a76eb1cc2` | 46 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x22b1cbb8d98a01a3b71d034bb899775a76eb1cc2) |
| L1_ERC20_Bridge | `0x3d4cc8a61c7528fd86c55cfe061a78dcba48edd1` | 46 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x3d4cc8a61c7528fd86c55cfe061a78dcba48edd1) |
| L1_ERC20_Bridge | `0x3e4a3a4796d16c0cd582c382691998f7c06420b6` | 46 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x3e4a3a4796d16c0cd582c382691998f7c06420b6) |
| L1_ERC20_Bridge | `0x87269b23e73305117d0404557badc459ced0dbec` | 46 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x87269b23e73305117d0404557badc459ced0dbec) |
| L1_ERC20_Bridge | `0xf074540eb83c86211f305e145eb31743e228e57d` | 46 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0xf074540eb83c86211f305e145eb31743e228e57d) |
| L1_ERC20_Bridge | `0x36443fc70e073fe9d50425f82a3ee19fef697d62` | 46 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x36443fc70e073fe9d50425f82a3ee19fef697d62) |
| L1_ETH_Bridge | `0xb8901acb165ed027e32754e0ffe830802919727f` | 45 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0xb8901acb165ed027e32754e0ffe830802919727f) |
| L1_HOP_Bridge | `0x914f986a44acb623a277d6bd17368171fcbe4273` | 49 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x914f986a44acb623a277d6bd17368171fcbe4273) |
| L1_HopCCTPImplementation | `0x7e77461ca2a9d82d26fd5e0da2243bf72ea45747` | 7 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x7e77461ca2a9d82d26fd5e0da2243bf72ea45747) |
| LineaMessengerWrapper | `0x789ac91519a3344e4845e12870f3364e7df26d23` | 9 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x789ac91519a3344e4845e12870f3364e7df26d23) |
| LineaMessengerWrapper | `0x29cfb537c004f5852f5a7ded08be1fc3ba465850` | 9 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x29cfb537c004f5852f5a7ded08be1fc3ba465850) |
| OptimismMessengerWrapper | `0x4ef4c1208f7374d0252767e3992546d61dcf9848` | 16 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x4ef4c1208f7374d0252767e3992546d61dcf9848) |
| OptimismMessengerWrapper | `0xf0727b1eb1a4c9319a5c34a68bcd5e6530850d47` | 16 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0xf0727b1eb1a4c9319a5c34a68bcd5e6530850d47) |
| OptimismMessengerWrapper | `0xa45df1a388049fb8d76e72d350d24e2c3f7aebd1` | 16 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0xa45df1a388049fb8d76e72d350d24e2c3f7aebd1) |
| OptimismMessengerWrapper | `0xae26bbd1fa3083e1dae3aeaa2050b97c55886f5d` | 16 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0xae26bbd1fa3083e1dae3aeaa2050b97c55886f5d) |
| OptimismMessengerWrapper | `0x9fc22e269c3752620eb281ce470855886b982501` | 16 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x9fc22e269c3752620eb281ce470855886b982501) |
| OptimismMessengerWrapper | `0x9d3a7fb18ca7f1237f977dc5572883f8b24f5638` | 16 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x9d3a7fb18ca7f1237f977dc5572883f8b24f5638) |
| OptimismMessengerWrapper | `0x115f423b958a2847af0f5bf314db0f27c644c308` | 16 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x115f423b958a2847af0f5bf314db0f27c644c308) |
| OptimismMessengerWrapper | `0x6587a6164b091a058acba2e91f971454ec172940` | 16 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x6587a6164b091a058acba2e91f971454ec172940) |
| PolygonMessengerWrapper | `0x26a1fddacfb9f6f5072ee5636ed3429101e6c069` | 14 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x26a1fddacfb9f6f5072ee5636ed3429101e6c069) |
| PolygonMessengerWrapper | `0x1e1607db33d38715544e595a5d8f94557c487dfa` | 14 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x1e1607db33d38715544e595a5d8f94557c487dfa) |
| PolygonMessengerWrapper | `0x29d591ff46194ce3b0b813ce7940569fa06be7fa` | 14 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x29d591ff46194ce3b0b813ce7940569fa06be7fa) |
| PolygonMessengerWrapper | `0xaa1603822b43e592e33b58d34b4423e1bcd8b4dc` | 14 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0xaa1603822b43e592e33b58d34b4423e1bcd8b4dc) |
| PolygonMessengerWrapper | `0x1cd391bd1d915d189de162f0f1963c07e60e4cd6` | 14 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x1cd391bd1d915d189de162f0f1963c07e60e4cd6) |
| PolygonMessengerWrapper | `0x172cabe34c757472249ad4bd97560373fbbf0da3` | 14 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x172cabe34c757472249ad4bd97560373fbbf0da3) |
| PolygonzkMessengerWrapper | `0x053aa6d73cd1ea062130f053c7421724754e08d8` | 17 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x053aa6d73cd1ea062130f053c7421724754e08d8) |
| PolygonzkMessengerWrapper | `0x2af8821657973a9ca39248a7586fb588a4686630` | 17 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x2af8821657973a9ca39248a7586fb588a4686630) |
| Timelock | `0x22e3f828b3f47dacfacd875d20bd5cc0879c96e7` | 14 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x22e3f828b3f47dacfacd875d20bd5cc0879c96e7) |
| TimelockController | `0xeea8422a08258e73c139fc32a25e10410c14bd7a` | 25 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0xeea8422a08258e73c139fc32a25e10410c14bd7a) |
| XDaiMessengerWrapper | `0x80466247e0e3d56f95a0910e52c82c374f7d65cd` | 11 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x80466247e0e3d56f95a0910e52c82c374f7d65cd) |
| XDaiMessengerWrapper | `0xcc0aceb13a902d0bfba37ad5d876320c7b590099` | 11 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0xcc0aceb13a902d0bfba37ad5d876320c7b590099) |
| XDaiMessengerWrapper | `0x53b94faf104a484ff4e7c66bfe311fd48ce3d887` | 11 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x53b94faf104a484ff4e7c66bfe311fd48ce3d887) |
| XDaiMessengerWrapper | `0xd0bf9465e71a9011ac5b12a4a8cafac491283874` | 11 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0xd0bf9465e71a9011ac5b12a4a8cafac491283874) |
| XDaiMessengerWrapper | `0x8796860ca1677bf5d54ce5a348fe4b779a8212f3` | 11 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0x8796860ca1677bf5d54ce5a348fe4b779a8212f3) |
| XDaiMessengerWrapper | `0xc3d56808907f6a45042c7e81a8a7db72c5f7f9f6` | 11 | [Sourcify](https://sourcify.dev/server/v2/contract/1/0xc3d56808907f6a45042c7e81a8a7db72c5f7f9f6) |

## Audit scope

The Monoceros Alpha and Solidified reports name their reviewed revisions and scoped defining files. Solidified's PolygonWrapper.sol listing maps to PolygonMessengerWrapper.sol through the upstream Git rename. The audited revision contains the renamed source. Solidified also lists Timelock.sol, which the public reviewed tree omits. Those 14 callables carry audit found, code not confirmed. Monoceros Alpha excludes files outside its own scope list. The later OpenZeppelin 4.9 review is not used to credit the deployed 4.5.0 TimelockController and ERC20Votes source.

| Report | Reviewed revision | SHA-256 |
| --- | --- | --- |
| [Monoceros Alpha · Hop Protocol audit](https://raw.githubusercontent.com/hop-protocol/contracts/0726ffa0e14745134116e552178fd7e0edcfa8e6/audits/042021_MonocerosAlpha.pdf) | `f486cc2f1f5086f1fd7a3bba8645bc2b0fd700c2` | `3f7ef143e49e89b9b01960eb2c78077493c7bdd72aa9bdc6a83b2f5bda7bf855` |
| [Solidified · Hop Protocol audit and extension](https://raw.githubusercontent.com/hop-protocol/contracts/0726ffa0e14745134116e552178fd7e0edcfa8e6/audits/052021_Solidified.pdf) | `74a828a33d77a92cd69e93b8b807e4448894b39c` | `b98e5a4097fd9a13d63faba2556ec61c0649c881749034da178e715c7c4b4e32` |

| Audit status | Callable entries |
| --- | ---: |
| Audited, same code | 9 |
| Audited earlier version, code changed | 807 |
| Audit found, code not confirmed | 14 |
| No report found | 229 |
| Unchecked | 0 |
