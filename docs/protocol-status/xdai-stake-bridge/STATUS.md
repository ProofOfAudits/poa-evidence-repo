# xDai Stake Bridge on Ethereum

The catalog covers 13 Ethereum deployments and 293 callable entries at block 26,392,435 (`0xb91f33be3eab6abc885f2ef8adfb404f72a328fb053c4a68180b635415222a54`). DefiLlama reported $165,893,192 in Ethereum TVL at screening. [DefiLlama](https://defillama.com/protocol/xdai-stake-bridge)

## Deployment census

The Gnosis address table and the project’s USDS migration document define the Ethereum deployment inventory. The current router, foreign bridge, validator manager and dedicated admin are included. The migration peripherals and earlier implementations still have deployed runtime and are marked as historical. [Gnosis deployment registry](https://github.com/gnosischain/documentation/blob/073283504d7196bef4491a40be1f73a216439f6c/docs/bridges/About%20Token%20Bridges/xdai-bridge.md) · [Migration deployment inventory](https://github.com/gnosischain/tokenbridge-contracts/blob/52afd25b05f1afa3347f2f18595748b2149df6aa/USDSMigration.md)

Blast and Tenderly agreed on all 45 pinned Ethereum reads, including runtime, EIP-1967 implementation and admin slots, the two legacy proxy implementation getters, and the foreign bridge validator getter. Sourcify source matched the pinned runtime at all 13 addresses. The Solidity compiler ABI and AST resolve each callable to its defining source. The transparent router proxy also exposes one explicitly dispatched interface function through its fallback. Its defining implementation and admin route are verified with the catalog.

| Contract | Ethereum address | Role | Sourcify record | Callables |
| --- | --- | --- | --- | ---: |
| XDaiForeignBridge | `0x257bdd093cab1bd39ebf837dcb60f33d031d7d49` | implementation | [9994553](https://sourcify.dev/server/v2/contract/1/0x257bdd093cab1bd39ebf837dcb60f33d031d7d49) · `exact_match` | 72 |
| XDaiForeignBridge | `0x3abd91b5564baf7966dca7a30bd50eacc9abed77` | Historical implementation, deployed code with no active cataloged proxy route | [42977854](https://sourcify.dev/server/v2/contract/1/0x3abd91b5564baf7966dca7a30bd50eacc9abed77) · `exact_match` | 73 |
| XDaiBridgePeripheral | `0x3b6669727927b934753b018eb421a84ed4eb0a43` | direct contract | [27969616](https://sourcify.dev/server/v2/contract/1/0x3b6669727927b934753b018eb421a84ed4eb0a43) · `exact_match` | 6 |
| EternalStorageProxy | `0x4aa42145aa6ebf72e164c9bbc74fbd3788045016` | proxy surface | [991498](https://sourcify.dev/server/v2/contract/1/0x4aa42145aa6ebf72e164c9bbc74fbd3788045016) · `match` | 8 |
| BridgeRouter | `0x691c025efa7ea1c87df256f2da9208e5345d40b1` | Historical implementation, deployed code with no active cataloged proxy route | [6434306](https://sourcify.dev/server/v2/contract/1/0x691c025efa7ea1c87df256f2da9208e5345d40b1) · `exact_match` | 17 |
| BridgeValidators | `0x6943a218d58135793f1fe619414ed476c37ad65a` | implementation | [1233426](https://sourcify.dev/server/v2/contract/1/0x6943a218d58135793f1fe619414ed476c37ad65a) · `match` | 17 |
| BridgeRouter | `0x74899961224538e423effd1a0ff3346adf3f4c56` | implementation | [9257520](https://sourcify.dev/server/v2/contract/1/0x74899961224538e423effd1a0ff3346adf3f4c56) · `exact_match` | 16 |
| XDaiBridgePeripheralForUsdsPreUsdsUpgrade | `0x7df0e6a8ba609a6cc3ab2fa33d953a3b5584f10c` | Historical migration peripheral with deployed runtime | [42977978](https://sourcify.dev/server/v2/contract/1/0x7df0e6a8ba609a6cc3ab2fa33d953a3b5584f10c) · `exact_match` | 6 |
| TransparentUpgradeableProxy | `0x9a873656c19efecbfb4f9fab5b7acdeab466a0b0` | proxy surface | [6674252](https://sourcify.dev/server/v2/contract/1/0x9a873656c19efecbfb4f9fab5b7acdeab466a0b0) · `exact_match` | 2 |
| ProxyAdmin | `0xd7e65a32bed4ce8cc57ec188f2bbb8016dc4b1cd` | Dedicated router proxy admin | [46828795](https://sourcify.dev/server/v2/contract/1/0xd7e65a32bed4ce8cc57ec188f2bbb8016dc4b1cd) · `exact_match` | 5 |
| EternalStorageProxy | `0xe1579debdd2df16ebdb9db8694391fa74eea201e` | proxy surface | [6765212](https://sourcify.dev/server/v2/contract/1/0xe1579debdd2df16ebdb9db8694391fa74eea201e) · `match` | 8 |
| XDaiBridgePeripheralForDaiPreUsdsUpgrade | `0xf676cc15eb6d15b794aec65bc20052afb53d9052` | Historical migration peripheral with deployed runtime | [42977982](https://sourcify.dev/server/v2/contract/1/0xf676cc15eb6d15b794aec65bc20052afb53d9052) · `exact_match` | 4 |
| XDaiForeignBridge | `0x166124b75c798cedf1b43655e9b5284ebd5203db` | Historical implementation, deployed code with no active cataloged proxy route | [2211325](https://sourcify.dev/server/v2/contract/1/0x166124b75c798cedf1b43655e9b5284ebd5203db) · `match` | 59 |

### Deployment boundaries

- The Gnosis Chain deployments, including the home bridge and its implementation, validator manager, block reward, interest receiver, helper, deposit contract, sDAI and wxDAI contracts, belong to the Gnosis-side deployment. Sepolia, Chiado and Goerli are test networks.
- The migration text labels home implementation `0xe6998b0c03d3cb9ee8c04f266e573c7fa8782846` as Ethereum in one list. The deployment table places it on Gnosis, and two Ethereum providers report empty runtime. The same Ethereum read is empty for the Gnosis USDS deposit contract `0x5c183c8a49aba6e31049997a56d75600e27ff8c9`.
- The historical Karpatkey keeper `0xc5cd1e53839eed4d0a38f80c610e77bd07120c90` returned empty Ethereum runtime on both providers. The shared governance Safe `0x42f38ec5a75accec50054671233dfac9c0e7a3f6` is a Safe deployment used as owner. The router’s dedicated ProxyAdmin is in the inventory.
- DAI, sDAI, USDS, the Sky conversion and savings contracts, and the separately deployed AMB and OmniBridge products are dependencies. The xDai router’s own callable entries are included, including entries that connect to those dependencies.
- The registry identifies Hashi and OpenGSN as discontinued bridge integrations. The former manager `0x9accfad714a1e670cd1f6dc666fe892d1d5547bd` still has runtime and the historical entrypoints on the in-scope bridge implementations are included in their ABIs. The deprecated Hashi system and external relayer infrastructure are separate deployment inventories.
- The read-only census includes the excluded Ethereum runtime observations. [Runtime receipts](ethereum-census-receipts.json)

## Audit scope

For the Gnosis reports, the reviewed scope is the actual Solidity changes in PR #7 up to the cited reviewed revision. The source comparison uses the PR base `ceb2546b60e62b6fb62b4fa6a2a8b0e38c49e52b` and requires a code change in the defining file before applying the scope. Omega lists files in its report. Quantstamp’s 5.4.1 appendix supplies published SHA-256 checks for individually scoped files. Flattened proxy and validator files are compared by defining contract body. OpenZeppelin proxy and ownership scope uses the applicable phase revision. The canonical Ownable and the deployed upgradeable variant have separate source provenance.

| Public report | Reviewed revisions | SHA-256 |
| --- | --- | --- |
| [Gnosis Ltd · xDAIBridge USDS upgrade final review](https://raw.githubusercontent.com/gnosischain/tokenbridge-contracts/52afd25b05f1afa3347f2f18595748b2149df6aa/docs/audits/xdai-bridge-usds-upgrade-gnosis-final.pdf) | `f53666fd4f83` on p. 3, `8af7fb221349` on p. 3 | `fa80ac9de1c644ae038d54bbaa0c9589b3106b85fc262e2c06a55da7a7010f2a` |
| [Gnosis Ltd · xDAIBridge USDS upgrade review](https://raw.githubusercontent.com/gnosischain/tokenbridge-contracts/52afd25b05f1afa3347f2f18595748b2149df6aa/docs/audits/xdai-bridge-usds-upgrade-gnosis.pdf) | `09d73fb144b3` on p. 3, `8af7fb221349` on p. 3 | `48ee77792863f23e1a456cba3d7db53202e3848f9e3aeeaf410244a08a5d1524` |
| [Omega · xDai Bridge USDS upgrade audit](https://raw.githubusercontent.com/gnosischain/tokenbridge-contracts/52afd25b05f1afa3347f2f18595748b2149df6aa/docs/audits/xdai-bridge-usds-upgrade-omega.pdf) | `859f4e68ae6f` on p. 3 | `fc5a2edbc7b4139678fa37e3e557e7c436665055c772f77e8db8384ab80a40c1` |
| [Quantstamp · POA Network TokenBridge 5.4.1 security assessment](https://raw.githubusercontent.com/poanetwork/tokenbridge/dd2075c35143922218ed3676bc9811496429af2a/audit/quantstamp/POA-Network-TokenBridge-contracts-5.4.1-security-assessment-report.pdf) | `feb0ba555cb8` on p. 1 | `41430ca61f60b678a97eb619ad0f93709d26d796766af568d4717b463571ab78` |
| [Quantstamp · POA Network TokenBridge extended security assessment](https://raw.githubusercontent.com/poanetwork/tokenbridge/73d500210546e2959536dc569f1aec5752077225/audit/quantstamp/POA-Network-Token-bridge-security-assessment-report.pdf) | `e2d3cdabee6d` on p. 1 | `c0b349584f03464da222ce3ec8b53a74d28d2366c5e8ea27bb9643876c213159` |
| [SmartDec · POA Network TokenBridge contracts v2.3.2 security assessment](https://raw.githubusercontent.com/poanetwork/tokenbridge/73d500210546e2959536dc569f1aec5752077225/audit/smartdec/POA-Network-TokenBridge-Contracts-v2-3-2-Security-Assessment.pdf) | `bbb97a63c900` on p. 8 | `a408007881f44ad8db6dcba70c1ea48835c84a2a059bf4d58546e05e2b6fae10` |
| [OpenZeppelin · Contracts 5.0 Release Audit](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/efaa6f78ab1dde05416246e801c0baaf4f900d49/audits/2023-10-v5.0.pdf) | `8fff87558944` on p. 7, `b027c3541c03` on p. 7 | `681c82a5473517130c616b5868e42217c05c79f976327153c25d2f72cd4e639e` |
| [OpenZeppelin · Contracts Release v5.1 Audit](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/8b591baef460523e5ca1c53712c464bcc1a1c467/audits/2024-10-v5.1.pdf) | `aba9ff61ac6d` on p. 5 | `b616df34851b6cc9b8d241a2ea4d5d7744bf94d009466a73eb90ddfd9eb5d26a` |

The ChainSecurity OmniBridge report names an `InterestConnector.sol` in a different product and folder. Its restricted file list does not include the xDai `erc20_to_native/InterestConnector.sol` used by these deployments. The catalog’s no-report entries are limited to that defining path. The reviewed-source ledger retains the alternatives for each comparison. [Comparison ledger](reviewed-source-comparisons.json)

| Audit status | Callable entries |
| --- | ---: |
| Audited, same code | 125 |
| Audited earlier version, code changed | 126 |
| Audit found, code not confirmed | 6 |
| No report found yet | 36 |
| Unchecked | 0 |

## Validation

The previous 136 protocol index records and 7,282 released evidence files are byte-for-byte unchanged. The two shared catalog indexes were regenerated for the new protocol.

The status checks use source-text commit role overrides for the Quantstamp 5.4.1 source table and the Omega scope, the existing OpenZeppelin phase-specific rule, and the explicit product and file exclusions described above. [Checker context](checker-context.patch)

The later OpenZeppelin v5.1 review names the transparent proxy in a diff-only scope. The defining proxy source still differs at that reviewed revision. The v5.2 release report names Clones.sol as its only proxy scope file. The SmartDec test compilation log lists UpgradeabilityStorage.sol. Its reference was recorded as a lead outside a scope listing and did not change the reported status. [OpenZeppelin v5.2 report](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/2875a0f78236a1b8f414cd6dd8726fc44997d34a/audits/2024-12-v5.2.pdf)
