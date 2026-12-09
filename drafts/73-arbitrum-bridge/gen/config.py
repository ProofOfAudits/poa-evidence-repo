import json
PID = 'arbitrum-bridge'
DOCS = ('https://docs.arbitrum.io/arbitrum-essentials/reference/contract-addresses (Arbitrum One column of the tables deployed on Ethereum (L1): core, '
        'cross-chain messaging, fraud proof and token bridge contracts; page read 2026-12-09). Page source: OffchainLabs/arbitrum-docs '
        'content/partials/_reference-arbitrum-contract-addresses-partial.mdx at d02a3fc67acf4c3c1f49b0fa028672b25e1a47f9 (committed 2026-11-27, '
        'sha256 05974fb1167dc98e1a31d55524fd6b50a06cff7520557baa8f3f38f79ab04776). L1Teleporter: OffchainLabs/l1-l3-teleport-contracts '
        'deployments/mainnet.json at cac2385fb4f12debf66e1bd8d98ec1ec3b9be8d6.')
DOC_NOTE = 'Listed as "{}" (Arbitrum One, Ethereum L1) on the Arbitrum docs Smart contract addresses page (OffchainLabs/arbitrum-docs d02a3fc6, read 2026-12-09).'
ADMIN = '0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103'
SECONDARY = '0x2b1dbce74324248c222f0ec2d5ed7bd323cfc425b336f0253c5ccfda7265546d'
C = []
def proxy(key, addr, impl, label, admin, note=None, extra=None):
    e = dict(key=f'arbitrum-{key}', address=addr, role='proxy surface', storage='self', proxyKind='eip1967', proxyOf=f'arbitrum-{key}-implementation',
             deploymentNote=note or DOC_NOTE.format(label), slotReads=[dict(slot=ADMIN, expectKey=f'arbitrum-{admin}', note='EIP-1967 admin slot')])
    if extra: e.update(extra)
    C.append(e)
    C.append(dict(key=f'arbitrum-{key}-implementation', address=impl, role='implementation', storage=f'arbitrum-{key}',
                  deploymentNote=f'EIP-1967 implementation of arbitrum-{key} at the pinned block.'))
def direct(key, addr, note, **kw):
    C.append(dict(key=f'arbitrum-{key}', address=addr, role='direct contract', storage='self', deploymentNote=note, **kw))

# Token bridge (L1)
proxy('gateway-router', '0x72ce9c846789fdb6fc1f34ac4ad25dd9ef7031ef', '0x52595021fa01b3e14ec6c88953afc8e35dff423c', 'L1 Gateway Router', 'l1-proxy-admin')
proxy('erc20-gateway', '0xa3a7b6f88361f48403514059f1f16c8e78d60eec', '0xb4299a1f5f26ff6a98b7ba35572290c359fde900', 'L1 ERC20 Gateway', 'l1-proxy-admin')
proxy('custom-gateway', '0xcee284f754e854890e311e3280b767f80797180d', '0xc8d26ab9e132c79140b3376a0ac7932e4680aa45', 'L1 Arb-Custom Gateway', 'l1-proxy-admin')
proxy('weth-gateway', '0xd92023e9d9911199a6711321d1277285e6d4e2db', '0x4b8e9b3f253e68837bf719997b1eeb9e8f1960e2', 'L1 Weth Gateway', 'l1-proxy-admin')
direct('l1-proxy-admin', '0x9ad46fac0cf7f790e5be05a0f15223935a0c0ada', DOC_NOTE.format('L1 Proxy Admin'))
# Core
C.append(dict(key='arbitrum-rollup', address='0x4dceb440657f21083db8add07665f8ddbe1dcfc0', role='proxy surface', storage='self', proxyKind='eip1967',
              proxyOf='arbitrum-rollup-admin-logic', deploymentNote=DOC_NOTE.format('Rollup'),
              routingNote='RollupProxy (AdminFallbackProxy, DoubleLogicERC1967Upgrade): calls from the EIP-1967 admin DELEGATECALL the primary implementation (RollupAdminLogic); all other calls DELEGATECALL the secondary implementation (RollupUserLogic) named in keccak256("eip1967.proxy.implementation.secondary") - 1.',
              slotReads=[dict(slot=ADMIN, expectKey='arbitrum-upgrade-executor', note='EIP-1967 admin slot (the admin calls reach RollupAdminLogic)'),
                         dict(slot=SECONDARY, expectKey='arbitrum-rollup-user-logic', note='Secondary implementation slot keccak256("eip1967.proxy.implementation.secondary") - 1: RollupUserLogic serves every non-admin caller')]))
C.append(dict(key='arbitrum-rollup-admin-logic', address='0x7fc126ff51183a78c5e0437467f325f661d8df17', role='implementation', storage='arbitrum-rollup',
              deploymentNote='Primary EIP-1967 implementation of arbitrum-rollup (RollupAdminLogic, reached by the admin).'))
C.append(dict(key='arbitrum-rollup-user-logic', address='0x6490ba0a60cc7d3a59c9eee135d9eed24553a60d', role='direct contract', storage='arbitrum-rollup',
              deploymentNote='Secondary implementation of arbitrum-rollup (RollupUserLogic): the rollup proxy DELEGATECALLs it for every caller other than the admin; the secondary slot read on arbitrum-rollup names it at the pinned block.'))
proxy('sequencer-inbox', '0x1c479675ad559dc151f6ec7ed3fbf8cee79582b6', '0x98a58adab0f8a66a1bf4544d804bc0475dff32c7', 'Sequencer Inbox', 'core-proxy-admin')
direct('core-proxy-admin', '0x554723262467f125ac9e1cdfa9ce15cc53822dbd', DOC_NOTE.format('CoreProxyAdmin'))
proxy('delayed-inbox', '0x4dbd4fc535ac27206064b68ffcf827b0a60bab3f', '0x7c058ad1d0ee415f7e7f30e62db1bcf568470a10', 'Delayed Inbox', 'core-proxy-admin')
proxy('bridge', '0x8315177ab297ba92a06054ce80a67ed4dbd7ed3a', '0xfe4749061fb052c354aac65b9fb0ccd7e20d2418', 'Bridge', 'core-proxy-admin')
proxy('outbox', '0x0b9857ae2d4a3dbe74ffe1d7df045bb7f96e4840', '0x3fff9bdc3ce99d3d587b0d06aa7c4a10075193b4', 'Outbox', 'core-proxy-admin')
proxy('classic-outbox-1', '0x760723cd2e632826c38fef8cd438a4cc7e7e1a40', '0x360861b7b245c968128f0a53d281adb1df760711', 'Classic Outbox', 'core-proxy-admin',
      note=DOC_NOTE.format('Classic Outbox') + ' First of the two Classic Outbox addresses.')
proxy('classic-outbox-2', '0x667e23abd27e623c11d4cc00ca3ec4d0bd63337a', '0x263a68002876e307804168795519da0b32cc62fe', 'Classic Outbox', 'core-proxy-admin',
      note=DOC_NOTE.format('Classic Outbox') + ' Second of the two Classic Outbox addresses.')
# Fraud proof
proxy('challenge-manager', '0xa5565d266c3c3ee90b16be8a5b13d587ef559fb0', '0x058e1cbb62096189bc7cc1fe08a0859905d969ea', 'ChallengeManager', 'core-proxy-admin')
for k, a, l in [('one-step-prover-0', '0x35fbc5f03d86e88973b06fb9c5a913d54abdf731', 'OneStepProver0'), ('one-step-prover-memory', '0xe0ba77e0e24de5369e3b268ea79fde716e2ec48b', 'OneStepProverMemory'),
                ('one-step-prover-math', '0xab9596a0aaf28bc798c453434ec2dc0f8f0bf921', 'OneStepProverMath'), ('one-step-prover-host-io', '0xa07cd154340cc74ecf156ffb9fb378ee29ca71cf', 'OneStepProverHostIo'),
                ('one-step-proof-entry', '0x4397fe1e959ba81b9d5f1a9679ddd891955a42d6', 'OneStepProofEntry')]:
    direct(k, a, DOC_NOTE.format(l))
# Discovered from the rollup at the pinned block
proxy('upgrade-executor', '0x3fffbadaf827559da092217e474760e2b2c3cedd', '0x3d745b8815f9be5bf053858165f8ab1f58c77932', None, 'upgrade-executor-proxy-admin',
      note='L1 UpgradeExecutor: owner() of arbitrum-rollup and the EIP-1967 admin of the rollup proxy at the pinned block; owner of the CoreProxyAdmin and L1 Proxy Admin.')
C[-1]['sourceRegistry'] = 'blockscout'
C[-1]['deploymentNote'] += ' Sourcify has no match for this address; the source is Blockscout\'s full verification, recompiled to the onchain runtime.'
direct('upgrade-executor-proxy-admin', '0x5613af0474eb9c528a34701a5b1662e3c8fa0678', 'ProxyAdmin of arbitrum-upgrade-executor (its EIP-1967 admin slot at the pinned block).')
proxy('rollup-event-inbox', '0x57bd336d579a51938619271a7cc137a46d0501b1', '0x6d576e220cb44c3e8ef75d0efbeb1ff041e2e4a5', None, 'core-proxy-admin',
      note='rollupEventInbox() of arbitrum-rollup at the pinned block.')
direct('validator-wallet-creator', '0x960953f7c69cd2bc2322db9223a815c680ccc7ea', 'validatorWalletCreator() of arbitrum-rollup at the pinned block.')
direct('loser-stake-escrow', '0x40cd7d713d7ae463f95ce5d342ea6e7f5cf7c999', 'loserStakeEscrow() of arbitrum-rollup at the pinned block (a ParentToChildRewardRouter).')
direct('l1-teleporter', '0xcbd9c6e310d6aadef9f025f716284162f0158992', 'L1Teleporter in OffchainLabs/l1-l3-teleport-contracts deployments/mainnet.json at cac2385fb4f12debf66e1bd8d98ec1ec3b9be8d6.')
# Validator wallets
C.append(dict(key='arbitrum-validator-wallet-template', address='0x5bc5fb83950bbbf156e433c5c098bfe533db4021', role='implementation', storage='arbitrum-validator-wallet',
              deploymentNote='template() of arbitrum-validator-wallet-creator at the pinned block: the ValidatorWallet logic behind every wallet the creator deploys.'))
WALLETS = [('0x7cf3d537733f6ba4183a833c9b021265716ce9d0', '0x3f92814930f43c6a1c6b133e5945e7b3338f33a6', 15447733),
           ('0x83215480db2c6a7e56f9e99ef93ab9b36f8a3dd5', '0x0ea6999172c1b4563695f76a52de73c848587b17', 15447565),
           ('0x56d83349c2b8dcf74d7e92d5b6b33d0badd52d78', '0x4561a4cda2cb8a61ed023785bc1817fdf685dcb3', 15476936),
           ('0x5a78b34072fdfddc606a4d9b0338d92fcb0ecf0e', '0x4479efab89d077973208aa3c141f9fe20bf5aa11', 15584639),
           ('0xf59caf75e8a4bfba4e6e07ad86c7e498e4d2519b', '0xccadc6b174becf31a35b818373e90391971a1c0c', 15630531),
           ('0xb0cb1384e3f4a9a9b2447e39b05e10631e1d34b0', '0x509e3cdc218d163db9a03678107b72e00163b061', 15691148),
           ('0x1b2988478be18a69de983ca50eaf21ef8de1248b', '0x8f2dc72a849e007a72a28a143f25fcbecd1dfe6b', 21765413),
           ('0x1769cbb7299d501b2a0705af412698ee03d26897', '0x81389a4c1e81fbba38017aa7629864ce71156f33', 21822574)]
C.append(dict(key='arbitrum-validator-wallet', address=WALLETS[0][0], role='proxy class', storage='Per-validator TransparentUpgradeableProxy storage; the sample instance is one validator wallet',
              proxyKind='eip1967', proxyOf='arbitrum-validator-wallet-template', implementations=['arbitrum-validator-wallet-template'],
              sampleNote=f'Sample: the wallet of the WalletCreated event of arbitrum-validator-wallet-creator at block {WALLETS[0][2]:,}. The creator emitted eight WalletCreated events before the pinned block; all eight wallets have this exact runtime and their implementation slot names the template.',
              instancesSource='WalletCreated(address,address,address,address) events of arbitrum-validator-wallet-creator 0x960953f7c69cd2bc2322db9223a815c680ccc7ea from its deployment to block 26,392,435',
              sameCode=[dict(address=w, label=f'Validator wallet (WalletCreated at block {b:,})', implementation='arbitrum-validator-wallet-template') for w, _, b in WALLETS[1:]]))
C.append(dict(key='arbitrum-validator-wallet-proxy-admin', address=WALLETS[0][1], role='direct contract', storage='self',
              deploymentNote=f'ProxyAdmin of the sample validator wallet (adminProxy of the WalletCreated event at block {WALLETS[0][2]:,}). Each wallet has its own ProxyAdmin; all eight have this exact runtime.',
              sameCode=[dict(address=a, label=f'ProxyAdmin of the validator wallet {w}', note=f'adminProxy of the WalletCreated event at block {b:,}') for w, a, b in WALLETS[1:]]))

NOT = [
    dict(item='L1 Weth 0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2 (listed in the token bridge table)', reason='The canonical WETH9 token, not an Arbitrum contract; the WETH gateway and the rollup (stakeToken()) call it as an external token.'),
    dict(item='Reader4844 0x15b25e3fb8419da4848a6f193bb9b43519d0d4ca (reader4844() of arbitrum-sequencer-inbox-implementation at the pinned block)', reason='No verified source: Sourcify has no match and Blockscout holds no verification (it is compiled from Yul, yul/Reader4844.yul in nitro-contracts). Its two callables (blob hashes and blob base fee) cannot be inventoried from verified source. Not submitted to any verifier (no writes outside GitHub).'),
    dict(item='Batch poster manager 0xd0fda6925f502a3a94986dfe7c92fe19ebbd679b (batchPosterManager() of arbitrum-sequencer-inbox)', reason='A Safe (GnosisSafeProxy) multisig account, not Arbitrum protocol code.'),
    dict(item='L2ForwarderFactory 0x791d2abc6c3a459e13b9adf54fb5e97b7af38f87 and L2Forwarder implementation 0xd81257b21327b811799991003c752e6aae9b60d4 (l1-l3-teleport-contracts deployments/mainnet.json)', reason='Arbitrum (L2) contracts: both providers return empty runtime on Ethereum at the pinned block.'),
    dict(item='L2 token bridge contracts, precompiles, L2 multicall, ResourceConstraintManager, RollupCreator and TokenBridgeCreator of the Arbitrum docs page', reason='Deployed on Arbitrum One (L2), not on Ethereum.'),
    dict(item='Arbitrum Nova and Arbitrum Sepolia columns of the Arbitrum docs page', reason='Other chains; this build is Arbitrum One on Ethereum.'),
    dict(item='Arbitrum DAO governance contracts on Ethereum (L1ArbitrumTimelock and the Security Council Safes that call the UpgradeExecutor)', reason='Arbitrum DAO governance, not listed on the bridge deployment page; the UpgradeExecutor they call is included.'),
]
cfg = dict(id=PID, name='Arbitrum Bridge', version='Arbitrum One Ethereum-side (L1) rollup, bridge, fraud-proof and token bridge contracts at block 26,392,435',
           deploymentSource=DOCS, evidenceMode='full', pinnedExtension='pinned-state-arbitrum-bridge-2026-12-09.json', storeRuntime='hash',
           reportSummary='reports/arbitrum-bridge-trailofbits-2024-12.summary.json', reportBindingPath='(?!)', catalogReportContracts=[],
           contracts=C, notIncluded=NOT,
           limitations=['The rollup proxy has two implementations: calls from its EIP-1967 admin (the UpgradeExecutor) reach RollupAdminLogic, every other caller reaches RollupUserLogic. Both are catalogued; the secondary implementation slot read at the pinned block binds RollupUserLogic to the rollup.',
                        'The eight validator wallets are TransparentUpgradeableProxy instances of the ValidatorWalletCreator template, each with its own ProxyAdmin; one sample wallet and one sample ProxyAdmin are catalogued and the other seven of each are checked for the same runtime.',
                        dict(computed='not-included')])
import sys
json.dump(cfg, open(sys.argv[1], 'w'), indent=1)
print(len(C), 'contracts')
