# #67 Alchemix V2

Ethereum mainnet block 26,392,435.

## Catalog build (Kiro, 2026-12-09): complete, 0 not checked

Build: `data/catalog/alchemixv2-cacaded33bbc351f.json` (55 contracts, 841 callables, 34 defining files), config `scripts/catalog-sources/alchemixv2.json`, pinned state `data/catalog/pinned-state-alchemixv2-2026-12-09.json` (217 reads; ethereum.drpc.org and rpc.mevblocker.io agree at block 26,392,435). Display name: "Alchemix V2 (alUSD and alETH debt systems)".

**Official deployment list:** the [V2 docs VerifiedDeployments page](https://alchemix-finance.gitbook.io/v2/verifieddeployments.md) (read 2026-12-09, sha256 `62af1706…492b`, 25 addresses), cross-checked with the [deployments](https://github.com/alchemix-finance/deployments/tree/cd0740cf897deda5e4afc63a835f660271a3d91b/mainnet) and [v2-contracts](https://github.com/alchemix-finance/v2-contracts/tree/2b4ebfa619c4f3dd6ee48098a81e70ddb3369e53/deployments/mainnet) artifacts.

**Included:** the 22 docs addresses that are live (2 Alchemist proxies, 4 Transmuter proxies, 2 TransmuterBuffer proxies, 4 Yearn adapters, 7 whitelists, WETHGateway, the docs wstETH and rETH adapters), the implementations their EIP-1967 slots name, and every contract the debt systems call or name at the pinned block: alUSD and alETH tokens (`debtToken()`), the 18 source-verified adapters returned by `getYieldTokenParameters`, the five Alchemix Static Aave wrappers, the FRAX and frxETH Transmuters (`TransmuterBuffer.transmuter()`) with their implementations and the frxETH whitelist, the EthAssetManager and PoolAssetManager AMOs (`amos()` of the alETH buffer, called through `onERC20Received`), and both ProxyAdmins (EIP-1967 admin slots).

**Left out (config `notIncluded`, each with its reason):** 11 V1 contracts; 5 historical V2 implementations no proxy names; periphery that calls into the debt systems (gateways, autoleverage, conduits, keepers, migrators); adapters no Alchemist registers; separate products (ALCX, gALCX, staking, gauge controllers, other AMOs, multisig); external tokens; and contracts **without verified source**, which stay open (Sourcify submission was not allowed in this pass):
- the four disabled Static Aave adapters 0x10dea9d2…d3bf, 0x24002395…6df4, 0xb5e99961…18e9, 0x9b59f7fc…f5b and their wrappers 0xc5c0d3e2…8c75, 0xf350c6b7…2236, 0x59417c1b…097f, 0x400509d0…0f80 (exact rebuild in `data/drafts/67/closure/legacy-aave-source.json`);
- the FRAX Transmuter whitelist 0x7f50923e…8f68 (Blockscout partial only);
- the TransferAdapters 0x72a7cb4d…945a and 0xb4e7cc74…1b24;
- RewardRouter, RewardCollectors, VaultMigrationTools and old Yearn adapters (not called by included code).

**Reports:** Code4rena 2022-05 contest report (`https://code4rena.com/reports/2022-05-alchemix`, sha256 `3aa36f2d…3bd4`; scope = contest repository code-423n4/2022-05-alchemix, contracts-full; reviewed commit 71abbe68 from the finding links, de65c34c differs only in package.json) and Runtime Verification's Alchemix v2 audit (sha256 `5e1a3420…ba82`; scope lists AlchemistV2, AlchemicToken, TransmuterV2, TransmuterBuffer, WETHGateway, YearnTokenAdapter; reviewed commit b5f67710 is in a private repository). Evidence: `data/supplements/full-version-alchemixv2.v1.json` and `full-version-alchemixv2-audit-search.v1.json`.

| Status | Callables | Files |
| --- | ---: | --- |
| Audited, same code | 175 | TransmuterBuffer, WETHGateway, YearnTokenAdapter (4 docs adapters), Whitelist (8), EthAssetManager, docs WstETHAdapterV1 and RETHAdapterV1 (flattened: contract body identical) |
| Audited earlier version, code changed | 39 | VesperAdapterV1 (inherits MutexLock instead of Mutex), v2-foundry RETHAdapterV1 (Uniswap swap path), Multicall (3 copies) |
| Audit found, code not confirmed | 150 | AlchemistV2, TransmuterV2 (3 implementations), flattened YearnTokenAdapter: the contest copy differs, and Runtime Verification's private commit cannot be compared |
| No report found yet | 477 | OpenZeppelin 3.x/4.x files and inlined copies, AAVETokenAdapter, StaticAToken, WstETHAdapter, FraxEthAdapter, apxETHAdapter, PoolAssetManager, AlToken, AlEth |
| Not checked | 0 | |

Checks: `npm run manifest`, `npm run check`, `npm run verify` pass; the site check (`explorerSummaries()`) shows not-checked 0 for alchemixv2.

Open: the unverifiable contracts above; CertiK's May 2021 V1 assessment is listed on CertiK Skynet but its PDF could not be retrieved, so AlToken and AlEth stay "No report found yet". The draft files under `data/drafts/67` are earlier working evidence; the catalog build above supersedes their counts.

## Callable evidence

The [scope index](data/drafts/67/scope/README.md) covers 751 classified callable rows. Of these, 593 cite quoted report scope and 158 cite source and report-search receipts. The earlier 342-row checkpoint remains in `data/drafts/67/checkpoint.json`.

The two AMO instances of `multicall(bytes[])` have the status **Audit found, code not confirmed**. Their verified source bodies and custom error declaration match the ancestor included by the Code4rena contest scope annex. The complete contract comparison records the interface and declaration differences. The linked archive does not establish a reviewed revision for this file. See the [lineage receipt](data/drafts/67/closure/multicall-lineage.json).

Independent review is pending.

Three alETH whitelists and WETHGateway were added after reconciling the official deployment list. The four addresses have Sourcify exact matches and compiler-reproduced runtime at the pinned block. Their 37 callable rows are in the [official deployment source receipt](data/drafts/67/closure/official-verified-callables.json).

The four disabled Static Aave strategy adapters were rebuilt exactly from public Foundry revision `5c6c1c7999ac9c0cd1762f16173ed29232942c66`. The build matches full runtime at the pinned block and all four original creation inputs with constructor arguments. The [rebuild receipt](data/drafts/67/closure/legacy-aave-source.json) records 28 callables and their report-search results. The explorer source-verification gate remains open for these addresses.


## Official Ethereum deployment coverage

The [VerifiedDeployments page](https://alchemix-finance.gitbook.io/v2/verifieddeployments.md) was retrieved on 2026-12-08. The [address-by-address receipt](data/drafts/67/closure/official-deployment-coverage.json) also covers the official [v2-contracts artifacts](https://github.com/alchemix-finance/v2-contracts/tree/2b4ebfa619c4f3dd6ee48098a81e70ddb3369e53/deployments/mainnet) and [deployments artifacts](https://github.com/alchemix-finance/deployments/tree/cd0740cf897deda5e4afc63a835f660271a3d91b/mainnet), plus discovered routes and strategy addresses. All callable scope counts describe classified draft rows. The production catalog and four exported status gates still require a complete deployment set.

| Official docs address | Deployment | Disposition at block 26,392,435 |
| --- | --- | --- |
| `0x5c6374a2ac4ebc38dea0fc1f8716e5ea1add94dd` | alUSD Alchemist Contract | Included (79 rows), pinned implementation `0x0f17d856ecc7c8ce9bd7d5b3e52a47eca5e8955a` |
| `0xf547b87cd37607bddabafd9bf1ea4587a0f4acfb` | alUSD Alchemist Implementation / alETH Alchemist Implementation | Excluded historical implementation, pinned replacement `0x0f17d856ecc7c8ce9bd7d5b3e52a47eca5e8955a` |
| `0xa840c73a004026710471f727252a9a2800a5197f` | alUSD Transmuter (DAI) Contract | Included (29 rows), pinned implementation `0xfd092e88600852ff6be6c1b8e16c95ed466af5c6` |
| `0xad2a6c1c6025be8c703930dcd921a2fa25220298` | alUSD Transmuter (DAI) Implementation / alUSD Transmuter (USDC) Implementation / alUSD Transmuter (USDT) Implementation / alETH Transmuter (WETH) Implementation | Excluded historical implementation, pinned replacement `0xfd092e88600852ff6be6c1b8e16c95ed466af5c6` |
| `0x49930ad9ebbbc0eb120ccf1a318c3ae5bb24df55` | alUSD Transmuter (USDC) Contract | Included (29 rows), pinned implementation `0xfd092e88600852ff6be6c1b8e16c95ed466af5c6` |
| `0xfc30820ba6d045b95d13a5b8df4fb0e6b5bdf5b9` | alUSD Transmuter (USDT) Contract | Included (29 rows), pinned implementation `0xfd092e88600852ff6be6c1b8e16c95ed466af5c6` |
| `0x1eed2dbeb9fc23ab483f447f38f289ca15f79bac` | alUSD TransmuterBuffer Contract | Included (44 rows), pinned implementation `0x0fba3630ddf56457d3ffc2864f260fbe73167f42` |
| `0x4370675ab54fc710a27e29ea2bb5563468b5948f` | alUSD TransmuterBuffer Implementation / alETH TransmuterBuffer Implementation | Excluded historical implementation, pinned replacement `0x0fba3630ddf56457d3ffc2864f260fbe73167f42` |
| `0xa7aa5be408b817a516b40daea7a919664f13f193` | alUSD YearnTokenAdapter yDAI | Included (6 rows) |
| `0x1d28d426e4e20b9d43130c23252b8ed6f9cb388e` | alUSD YearnTokenAdapter yUSDC | Included (6 rows) |
| `0x5951f159ef502f0571a5d7e136a580dcadea42eb` | alUSD YearnTokenAdapter yUSDT (docs label yDAI) | Included (6 rows) |
| `0x78537a6ceba16f412e123a90472c6e0e9a8f1132` | alUSD Whitelist Alchemist | Included (9 rows) |
| `0xdd8ac2d5a739bb4a591c5b0c7e613b810fe83ff1` | alUSD Whitelist Transmuter (DAI) | Included (9 rows) |
| `0x35b2c16de6f283ab0949964d90ccf930f378ade6` | alUSD Whitelist Transmuter (USDC) | Included (9 rows) |
| `0x46f992d00c2dfb6fbbbb64d69ab353c2fc435ace` | alUSD Whitelist Transmuter (USDT) | Included (9 rows) |
| `0x062bf725dc4cdf947aa79ca2aaccd4f385b13b5c` | alETH Alchemist Contract | Included (79 rows), pinned implementation `0x0f17d856ecc7c8ce9bd7d5b3e52a47eca5e8955a` |
| `0x03323143a5f0d0679026c2a9fb6b0391e4d64811` | alETH Transmuter (WETH) Contract | Included (29 rows), pinned implementation `0xfd092e88600852ff6be6c1b8e16c95ed466af5c6` |
| `0xbc2fb245594a68c927c930fbe2d00680a8c90b9e` | alETH TransmuterBuffer Contract | Included (44 rows), pinned implementation `0x0fba3630ddf56457d3ffc2864f260fbe73167f42` |
| `0x7e30fc3411afd4c0381a4ec6e6ba09e19b9edb5b` | alETH YearnTokenAdapter yWETH | Included (6 rows) |
| `0x3c2c6fa5398cdd933465f6fd04f3575f7201bcf8` | alETH wstETHTokenAdapter wstETH | Included (13 rows) |
| `0x7a172816c0560964e6ad54ef54afabb035614047` | alETH rETHTokenAdapter rETH | Included (8 rows) |
| `0xa3dfccbad1333dc69997da28c961ff8b2879e653` | alETH Whitelist Alchemist | Included (9 rows) |
| `0x211c74db951c161c5a379363716ebdca5125ef59` | alETH Whitelist Transmuter (WETH) | Included (9 rows) |
| `0x3f950f06064a43d42a8e7c199bb77b8e3a4b2096` | alETH Whitelist WETHGateway | Included (9 rows) |
| `0xa22a7ec2d82a471b1dacc4b37345cf428e76d67a` | alETH WETHGateway Contract | Included (10 rows) |

All 25 documentation addresses are accounted for. The three official lists contain 106 distinct addresses. Including discovered routes and strategies, 60 addresses remain open in the reconciliation. These include additional FRAX/FRAXETH Transmuter routes, keepers, token contracts, wrappers and other contracts in the official artifacts. The receipt records each address's disposition, pinned observations, and available source leads.
