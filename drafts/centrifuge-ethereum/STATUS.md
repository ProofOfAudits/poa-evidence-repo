# Centrifuge Protocol Ethereum intake

This draft records the Ethereum core configuration and an original published audit. The function catalog has no new row from this intake.

## Primary sources

- [Pinned Ethereum mainnet configuration](https://github.com/centrifuge/protocol/blob/98c2e4b5e07d8e24340f6cf58f88fbfdcb8097c6/env/mainnet/ethereum.json), SHA-256 `91c26c7444240b8abebe39823fecbb869df0a142e954857c537e37720f08e065`. The configuration declares chain ID 1. See the [publisher deployment reference](https://docs.centrifuge.io/developer/protocol/deployments/).
- [Centrifuge v3.3 report, June 2026](https://github.com/centrifuge/protocol/blob/98c2e4b5e07d8e24340f6cf58f88fbfdcb8097c6/docs/audits/2026-06-yAudit-v3.3.pdf), SHA-256 `cc47a219d642bbb63bffa2a623f6b5183ea8df3e73c6c5eaa146ee345a761bfb`. The cover credits adriro. See the [publisher security index](https://docs.centrifuge.io/developer/protocol/security/).

## Deployment inventory

The pinned configuration contains 84 address fields across network roles, contracts and adapters. Their presence and inclusion at block 26,392,435 remain unverified. Product-specific pool deployments require a separate scope check.

| Configuration field | Address |
| --- | --- |
| `network.protocolAdmin` | `0x9711730060C73Ee7Fcfe1890e8A0993858a7D225` |
| `network.opsAdmin` | `0xd21413291444C5c104F1b5918cA0D2f6EC91Ad16` |
| `network.namespace` | `0x926702C7f1af679a8f99A40af8917DDd82fD6F6c` |
| `adapters.layerZero.endpoint` | `0x1a44076050125825900e736c501f859c50fE728c` |
| `adapters.layerZero.requiredDVNs.0` | `0x373a6E5c0C4E89E24819f00AA37ea370917AAfF4` |
| `adapters.layerZero.requiredDVNs.1` | `0x589dEDbD617e0CBcB916A9223F4d1300c294236b` |
| `adapters.layerZero.optionalDVNs.0` | `0x06559EE34D85a88317Bf0bfE307444116c631b67` |
| `adapters.layerZero.optionalDVNs.1` | `0x3a4636E9AB975d28d3Af808b4e1c9fd936374E30` |
| `adapters.layerZero.optionalDVNs.2` | `0xa59BA433ac34D2927232918Ef5B2eaAfcF130BA5` |
| `adapters.layerZero.dvnOverrides.arc.requiredDVNs.0` | `0x589dEDbD617e0CBcB916A9223F4d1300c294236b` |
| `adapters.layerZero.dvnOverrides.arc.requiredDVNs.1` | `0xa59BA433ac34D2927232918Ef5B2eaAfcF130BA5` |
| `adapters.layerZero.dvnOverrides.arc.optionalDVNs.0` | `0x06559EE34D85a88317Bf0bfE307444116c631b67` |
| `adapters.layerZero.dvnOverrides.arc.optionalDVNs.1` | `0x380275805876Ff19055EA900CDb2B46a94ecF20D` |
| `adapters.layerZero.dvnOverrides.arc.optionalDVNs.2` | `0x3a4636E9AB975d28d3Af808b4e1c9fd936374E30` |
| `adapters.axelar.gateway` | `0x4F4495243837681061C4743b74B3eEdf548D56A5` |
| `adapters.axelar.gasService` | `0x2d5d7d31F671F86C782533cc367F14109a082712` |
| `adapters.chainlink.ccipRouter` | `0x80226fc0Ee2b096224EeAc085Bb9a8cba1146f7D` |
| `adapters.hyperlane.mailbox` | `0xc005dc82818d67AF737725bD4bf75435d065D239` |
| `contracts.root.address` | `0x7Ed48C31f2fdC40d37407cBaBf0870B2b688368f` |
| `contracts.gasService.address` | `0xb24a39E0d965960cFDF785ba2cc31F7887cd4081` |
| `contracts.gateway.address` | `0xFB6571EC53d01499bD9a3Ce6B8A253Eb3583f681` |
| `contracts.multiAdapter.address` | `0x108a78487c9A2D5fd4435B64392D806392Bc0B92` |
| `contracts.envoy.address` | `0x9c33BfC1F916acDdA69146599EEF47e0fdf1D3B1` |
| `contracts.messageProcessor.address` | `0xC1b889bB488829aEeaA40B12eB833211F6BF7130` |
| `contracts.messageDispatcher.address` | `0x2ab034887b2DbDEE325c3a423F59E8FC4710F27E` |
| `contracts.shareTokenRegistrar.address` | `0x40528a15450A9347E4459cdcE8fa79EF08EeD4b4` |
| `contracts.escrowFactory.address` | `0x5041988148CD78D3618DE221DfAeaC3eA8D61BdD` |
| `contracts.spokeRegistry.address` | `0x6a5FDE6D790993a3E5d07d7D05F1345354470F48` |
| `contracts.snapshotQueue.address` | `0xB963B30630650B18b2B8a684f4790227829203b0` |
| `contracts.spoke.address` | `0xFD45a51C54D9A5C96019a61664AD69480c52ee97` |
| `contracts.spokeHandler.address` | `0x4585A2849aF9eb3038814E0b3A79c342F763D0E4` |
| `contracts.hubRegistry.address` | `0xC81236A945503DdA6eCC4E544A5060a554e58745` |
| `contracts.accounting.address` | `0x9c510f848F4126F862B229Ab642e2315e4c3F17f` |
| `contracts.holdings.address` | `0x24794f268Bec8900E97162cb1e76F7989A32fa68` |
| `contracts.shareClassManager.address` | `0xb611f9F9D4542f26381E1E2Da12a5FaEBE9A8996` |
| `contracts.hub.address` | `0x85056A78e79E5D17A9b25a09377EaA310f69B743` |
| `contracts.hubHandler.address` | `0xb00D3eCA56F1126e3C869510AA89d71B93AE3d11` |
| `contracts.protocolGuardian.address` | `0x92f6056041d1BB3228EB6FeB93e4C545213CAe3F` |
| `contracts.opsGuardian.address` | `0x8077dE93D12413aefF5EA51f832Aa839CC4BE666` |
| `contracts.refundEscrowFactory.address` | `0x2d7559233B0335a6725Ca6713625CBc22CcE5546` |
| `contracts.subsidyManager.address` | `0x5BB3906Fe098bb176839b8e6660A4eC4614a4eDC` |
| `contracts.asyncRequestManager.address` | `0x6Be399321C6c4Ea0C1446FA5bDC05DB4a01C3851` |
| `contracts.syncManager.address` | `0xEf63A0dFc7DC2a7AEb260256Eb6E22f557FAF9b1` |
| `contracts.vaultRouter.address` | `0x5Bd445D7E115bb5d170d521f193255b3802029be` |
| `contracts.asyncVaultFactory.address` | `0xC501Fc339B8EC0cA50FBb3656baF91F5938523F2` |
| `contracts.syncDepositVaultFactory.address` | `0x03aaEc9c00B0805814d7bf2bA896AAf7a051Ce78` |
| `contracts.freezeOnlyHook.address` | `0x8dB8b3aF30ed6f45502df6eA189880A723dd9715` |
| `contracts.fullRestrictionsHook.address` | `0x0174CCa4BcCA1B48939b6Eb35B99957aDA2E395D` |
| `contracts.freelyTransferableHook.address` | `0x802700cf7617D6cE44A818612956303F50bEacf2` |
| `contracts.redemptionRestrictionsHook.address` | `0x2492799b2405B536b315d4b910541B0Bf62b7450` |
| `contracts.queueManager.address` | `0xbCA5510CD6Facc5e68e232eBa9F4E2Ab57AB8075` |
| `contracts.accountingToken.address` | `0x1EccAB4CAEe39bb45dBde200Fab45c82BE554c93` |
| `contracts.adapterFailover.address` | `0xF399A8b6061a65f13C0a26FF0651f03dd3cca625` |
| `contracts.scriptHelpers.address` | `0x4a8b144884191374f3a4f75bb08b00fb6dA3b082` |
| `contracts.onchainPMFactory.address` | `0x2E53B943c0CF4B0bd4835e6ed236f4319E36b1f0` |
| `contracts.flashLoanHelper.address` | `0x0da15404979bb30B6299ab0c003640041bDdA9B6` |
| `contracts.onOffRampFactory.address` | `0xEc40fAF95a8E488F15228756225A8f0b55f567fF` |
| `contracts.shareManager.address` | `0xEE60164F414D1129315Edb65670EF155d57fD0f7` |
| `contracts.approvalGuard.address` | `0x0e51CC0e49c33CB8eA2dCc3b00e3E8FF207A3F36` |
| `contracts.circuitBreakerGuard.address` | `0x9E14fd297e20e0FF90cbe0265c6dd361419cB331` |
| `contracts.slippageGuard.address` | `0x9a91269B56c2900f19Bc0dB7E62B91cF93867D73` |
| `contracts.batchRequestManager.address` | `0x84c204480198A2780c00aca262FD96778031BB41` |
| `contracts.identityValuation.address` | `0x28F20EBD7c8c45453a6966Ed686b1B533b275595` |
| `contracts.oracleValuation.address` | `0xc8D9927E029Bf35A68e68D645c5fa4bEAE989D85` |
| `contracts.navManager.address` | `0x323a731F56bf2816b7B66b841FA800e1AA6dd676` |
| `contracts.simplePriceManager.address` | `0x3f813912ca7E2Efde7b7C5C4567AEB8599C89F1A` |
| `contracts.bridgeCircuitBreaker.address` | `0xCfCEec14c7cddF25A800c0Bc49a0Fa457cB4b605` |
| `contracts.tokenBridge.address` | `0xeB384BF896A8A45e6EA8993C050ACc511edEBeBC` |
| `contracts.layerZeroAdapter.address` | `0xcef7Df060d5c986F847bA8DA0EBe27FE78Faa7ac` |
| `contracts.layerZeroStandbyUnderlying.address` | `0xF9aac5916f5668d7d48244adE26C08344AcfA0df` |
| `contracts.layerZeroStandby.address` | `0x611996B4382F4473CD917162Ff611602F99B46a1` |
| `contracts.axelarAdapter.address` | `0x6B97779C95DFc5f3bD07E7d4C77796669A200e69` |
| `contracts.axelarStandbyUnderlying.address` | `0xF3E560dd7E7Edda6c2e41cb2E034219a5d4c7de5` |
| `contracts.axelarStandby.address` | `0x8e0B521Db25150905cf80F05fbF29f22bc64B65d` |
| `contracts.chainlinkAdapter.address` | `0x6b79Dc11d377dCF7bf006Cfd665DaeE1509c1249` |
| `contracts.chainlinkStandbyUnderlying.address` | `0x5E57F058Cc150Daa945Be04724052A5A47D5a027` |
| `contracts.chainlinkStandby.address` | `0xc95dd5E729876Ae15881af5e3c8314f45F598A3c` |
| `contracts.hyperlaneAdapter.address` | `0x156722A7827426D97cd7a9F15ad523873e75b271` |
| `contracts.hyperlaneStandbyUnderlying.address` | `0x40f9917b7008eFA8B5554E610A9D91eDbB488C9b` |
| `contracts.hyperlaneStandby.address` | `0x862a96f3552B5459A7c389E1698bE708e298e5BE` |
| `contracts.v33Migration.address` | `0x3f1Eb2DC6B31a0f7defE5f39345fC575839D3429` |
| `contracts.v33Migration.lockAdmin` | `0xd21413291444C5c104F1b5918cA0D2f6EC91Ad16` |
| `contracts.supervisorFactory.address` | `0xCA9b9ac1a185A726C55B1D5f77786142ECbDa319` |
| `contracts.stdHubPolicyFactory.address` | `0xdC2F29563C47775ae31BF61128f329ffaf463224` |

## Open evidence

The exact reviewed revision, contract and adapter coverage, pinned runtime and source identities, callable evidence, and independent review remain open.
