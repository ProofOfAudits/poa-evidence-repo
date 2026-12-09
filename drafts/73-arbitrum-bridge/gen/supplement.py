"""Writes full-version-arbitrum-bridge.v1.json, the catalog report summary/candidate and the supplement report candidates.

Every comparison is recomputed here from the Sourcify/Blockscout sources in the collection and the public repositories
cloned under repos/ (git show <commit>:<path>). Every quote is checked on its page of the held PDF text (whitespace
squashed, ligatures repaired) before it is written.
"""
import json, os, sys, hashlib, collections, re
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, '/projects/sandbox/veersec/docs/evidence/full-versions-2026-11-21')
import fvlib  # noqa: E402  (ligature repair only)
from groups import groups, contracts, W  # noqa: E402
from compare import dep, show, compare  # noqa: E402
from report_candidates import cit, candidate, GATES  # noqa: E402

EV = W + '/ev/data'
WEB = W + '/web/products/proofofaudits/frontend/public/evidence'
PID = 'arbitrum-bridge'
sha = lambda s: hashlib.sha256(s.encode()).hexdigest()
DOCS = 'https://docs.arbitrum.io/audit-reports'
PAGES = {}


def pages(fname):
    if fname not in PAGES:
        PAGES[fname] = json.load(open(f'{W}/reports/{fname}.pages.json'))
    return PAGES[fname]


def squash(s): return re.sub(r'\s+', '', fvlib.repair(s.replace('\x00', 'f')))


def quote(rep, page, text):
    """The quote, whitespace-collapsed and ligature-repaired, after checking it is on the page."""
    q = ' '.join(fvlib.repair(text.replace('\x00', 'f')).split())
    pt = pages(rep['pdf'])['pages'][page - 1]
    assert squash(q) in squash(pt), f"{rep['id']}: quote not on page {page}: {q!r}"
    return cit(rep['sha256'], page, rep['_section'].get(page, 'Scope'), q)


def R(**k):
    k.setdefault('_section', {})
    d = pages(k['pdf'])
    assert d['sha256'] == k['sha256'], k['id']
    return k


U = lambda f: f'https://docs.arbitrum.io/audit-reports/{f}.pdf'
CS21 = R(id='fv-arbitrum-bridge-consensys-2021-11', firm='ConsenSys Diligence', title='Arbitrum Smart Contracts', date='2021-11-05',
         dateLabel='November 2021 · report date (review October 4 – November 5, 2021)', pdf='2021_11_05_consensys_diligence_security_audit_core_contracts_token_bridge',
         sha256='37a14b1e6d235eb604936d3bbc2a8c9348b5ce9386c079e9ef6d261a954ec158', repo='OffchainLabs/token-bridge-contracts', local='token-bridge-contracts',
         reviewedCommit='d730bc40932c24e239577d16b1737455ab75ee26', commitCite=(2, 'Our review focused on the commit hash d730bc40932c24e239577d16b1737455ab75ee26 .'),
         _section={2: 'Scope', 74: 'Appendix 1 - Files in Scope', 75: 'Appendix 1 - Files in Scope', 77: 'Appendix 1 - Files in Scope', 78: 'Appendix 1 - Files in Scope'},
         datePage=1, dateQuote='Date November 2021',
         note='The appendix lists every file in scope with its SHA-1; the reviewed commit d730bc40 of the Arbitrum monorepo (arb-bridge-eth and arb-bridge-peripherals packages) is public in OffchainLabs/token-bridge-contracts and OffchainLabs/arbitrum-classic.')
TOB23 = R(id='fv-arbitrum-bridge-trailofbits-2023-01', firm='Trail of Bits', title='Arbitrum Governance Security Assessment (Governance & Token Bridge)', date='2023-01-06',
          dateLabel='January 6, 2023 · report date', pdf='2023_06_23_trail_of_bits_security_audit_governance_report_governance_token_bridge',
          sha256='e7f5e7a43c37580d2c2352f71f85d6213fef75d952f014eaf84835220f213a9c', repo='OffchainLabs/token-bridge-contracts', local='token-bridge-contracts',
          reviewedCommit='b30dfcda019a5756061638677dae9b28384c7275', commitCite=(10, 'Arbitrum Token Bridge Repository https://github.com/OffchainLabs/token-bridge-contracts/ Version b30dfcda019a5756061638677dae9b28384c7275'),
          _section={10: 'Project Targets', 11: 'Project Coverage', 12: 'Project Coverage'}, datePage=1, dateQuote='January 6, 2023')
TOB22 = R(id='fv-arbitrum-bridge-trailofbits-2022-10', firm='Trail of Bits', title='Arbitrum Nitro Security Assessment (2 of 2)', date='2022-10-10',
          dateLabel='October 10, 2022 · report date', pdf='2022_10_22_trail_of_bits_security_audit_nitro_2_of_2',
          sha256='c316d96ec5dd350a9d69434c27b14267ea36d7c9a77436886c5912b1cc2bdeb1', repo='OffchainLabs/nitro', local='nitro',
          reviewedCommit='cc7bd52a5ba27087a86161073f272d1f79fefa0b', commitCite=(10, 'nitro/contracts Repository https://github.com/OffchainLabs/nitro Version cc7bd52a5ba27087a86161073f272d1f79fefa0b'),
          _section={10: 'Project Targets'}, datePage=1, dateQuote='October 10, 2022',
          note='The Solidity target is the contracts folder of OffchainLabs/nitro at cc7bd52a (later split out as OffchainLabs/nitro-contracts, whose src/ is that folder\'s src/).')
CS22 = R(id='fv-arbitrum-bridge-consensys-2022-06', firm='ConsenSys Diligence', title='Arbitrum Nitro Smart Contracts', date='2022-06-24',
         dateLabel='May 2022 · report date (review April 25 – June 24, 2022)', pdf='2024_06_24_consensys_diligence_security_audit_nitro_contracts',
         sha256='bec48ff434929d85ad8412c729294b6453e4b7f22731079f857449872e810ee9', repo='OffchainLabs/nitro', local='nitro',
         reviewedCommit='ae5c3ba600e6bd41b0e3a5090179f5f63cae6bb0', commitCite=(2, 'Our review focused on the files in contracts/src of github/OffchainLabs/Nitro @ ae5c3ba600e6bd41b0e3a5090179f5f63cae6bb0.'),
         _section={2: 'Scope'}, datePage=1, dateQuote='Date May 2022')
TOB2405 = R(id='fv-arbitrum-bridge-trailofbits-2024-05', firm='Trail of Bits', title='Offchain Labs BOLD and Delay Buffer Security Assessment (Summary Report)', date='2024-05-02',
            dateLabel='May 2, 2024 · report date', pdf='2024_05_02_trail_of_bits_security_audit_bold_delay_buffer',
            sha256='caf807954f5e0145431436266718ad86d7ee639631cf7694e97f7bce63e57ba5', repo='OffchainLabs/bold', local='bold',
            reviewedCommit='c4e068b568ff662f49ed191c5c3188ea7b6138b2', commitCite=(6, 'BOLD protocol Repository https://github.com/OffchainLabs/bold Version c4e068b568ff662f49ed191c5c3188ea7b6138b2'),
            _section={6: 'Project Targets', 11: 'Detailed Findings'}, datePage=1, dateQuote='May 2, 2024')
TOB2410 = R(id='fv-arbitrum-bridge-trailofbits-2024-10', firm='Trail of Bits', title='Nitro Contracts with BoLD Security Assessment (Summary Report)', date='2024-10-30',
            dateLabel='October 30, 2024 · report date', pdf='2024_10_30_trail_of_bits_security_audit_nitro_contracts_with_bold',
            sha256='ce67f507cf97051e21bd5d005aebc988d4dfc20a084a3b875096669732334175', repo='OffchainLabs/nitro-contracts', local='nitro-contracts',
            reviewedCommit='acb2fd2703b8bda7c1dc15090d4b09052db4766f', commitCite=(6, 'Nitro Contracts Repository https://github.com/OffchainLabs/nitro-contracts Version acb2fd2703b8bda7c1dc15090d4b09052db4766f'),
            _section={6: 'Project Targets', 7: 'Executive Summary'}, datePage=1, dateQuote='October 30, 2024',
            note='A diff review: page 7 limits the scope to the changes to the BoLD contracts between 6b42a38f (OffchainLabs/bold, audited in the August 2024 report) and acb2fd2. A file is credited only when it differs between bold@6b42a38f contracts/ and nitro-contracts@acb2fd27, so the reviewed change touched it.')
TOB2412 = R(id='fv-arbitrum-bridge-trailofbits-2024-12', firm='Trail of Bits', title='Offchain BoLD Fixes Summary Report', date='2024-12-26',
            dateLabel='December 26, 2024 · report date', pdf='2024_12_26_trail_of_bits_bold_fixes_security_review',
            sha256='acb054fc0b5965d1d703e70326b9bb91a6adba8c3ffa2f52f0c664b29ed67146', repo='OffchainLabs/nitro-contracts', local='nitro-contracts',
            reviewedCommit=None, commitCite=None, _section={7: 'Project Targets'}, datePage=1, dateQuote='December 26, 2024',
            note='The targets are nitro-contracts pull requests (325, 266, 214, 262, 263, 250, 230, 270, 265, 275) without a reviewed commit, so no deployed file can be compared with the reviewed code.')
TOBTEL = R(id='fv-arbitrum-bridge-trailofbits-2024-03', firm='Trail of Bits', title='L1-L3 Teleporter Security Assessment (Summary Report)', date='2024-03-18',
           dateLabel='March 18, 2024 · report date', pdf='2024_03_18_trail_of_bits_security_audit_l1_l3_teleporter',
           sha256='06b8ebf6f429a744aa157bdc6de8a51944352718a06161f94aee51b82c457080', repo='OffchainLabs/l1-l3-teleport-contracts', local='l1-l3-teleport-contracts',
           reviewedCommit='6a764526843965ace519c6e066fc8d90e9d43fbe', commitCite=(6, 'L1-L3 Teleporter Repository https://github.com/OffchainLabs/l1-l3-teleport-contracts Version 6a764526843965ace519c6e066fc8d90e9d43fbe'),
           _section={6: 'Project Targets', 9: 'Detailed Findings'}, datePage=1, dateQuote='March 18, 2024')
CSFR = R(id='fv-arbitrum-bridge-chainsecurity-2024-03', firm='ChainSecurity', title='Code Assessment of the Fund Distribution Smart Contracts', date='2024-03-20',
         dateLabel='March 20, 2024 · report date', pdf='2024_08_20_chainsecurity_security_audit_nova_fee_router_update_arbos_31',
         sha256='fe6a48a847909ac4bcbeb790fe579c4258878462fd59933e0f2c1e85826ec36f', repo='OffchainLabs/fund-distribution-contracts', local='fund-distribution-contracts',
         reviewedCommit='61f4f60384e2ecba8250287dfb2778ce30bd82b0', commitCite=(5, '2 19 March 2024 61f4f60384e2ecba8250287dfb2778ce30bd82b0 Final Version'),
         extraCommits=[('5d945cf8d2d100928117e1b523257ebd7146fef1', 5, '1 6 March 2024 5d945cf8d2d100928117e1b523257ebd7146fef1 Initial Version')],
         _section={5: 'Scope'}, datePage=1, dateQuote='March 20, 2024')
TOBDAC = R(id='fv-arbitrum-bridge-trailofbits-2024-08', firm='Trail of Bits', title='BoLD and DAC Rewards Updates Security Assessment', date='2024-08-05',
           dateLabel='August 5, 2024 · report date', pdf='2024_08_05_trail_of_bits_security_audit_bold_and_dac_rewards_updates',
           sha256='7e8972f2dc0c2e72f5a309991cada5e67b35b9a5eafbca4f5e5774c63312f3c1', repo='OffchainLabs/fund-distribution-contracts', local='fund-distribution-contracts',
           reviewedCommit='b390734d934e6d8b05b78e5ef38739c4b8e668b6', commitCite=(9, 'DAC-REWARDS Repository https://github.com/OffchainLabs/fund-distribution-contracts Version b390734d934e6d8b05b78e5ef38739c4b8e668b6'),
           _section={9: 'Project Targets'}, datePage=1, dateQuote='August 5, 2024')
TOBUE = R(id='fv-arbitrum-bridge-trailofbits-2025-07', firm='Trail of Bits', title='Offchain Labs Upgrade Executor Security Assessment (Summary Report)', date='2025-07-30',
          dateLabel='July 30, 2025 · report date', pdf='2025_07_30_trail_of_bits_upgrade_executor_report',
          sha256='e65e87da54d3b0b607f3a5d92767f64c7f528e39246e892a483ef819760236c4', repo='OffchainLabs/upgrade-executor', local='upgrade-executor',
          reviewedCommit='eaa9d607464abb8683a3fe526acbf6d877f924e0', commitCite=(4, 'Upgrade Executor Repository https://github.com/OffchainLabs/upgrade-executor Version eaa9d607464abb8683a3fe526acbf6d877f924e0'),
          _section={4: 'Project Targets', 5: 'Executive Summary'}, datePage=1, dateQuote='July 30, 2025',
          note='The review covered commit eaa9d60 and focused on its new executeCall function (page 5).')
REPORTS = [CS21, TOB23, TOB22, CS22, TOB2405, TOB2410, TOB2412, TOBTEL, CSFR, TOBDAC, TOBUE]
CATALOG_REPORT = TOB2410

TBC = 'packages/arb-bridge-peripherals/'
# One spec per credited defining file: (report, deployed source path, contract ids or None, reviewed repo path, commit, basis, file, (page, quote), decision)
# decision: 'same' (must compare same code), 'earlier' (must differ; weak earlier-version), 'later' (differs from a revision that is not
# an earlier version of the deployed file: no ruling), 'nocode' (no reviewed commit: no comparison).
S = []
def spec(rep, sp, cids, rp, commit, basis, file, cite, decision, note=None):
    S.append(dict(rep=rep, sp=sp, cids=cids, rp=rp, commit=commit, basis=basis, file=file, cite=cite, decision=decision, note=note))

# ConsenSys 2021 appendix (file list with SHA-1, commit d730bc40)
spec(CS21, 'arb-bridge-eth/contracts/libraries/Whitelist.sol', None, 'packages/arb-bridge-eth/contracts/libraries/Whitelist.sol', CS21['reviewedCommit'], 'scope-list',
     'Whitelist.sol', (75, './arb-bridge-eth/contracts/libraries/Whitelist.sol'), 'same')
spec(CS21, 'contracts/libraries/Cloneable.sol', None, 'packages/arb-bridge-eth/contracts/libraries/Cloneable.sol', CS21['reviewedCommit'], 'scope-list',
     'Cloneable.sol', (74, './arb-bridge-eth/contracts/libraries/Cloneable.sol'), 'same')
spec(CS21, 'contracts/bridge/Outbox.sol', None, 'packages/arb-bridge-eth/contracts/bridge/Outbox.sol', CS21['reviewedCommit'], 'scope-list',
     'Outbox.sol', (74, './arb-bridge-eth/contracts/bridge/Outbox.sol'), 'earlier',
     'The deployed Classic Outbox adds setBridge and isNitroReady for the Nitro migration (2022), after the reviewed commit.')
spec(CS21, 'contracts/bridge/Old_Outbox/OldOutbox.sol', None, 'packages/arb-bridge-eth/contracts/bridge/Old_Outbox/OldOutbox.sol', CS21['reviewedCommit'], 'scope-list',
     'OldOutbox.sol', (74, './arb-bridge-eth/contracts/bridge/Old_Outbox/OldOutbox.sol'), 'earlier',
     'The deployed Classic OldOutbox adds setBridge and isNitroReady for the Nitro migration (2022), after the reviewed commit.')
GW = {'L1ArbitrumExtendedGateway.sol': (77, 'ethereum/gateway/'), 'L1ArbitrumGateway.sol': (77, 'ethereum/gateway/'), 'L1CustomGateway.sol': (77, 'ethereum/gateway/'),
      'L1ERC20Gateway.sol': (77, 'ethereum/gateway/'), 'L1GatewayRouter.sol': (77, 'ethereum/gateway/'), 'L1WethGateway.sol': (77, 'ethereum/gateway/'),
      'GatewayRouter.sol': (78, 'libraries/gateway/'), 'TokenGateway.sol': (78, 'libraries/gateway/')}
TB_SAME = {('L1ArbitrumExtendedGateway.sol', 'arbitrum-custom-gateway-implementation'), ('L1ArbitrumExtendedGateway.sol', 'arbitrum-erc20-gateway-implementation')}
for f, (pg, folder) in GW.items():
    sp = f'contracts/tokenbridge/{folder}{f}'
    tob_dec = {'L1GatewayRouter.sol': 'later', 'L1WethGateway.sol': 'earlier'}.get(f, 'same')
    if f == 'L1ArbitrumExtendedGateway.sol':
        spec(TOB23, sp, ['arbitrum-custom-gateway-implementation', 'arbitrum-erc20-gateway-implementation'], sp, TOB23['reviewedCommit'], 'scope-folder', 'token-bridge-contracts/',
             (10, TOB23['commitCite'][1]), 'same')
        spec(TOB23, sp, ['arbitrum-weth-gateway-implementation'], sp, TOB23['reviewedCommit'], 'scope-folder', 'token-bridge-contracts/', (10, TOB23['commitCite'][1]), 'earlier',
             'The deployed WETH gateway build marks _initialize virtual (OffchainLabs/token-bridge-contracts 42fe836b, February 2023), a change made after the reviewed commit.')
        spec(CS21, sp, ['arbitrum-weth-gateway-implementation'], TBC + sp, CS21['reviewedCommit'], 'scope-list', f, (pg, f'./arb-bridge-peripherals/contracts/tokenbridge/{folder}{f}'), 'earlier')
        continue
    if tob_dec == 'same':
        spec(TOB23, sp, None, sp, TOB23['reviewedCommit'], 'scope-folder', 'token-bridge-contracts/', (10, TOB23['commitCite'][1]), 'same')
        continue
    note = {'L1GatewayRouter.sol': 'The deployed router (token-bridge-contracts 162e9134, October 2022) is not an ancestor of the reviewed commit b30dfcda (November 2022), whose router adds _outboundTransferChecks that the deployed router does not have. The report reviewed a different revision, not an earlier version of the deployed file, so this credit records the comparison without an earlier-version ruling.',
            'L1WethGateway.sol': 'The deployed WETH gateway (token-bridge-contracts 42fe836b, February 2023) adds the setRedirectedExit override that disables tradable exits, after the reviewed commit.'}[f]
    spec(TOB23, sp, None, sp, TOB23['reviewedCommit'], 'scope-folder', 'token-bridge-contracts/', (10, TOB23['commitCite'][1]), tob_dec, note)
    spec(CS21, sp, None, TBC + sp, CS21['reviewedCommit'], 'scope-list', f, (pg, f'./arb-bridge-peripherals/contracts/tokenbridge/{folder}{f}'), 'earlier')
# Trail of Bits Nitro 2 of 2: the contracts folder of OffchainLabs/nitro at cc7bd52a
for sp in ['src/rollup/ValidatorWallet.sol', 'src/rollup/ValidatorWalletCreator.sol']:
    spec(TOB22, sp, None, 'contracts/' + sp, TOB22['reviewedCommit'], 'scope-folder', 'nitro/', (10, TOB22['commitCite'][1]), 'same')
# ConsenSys 2022: the files in contracts/src of nitro at ae5c3ba6
spec(CS22, 'src/libraries/UUPSNotUpgradeable.sol', None, 'contracts/src/libraries/UUPSNotUpgradeable.sol', CS22['reviewedCommit'], 'scope-folder', 'contracts/src/',
     (2, CS22['commitCite'][1]), 'same')
spec(CS22, 'src/rollup/RollupAdminLogic.sol', None, 'contracts/src/rollup/RollupAdminLogic.sol', CS22['reviewedCommit'], 'scope-folder', 'contracts/src/', (2, CS22['commitCite'][1]), 'earlier')
# Trail of Bits October 2024: the BoLD contract changes between bold@6b42a38f and nitro-contracts@acb2fd27
NC = TOB2410['reviewedCommit']
for sp in ['src/bridge/AbsInbox.sol', 'src/bridge/AbsOutbox.sol', 'src/bridge/Bridge.sol', 'src/bridge/Inbox.sol', 'src/bridge/SequencerInbox.sol',
           'src/libraries/DoubleLogicUUPSUpgradeable.sol', 'src/rollup/RollupProxy.sol', 'src/rollup/AbsRollupEventInbox.sol', 'src/osp/OneStepProofEntry.sol',
           'src/osp/OneStepProver0.sol', 'src/osp/OneStepProverMemory.sol', 'src/osp/OneStepProverMath.sol', 'src/osp/OneStepProverHostIo.sol',
           'src/rollup/RollupCore.sol', 'src/rollup/RollupUserLogic.sol']:
    spec(TOB2410, sp, None, sp, NC, 'scope-folder', 'nitro-contracts/', (6, TOB2410['commitCite'][1]), 'same')
spec(TOB2410, 'src/bridge/AbsBridge.sol', None, 'src/bridge/AbsBridge.sol', NC, 'scope-folder', 'nitro-contracts/', (6, TOB2410['commitCite'][1]), 'earlier',
     'The deployed AbsBridge adds the enqueueSequencerMessage change of nitro-contracts PR #230 (merged December 2024) and an Arbitrum One call blacklist (CallNotAllowed) that is in no public nitro-contracts commit.')
spec(TOB2410, 'src/challengeV2/EdgeChallengeManager.sol', None, 'src/challengeV2/EdgeChallengeManager.sol', NC, 'scope-folder', 'nitro-contracts/', (6, TOB2410['commitCite'][1]), 'earlier',
     'The deployed file is the nitro-contracts revision after PR #262 (merged November 2024), later than the reviewed commit.')
spec(TOB2410, 'src/rollup/RollupAdminLogic.sol', None, 'src/rollup/RollupAdminLogic.sol', NC, 'scope-folder', 'nitro-contracts/', (6, TOB2410['commitCite'][1]), 'earlier',
     'The deployed file is the nitro-contracts revision after PR #270 (merged December 2024), which reads minimumAssertionPeriod and validatorAfkBlocks from the config; later than the reviewed commit.')
# Trail of Bits May 2024 names EdgeChallengeManager.sol as a finding target (page 11) at bold c4e068b5
spec(TOB2405, 'src/challengeV2/EdgeChallengeManager.sol', None, 'contracts/src/challengeV2/EdgeChallengeManager.sol', TOB2405['reviewedCommit'], 'scope-list', 'EdgeChallengeManager.sol',
     (11, 'Target:contracts/src/challengeV2/EdgeChallengeManager.sol'), 'earlier')
# Trail of Bits December 2024: pull requests without a reviewed commit
PRN = {'src/bridge/AbsBridge.sol': ('230', 'small AbsBridge::enqueueSequencerMessage gas optimization'),
       'src/challengeV2/EdgeChallengeManager.sol': ('262', 'refactor: bold interfaces'),
       'src/rollup/RollupAdminLogic.sol': ('270', 'refactor: move hardcoded value to config')}
for sp, (n, title) in PRN.items():
    spec(TOB2412, sp, None, None, None, 'scope-folder', 'nitro-contracts/', (7, 'Repository https://github.com/OffchainLabs/nitro-contracts Version Upgrade instructions, 325, 266, 214, 262, 263, 250, 230, 270, 265, 275'),
         'nocode', f'Pull request {n} of the listed targets ("{title}", OffchainLabs/nitro-contracts) changes {sp}. The report states no reviewed commit, so the deployed file cannot be compared with the reviewed code.')
# L1 Teleporter
spec(TOBTEL, 'contracts/L1Teleporter.sol', None, 'contracts/L1Teleporter.sol', TOBTEL['reviewedCommit'], 'scope-list', 'L1Teleporter.sol', (9, 'Target:contracts/L1Teleporter.sol'), 'earlier',
     'The deployed L1Teleporter (l1-l3-teleport-contracts 3ea7eabe, a descendant of the reviewed commit) adds the skip-fee-token teleport type and replaces _setupRole with _grantRole.')
spec(TOBTEL, 'contracts/L2ForwarderPredictor.sol', None, 'contracts/L2ForwarderPredictor.sol', TOBTEL['reviewedCommit'], 'scope-folder', 'l1-l3-teleport-contracts/', (6, TOBTEL['commitCite'][1]), 'same')
# Fund distribution (loser stake escrow)
spec(CSFR, 'src/FeeRouter/DistributionInterval.sol', None, 'src/FeeRouter/DistributionInterval.sol', CSFR['reviewedCommit'], 'scope-list', 'DistributionInterval.sol', (5, 'DistributionInterval.sol'), 'same')
spec(CSFR, 'src/FeeRouter/ParentToChildRewardRouter.sol', None, 'src/FeeRouter/ParentToChildRewardRouter.sol', CSFR['reviewedCommit'], 'scope-list', 'ParentToChildRewardRouter.sol',
     (5, 'ParentToChildRewardRouter.sol'), 'earlier')
spec(TOBDAC, 'src/FeeRouter/ParentToChildRewardRouter.sol', None, 'src/FeeRouter/ParentToChildRewardRouter.sol', TOBDAC['reviewedCommit'], 'scope-folder', 'fund-distribution-contracts/',
     (9, TOBDAC['commitCite'][1]), 'earlier', 'The deployed router (fund-distribution-contracts fd8b88f1, July 2024, a descendant of the reviewed commit) switches to SafeERC20 safeApprove.')
# Upgrade Executor
spec(TOBUE, 'src/UpgradeExecutor.sol', None, 'src/UpgradeExecutor.sol', TOBUE['reviewedCommit'], 'scope-folder', 'upgrade-executor/', (4, TOBUE['commitCite'][1]), 'same',
     'The report reviewed commit eaa9d60, focusing on its executeCall function (page 5); the deployed UpgradeExecutor.sol is identical to the file at that commit.')

# ---------------------------------------------------------------- bindings and rulings
G = groups()
by_sp = collections.defaultdict(list)
for (cid, sp, cn), fs in G.items():
    by_sp[sp].append((cid, cn, fs))
bindings, rulings, results = [], [], []
for s in S:
    rep = s['rep']
    rows = [(cid, cn, fs) for cid, cn, fs in by_sp[s['sp']] if s['cids'] is None or cid in s['cids']]
    assert rows, s['sp']
    # one binding per distinct deployed text
    texts = collections.defaultdict(list)
    for cid, cn, fs in rows:
        texts[dep(cid, s['sp'])].append(cid)
    for d, cids in texts.items():
        b = dict(protocolId=PID, reportId=rep['id'], sourcePath=s['sp'], file=s['file'], pathBasis='exact-path', basis=s['basis'],
                 citation=quote(rep, *s['cite']), contractIds=sorted(set(cids)))
        notes = [s['note']] if s['note'] else []
        if s['decision'] != 'nocode':
            r = show(rep['local'], s['commit'], s['rp'])
            c = compare(d, r)
            same = c['state'] in ('identical', 'normalized', 'imports-only')
            assert same == (s['decision'] == 'same'), (rep['id'], s['sp'], cids, c['state'], s['decision'])
            b['codeMatch'] = dict(state='source-identical' if c['state'] == 'identical' else 'source-differs', reviewedCommit=s['commit'], repo=rep['repo'], repoPath=s['rp'],
                                  deployedSha256=sha(d), reviewedSha256=sha(r), changedLines=c['changedLines'], statements=c['statements'])
            if c['state'] == 'normalized': notes.append('The text differs only in comments, whitespace or licence lines; the code statements are identical.')
            if c['state'] == 'imports-only': notes.append('Only import statements differ (path or list); the other code statements are identical.')
            if s['decision'] == 'earlier':
                rulings.append(dict(protocolId=PID, documentSha256=rep['sha256'], sourcePath=s['sp'], contractIds=sorted(set(cids)), ruling='weak', reason='earlier-version',
                                    note=f"The report reviewed {s['rp']} at {s['commit'][:8]}; the deployed file differs ({c['changedLines']} changed lines, {c['statements']['changed']} changed statements)." + (' ' + s['note'] if s['note'] else '')))
            results.append((rep['id'], s['sp'], cids, c['state'], s['decision']))
        else:
            results.append((rep['id'], s['sp'], cids, 'no-commit', 'nocode'))
        if s['basis'] == 'scope-folder' and rep is TOB2410:
            notes.append('Diff-review scope (page 7): this file differs between OffchainLabs/bold 6b42a38f contracts/ and nitro-contracts acb2fd27, so the reviewed changes touched it.')
        if notes: b['note'] = ' '.join(notes)
        bindings.append(b)

# The October 2024 diff-scope check: every credited file changed between bold@6b42a38f/contracts and nitro-contracts@acb2fd27.
from compare import blobid  # noqa: E402
for s in S:
    if s['rep'] is TOB2410:
        a = blobid('bold', '6b42a38fc28f9b6a7864001fe797b9f07dad6357', 'contracts/' + s['sp']); z = blobid('nitro-contracts', NC, s['sp'])
        assert a and z and a != z, ('unchanged in the reviewed diff', s['sp'])


def report_entry(rep):
    cited = []
    if rep['commitCite']:
        cited.append(dict(sha=rep['reviewedCommit'], repo=rep['repo'], citation=quote(rep, *rep['commitCite'])))
    for c, pg, q in rep.get('extraCommits', []):
        cited.append(dict(sha=c, repo=rep['repo'], citation=quote(rep, pg, q)))
    e = dict(id=rep['id'], protocolId=PID, firm=rep['firm'], title=rep['title'], dateLabel=rep['dateLabel'], url=U(rep['pdf']), sha256=rep['sha256'],
             reviewedCommit=rep['reviewedCommit'], gates=dict(GATES), candidatePath=candidate_path(rep), citedCommits=cited, textKind='pdftotext', textExtractor='pypdf 7.3.1')
    if rep.get('note'): e['note'] = rep['note']
    return e


def candidate_path(rep):
    if rep is CATALOG_REPORT: return '/evidence/catalog/reports/' + CAT_NAME
    return f"/evidence/supplements/candidates/{rep['id'][3:]}.json"


def make_candidate(rep):
    claims = []
    if rep['commitCite']:
        claims.append(dict(claimId='reviewed-revision', kind='reviewed_revision', target=rep['reviewedCommit'], statement='The report names this revision as the reviewed code.',
                           sourceLocation=quote(rep, *rep['commitCite']), evidenceLevel='ai_extracted', notes=None))
    for s in S:
        if s['rep'] is rep and s['basis'] == 'scope-list':
            cid = f"scope-{s['file']}"
            if any(c['claimId'] == cid for c in claims): continue
            claims.append(dict(claimId=cid, kind='scope_file', target=s['rp'] or s['sp'], statement='The report names this file in its scope or as a finding target.',
                               sourceLocation=quote(rep, *s['cite']), evidenceLevel='ai_extracted', notes=None))
    if not any(c['kind'] == 'scope_file' for c in claims):
        s0 = next(s for s in S if s['rep'] is rep)
        claims.append(dict(claimId='scope-repository', kind='scope_statement', target=rep['repo'], statement='The report names this repository as its target.',
                           sourceLocation=quote(rep, *s0['cite']), evidenceLevel='ai_extracted', notes=None))
    dc = quote(rep, rep['datePage'], rep['dateQuote']); dc['section'] = 'Cover'; dc['locator'] = f"page:{rep['datePage']};section:Cover"
    c = candidate(f"full-versions-2026-12-09-{rep['id']}", U(rep['pdf']), 'Offchain Labs (docs.arbitrum.io audit reports)', rep['sha256'], rep['title'], rep['firm'], rep['date'],
                  rep['repo'], rep['reviewedCommit'], claims, DOCS, dc, rep['dateLabel'])
    c['candidate']['blockers'][-1]['detail'] = 'The report was obtained from the Arbitrum documentation audit reports page (docs.arbitrum.io/audit-reports).'
    c['validation']['blockers'] = c['candidate']['blockers']
    return c, dc


used = [r for r in REPORTS if any(b['reportId'] == r['id'] for b in bindings)]
# catalog report candidate + summary (name carries the candidate hash)
cand, dc = make_candidate(CATALOG_REPORT)
txt = json.dumps(cand, indent=1, ensure_ascii=False)
CAT_NAME = f"arbitrum-bridge-trailofbits-2024-10-{hashlib.sha256(txt.encode()).hexdigest()[:16]}.json"
summary = dict(id=PID, title=CATALOG_REPORT['title'], firm=CATALOG_REPORT['firm'], date=CATALOG_REPORT['date'], dateLabel=CATALOG_REPORT['dateLabel'], dateCitation=dc,
               url=U(CATALOG_REPORT['pdf']), sha256=CATALOG_REPORT['sha256'], reviewedCommit=CATALOG_REPORT['reviewedCommit'], scopeFiles=[], scopeCitations={},
               gates=dict(GATES), candidateUrl='/evidence/catalog/reports/' + CAT_NAME)
for root in (EV, WEB):
    for f in os.listdir(f'{root}/catalog/reports'):
        if f.startswith('arbitrum-bridge-'): os.remove(f'{root}/catalog/reports/{f}')
    open(f'{root}/catalog/reports/{CAT_NAME}', 'w').write(txt + '\n')
    open(f'{root}/catalog/reports/arbitrum-bridge-trailofbits-2024-10.summary.json', 'w').write(json.dumps(summary, indent=2, ensure_ascii=False) + '\n')
    for rep in used:
        if rep is CATALOG_REPORT: continue
        c, _ = make_candidate(rep)
        open(root + candidate_path(rep).replace('/evidence', ''), 'w').write(json.dumps(c, indent=1, ensure_ascii=False) + '\n')
    doc = dict(schemaVersion='poa-scope-supplement-v1', generatedAt='2026-12-09T00:00:00Z', reports=[report_entry(r) for r in used], bindings=bindings, creditRulings=rulings)
    open(f'{root}/supplements/full-version-{PID}.v1.json', 'w').write(json.dumps(doc, indent=1, ensure_ascii=False) + '\n')
json.dump([dict(report=a, sourcePath=b, contractIds=c, state=d, decision=e) for a, b, c, d, e in results], open(f'{W}/gen/binding-results.json', 'w'), indent=1)
print(len(bindings), 'bindings,', len(rulings), 'weak rulings,', len(used), 'reports')
for r in results: print(r[0][19:], r[1], r[2], r[3], r[4])
