# Ethereum audit evidence for five DeFiLlama protocols

Ethereum mainnet block 26,392,435. The batch was selected on December 20, 2026 against the 120-build catalog and the open pull requests.

## Deployment scope

### Yuzu Money Marketplace

[Official deployments](https://yuzu-money.gitbook.io/yuzu-money/yuzu-marketplace/key-addresses.md)

| Address | Contract or dependency | Disposition |
| --- | --- | --- |
| 0xc9854f2af89d4d26837004d1e154bd3c3c1009b1 | yzSyrup | Included |
| 0x224e90591a2d63fb66e677d0561ea4a6ad1f098d | yzCash | Included |
| 0x19fa50cc96dc461fc16fc2a4a644188e1aa4a2de | Yuzu V3 routing facet | Included |
| 0x577c202011dd122bcb0ad1bf4a71e01e9f999b68 | YuzuILPV3 | Included from a pinned route |
| 0xc3e56dcbacbaa9030c2da2988652a41b8defafe6 | ProxyAdmin | Included from a pinned route |
| 0x1af1878e8d9e7263236529ecadacd345781538d0 | ProxyAdmin | Included from a pinned route |

### Sierra Protocol

[Official deployments](https://docs.sierra.money/building-with-sierra/blockchain-addresses.md)

| Address | Contract or dependency | Disposition |
| --- | --- | --- |
| 0xbceb5f6877d979ec621ae694da1102cb95691ad3 | SIERRA token natively issued on Ethereum | Included |
| 0x7706b1a531a7a8cb4c26d24cdc9ae4094a3e0302 | SPLUS token natively issued on Ethereum | Included |
| 0x6bf7788eaa948d9ffba7e9bb386e2d3c9810e0fc | SIERRA OFT bridged to Ethereum | Included |
| 0x2f831e8846733ee9f0ff05491f9c23450d48c4fb | Resolved lytPoolController | Included |
| 0xf6eb4b72b6049dea4170101e05d6eb0c396512b5 | Resolved poolAccessControl | Included |
| 0xf6066092c79b39f0dffa7b22f64c0aa00071da03 | Resolved serviceConfiguration | Included |
| 0x7cf6aff2e6729b408ff4257f2e53eec932cc762c | Resolved lytPoolController | Included |
| 0x22907783cd26c59149a4dcad8a0fde0d817a1f94 | Resolved poolAccessControl | Included |
| 0x19e024b9c4f67e3185994c27905834f12bf1b8a7 | LYTPoolAccessControlFactory | Included |
| 0x0bf2f23deaac37a5350c5e8e17445f77c6097989 | LYTPoolControllerFactory | Included |
| 0x5731d4d16b3618704be95893aa8bc79781b8a602 | PoolRegistry | Included |
| 0x574ad490fe8087b580db227a8ca7efb7c19dc8c4 | sanctionsRegistry | External RedStone sanctions registry. The verified implementation imports the RedStone registry, and Sierra consults it as a shared external service. |
| 0x1859161792cee3a4937f504e288a548f5c8a61fb | LYTPoolFactory | Included from a pinned route |
| 0xfd10892c8a1cac5b279ee22877dcc735db7b7833 | LYTPool | Included from a pinned route |
| 0xcf61fca91a839a0827d7e46827789123882978f7 | LYTPoolController | Included from a pinned route |
| 0x5bce783ce57e6dd9a30b76c2217a4800fb7e2b39 | LYTPoolAccessControl | Included from a pinned route |
| 0x519069876e31af367923a370d557d8fa116fa86c | LYTPoolServiceConfiguration | Included from a pinned route |
| 0xd3ce23c1cc1ae288496baf1a276a9b8640206fdd | LYTPoolRegistry | Included from a pinned route |

### KUMA Protocol

[Official deployments](https://docs.kuma.bond/kuma-protocol/developers/contract-addresses/ethereum.md)

| Address | Contract or dependency | Disposition |
| --- | --- | --- |
| 0x74e9e8d1365358f0ec416e24f723e36181b79a7b | MCAG KUMABondToken | Included |
| 0x8b853de26973b6c772b1e29bb127f1a60130a725 | MCAGAccessController | Included |
| 0xac472465be19191f3dc96bcb205285d7afc45baa | Blacklist | Included |
| 0xc28372b25ecf0c8acc21a3fd87d22ea13003918d | 52W\_US\_TBILL\_MCAGAggregator | Included |
| 0x357536c1d029cdc7fe588ffeca71db66d2b782aa | 2Y\_eGO\_CORP\_BOND\_MCAGAggregator | Included |
| 0xdc888b8c76ef26852b6f6c0008d6e2f29a96cb50 | USK/USD (Price Feed) | Included |
| 0xa1048eef9c523304202daf480051a672e92c6888 | wUSK/USD (Price Feed) | Included |
| 0xd8689e8740c23d73136744817347fd6ac464e842 | wUSK/USK (Exchange Rate) | Included |
| 0x33da84dd937779f3edaccf87e7ddcdc216e0d1bf | MCAG Multisig | Generic Safe governance wallet |
| 0x238134c1d632f0a6719874f51e8152f912d9ab0a | KBCToken (KUMA Bond Clone Token) | Included |
| 0x5fad6f80312aee6f19784a7fc359f90d441163de | KUMAAccessController | Included |
| 0xdc024bf64f893a682008083e805c9a204f3d7dc9 | KUMAAddressProvider | Included |
| 0x6596a0df031674b28673cf4b0fccdae70dfd9daf | MCAGRateFeed | Included |
| 0xb5502747aabdca21e832951b4caaf739da33f450 | KUMA Multisig | Generic Safe governance wallet |
| 0x01bf66becdcfd6d59a5ca18869f494fea086cdfd | USK (US KUMA Interest Bearing Token) | Included |
| 0xaf4ce7cd4f8891ecf1799878c3e9a35b8be57e09 | wUSK (wrapped USK) | Included |
| 0x400e0202f84322421f8ad32ca61208bf8c62ad25 | USK\_KUMAFeeCollector | Included |
| 0xb1ab37ef0df6d2b8294e5fa2bf03a455e4951cda | USK\_KUMASwap | Included |
| 0xf2b5c482358dbaa495d442b57c163dbedbf7868e | EGK (EGO KUMA Bond-backed Interest Bearing Token | Included |
| 0x45eac983c3a535d4ef2c41c903b377945414d331 | EGOK\_KUMAFeeCollector | Included |
| 0xcb32e7455ee7574173ec89355b6a1c715e222fa1 | EGOK\_KUMASwap | Included |
| 0xa89d5fdec7bada2e52034e45bd52b608b7184c1d | KBCToken | Included from a pinned route |
| 0xb091c1292637c2576b691ebc38d06f9d6997338a | KUMAAddressProvider | Included from a pinned route |
| 0xab5459dd8bc238d270b1725c30fe229329a28f7b | MCAGRateFeed | Included from a pinned route |
| 0x3cd09352eebe8b9e302b83a59d90d19031290f80 | KIBToken | Included from a pinned route |
| 0xd4144c5a31c23059b6fa85c395b8bcd307773407 | KUMAFeeCollector | Included from a pinned route |
| 0x43ea73168b8f192dbdec088da29f2c5e517f6fcb | KUMASwap | Included from a pinned route |
| 0x94abc2880f0205ff170d0e6e20a2d9e35a851ab3 | KIBToken | Included from a pinned route |
| 0x25b23dd1b3432a55d405e17587594e17f9e74424 | KUMAFeeCollector | Included from a pinned route |
| 0x4cd485a0d20252ac3a145086052e5f661a15dcdf | KUMASwap | Included from a pinned route |

### CLever for CVX

[Official deployments](https://docs.aladdin.club/clever/contracts.md)

| Address | Contract or dependency | Disposition |
| --- | --- | --- |
| 0xfc08757c505ea28709df66e54870fb6de09f0c5e | CLever Treasury | Separate CLever DAO governance, token, or rewards distribution deployment outside the CVX locker and furnace scope. |
| 0x07867298d99b95772008583bd603cfa68b8c75e7 | TokenSale | Separate CLever DAO governance, token, or rewards distribution deployment outside the CVX locker and furnace scope. |
| 0x72953a5c32413614d24c29c84a66ae4b59581bbf | CLEV | Separate CLever DAO governance, token, or rewards distribution deployment outside the CVX locker and furnace scope. |
| 0x84c82d43f1cc64730849f3e389fe3f6d776f7a4e | CLEV Vesting | Separate CLever DAO governance, token, or rewards distribution deployment outside the CVX locker and furnace scope. |
| 0x94be07d45d57c7973a535c1c517bd79e602e051e | veCLEV | Separate CLever DAO governance, token, or rewards distribution deployment outside the CVX locker and furnace scope. |
| 0xd6efa5b63531e9ae61e225b02cbacd59092a35be | PlatformFeeDistributor | Included |
| 0x8fc7906fc6047679dad53c0c3b40e135486421e9 | VeFeeGateway | Separate CLever DAO governance, token, or rewards distribution deployment outside the CVX locker and furnace scope. |
| 0xaf59d144357dcc8a852ad601f27bf6310b657a7f | RewardClaimHelper | Separate CLever DAO governance, token, or rewards distribution deployment outside the CVX locker and furnace scope. |
| 0xfc7ea943f62aee5d40c0346dc45c464f74c35267 | SmartWalletWhitelist | Separate CLever DAO governance, token, or rewards distribution deployment outside the CVX locker and furnace scope. |
| 0xb992e8e1943f40f89301ab89a5c254f567af5b63 | GaugeController | Separate CLever DAO governance, token, or rewards distribution deployment outside the CVX locker and furnace scope. |
| 0x4aa2afd5616beec2321a9efd7349400d4f18566a | CLEV Minter | Separate CLever DAO governance, token, or rewards distribution deployment outside the CVX locker and furnace scope. |
| 0xf05e58fcea29ab4da01a495140b349f8410ba904 | clevCVX | Included |
| 0x96c68d861ada016ed98c30c810879f9df7c64154 | CVXLocker | Included |
| 0xce4dcc5028588377e279255c0335effe2d7ab72a | Furnace | Included |
| 0x8958677ca44da460d487335c09c045fbd0c43382 | CVX product verifier | Included |
| 0x1104b4df568fa7af90b1bed1d78a2f71e748dc8a | CVX product zap | Included |
| 0x28c921adac4c1072658eb01a28da06b5f651ef62 | CVX product governor | Generic Safe governance wallet, confirmed from the governor getter and the source registry. |
| 0xbfb3a7a5fbb9207dea82fe06db4075b8caeda534 | CLeverCVXLocker | Included from a pinned route |
| 0x1f57286f7a8083fb363d87bc8b1dccd685dc87ee | ProxyAdmin | Included from a pinned route |
| 0xe64b336b5df8318fa485a1a96af5f8a553555285 | Furnace | Included from a pinned route |
| 0xbbd9099a5bff3b33c0f37015c553c93da726d49d | AladdinZap | Included from a pinned route |
| 0x12b1326459d72f2ab081116bf27ca46cd97762a0 | ProxyAdmin | Included from a pinned route |

### Ensuro V3

[Official deployments](https://docs.ensuro.co/protocol/deployments/)

| Address | Contract or dependency | Disposition |
| --- | --- | --- |
| 0xd81a8b5be59ceae0f9e27455a998b4fdac9fa0a3 | PolicyPool | Included |
| 0xa551285b49a29cbdbae7fc5c6a61fadc918ad224 | EToken | Included |
| 0x12a4f34d27b1d54defd4eb39799971e26d9025e7 | EToken | Included |
| 0x2cf13b8b1467ce1a651767dcd498c607955a7387 | EToken | Included |
| 0xfa9888b740031fa16e635244a6a33a5851980b34 | EToken | Included |
| 0x176057c7d384ffc8fee977615e4bf9c31f5341c2 | EToken | Included |
| 0xb375f428de1143bd08eb20151559a221744249c7 | EToken | Included |
| 0x2153fee80004e22a13f8d4306bf559e5e4d4f0a9 | PremiumsAccount | Included |
| 0x33918bdc50e021d057145e17d3f31ac97f589e1d | PremiumsAccount | Included |
| 0x644da701e26631dde184da081395ace07f49c162 | PremiumsAccount | Included |
| 0x0b2aed6e3526942bf7f9d886dafd9226a553bbdc | PremiumsAccount | Included |
| 0x585b9b700e557f3c314d5c50137d5d100b4b5a85 | PremiumsAccount | Included |
| 0x95ec92ee7539d2fe38f68d593f1451fa88452891 | RiskModule | Included |
| 0xd51002dc3617e9e5c91d414a9f630b4165c4f9bb | RiskModule | Included |
| 0xb0ff4889db7439582e31596d857baf4edbf5a623 | RiskModule | Included |
| 0x243604937883777753fb2fc0cb4cdd951706107b | RiskModule | Included |
| 0x09edb5935861b28bbd19bc1335770250f050611e | RiskModule | Included |
| 0xca0d8d067f6698c8ffa03a551b68d45bc728e545 | LPManualWhitelist | Included |
| 0x5fe11f30647899dca35f9f2f62b8c51856ae33e6 | CashFlowLender | Included |
| 0x367a03acd2f4df96871b891c0bad32b9f2f3a9d4 | Resolved ACCESS_MANAGER | Included |
| 0xb259d0267cdf1852714f6a3037551fd577170cf0 | underwriter | Included |
| 0x55bae6690d46ea94d7f05df7c80a85e322421fb6 | yieldVault | Included |
| 0x7529abff0f8665a4e7fcd532d0f528090435d10e | trustedForwarder | Included |
| 0x492e505ef2fd4ca30d60c9caa5becda56f074c6a | cooler | Included |
| 0xd74a28274c4b1a116add9857fc0e8f5e8fac2497 | Yield vault strategy 1 | Included |
| 0x707bd252464839678ff5f518df33da242a8d7ebd | Yield vault strategy 2 | Included |
| 0x67968cb356ff14273e974373111ff01ff91530ff | Yield vault strategy 3 | Included |
| 0xab7afa3e34d28bbce2c08471c5ef2e692bb8575b | Yield vault strategy 4 | Included |
| 0xdd71d390fa6087d7ae3d2ae3ac9e5a6bc2e1e570 | Yield vault strategy 5 | Included |
| 0x84bdaa06429f25085b2685ef7600cb4958961dd8 | Yield vault strategy 6 | Included |
| 0xc841f20f00f99f0416b4a0d3914b6294e1ad1179 | Yield vault strategy 7 | Included |
| 0x0db23d566fdd7c99a223c27ca66cd61117a50980 | Yield vault strategy 8 | Included |
| 0x58bceb6fb94e45058e06f34c0be60e6f11a4b902 | PolicyPool | Included from a pinned route |
| 0x6bf86ad735d7a4ee52c9c2a8d9e8a275e70f7895 | EToken | Included from a pinned route |
| 0xa695f844dfaecd3eba2234d39cc0fb96c2880fb7 | EToken | Included from a pinned route |
| 0xcd71f1e7e01926cc0c3f5257f3b49a73844d48bf | EToken | Included from a pinned route |
| 0x6192b45fe7ed857fb607c086eec69b1f237e4302 | EToken | Included from a pinned route |
| 0x495d416920ab6c9bba6b35f2f4ac1976ab50b191 | EToken | Included from a pinned route |
| 0x54012f190d3facadd0f6b66897e94f08d812577b | EToken | Included from a pinned route |
| 0x2dd9dbbeff5bc7569c669652bb9665e06cf55747 | PremiumsAccount | Included from a pinned route |
| 0x8ae72a3bbbe37cf5a31e3ca7100f129c6c62a2f2 | PremiumsAccount | Included from a pinned route |
| 0x09a1e8bbb53b523003bf7300e859458a0a04abd6 | PremiumsAccount | Included from a pinned route |
| 0x1a4a62d7aa58a079c7c6d28618423fd783012f43 | PremiumsAccount | Included from a pinned route |
| 0x0c798aa7d4638626f15af8021f2df47571d0a811 | PremiumsAccount | Included from a pinned route |
| 0x482b68999f31ad9b8eade27c3aee88779234e30e | RiskModule | Included from a pinned route |
| 0x19e8bad50f8bd3fc3b8967deea6b8d21c1a39160 | RiskModule | Included from a pinned route |
| 0x55b97fc162672ff15805ff9105ff9e52cb0b131a | RiskModule | Included from a pinned route |
| 0x43ebe21d7c64422d93249e0f2d91004a22d13e74 | RiskModule | Included from a pinned route |
| 0xe821f212d8f4d6f12979a2d085eb7e004ae933db | RiskModule | Included from a pinned route |
| 0xe43be3c635db0862a49b606ea2f3bd1205518bf5 | LPManualWhitelist | Included from a pinned route |
| 0xf9482f494d5883e2bd1052f91ced7e808880f089 | CashFlowLender | Included from a pinned route |
| 0x167107ec321f723c5a412968e19731cfcd16b823 | OutflowLimitedAMMSV | Included from a pinned route |
| 0x9ec1c481e77fe05aa3e55bee3ea21242a18e255b | Cooler | Included from a pinned route |

The Yuzu Marketplace build covers yzCash and yzSyrup. The CLever build covers the CVX locker, Furnace, clevCVX and their dependencies. The Sierra build includes the RedStone sanctions call in its dependency evidence and records the registry as a shared external service.

## Verification

| Status check | Passed |
| --- | ---: |
| Audited, same code | 329 |
| Audited earlier version, code changed | 717 |
| Audit found, code not confirmed | 418 |
| No report found yet | 556 |

2,020 callable entries across 115 contract records. Zero unchecked. The address scan found no overlap in 24 main and pending-PR catalog snapshots.

The website’s status export preserved all 120,178 prior callable rows. Both repository checks passed on the 130-build release. A separate Codex review approved the evidence.

The KUMA comparison receipt records the public Code4rena revision for the files that also appear in the later ChainSecurity report. The latter reviewed source could not be retrieved, so those entries are marked code not confirmed.
