# 75 Polygon PoS Bridge (`polygon-pos-bridge`)

Snapshot: Ethereum mainnet block 26,392,435. Status on 2026-12-09.

## Catalog build

- Config: `scripts/catalog-sources/polygon-pos-bridge.json`. Build: `data/catalog/polygon-pos-bridge-0bf8559ea568522b.json` with 31 contracts and 428 callables.
- Official list: [maticnetwork/static `network/mainnet/v1/index.json` at b0c46fbd](https://github.com/maticnetwork/static/blob/b0c46fbd1827a4ed6bfa04b77d085a5e4b2275bf/network/mainnet/v1/index.json) (sha256 `ceacafce…ac974b`). The prepare step matched 26 JSON pointers to their configured addresses.
- Five more contracts come from on-chain routes rather than the list. RootChainManager.typeToPredicate names the ChainExitERC1155Predicate proxy and three custom predicates (PolygonERC20MintBurnPredicate, ERC20EscrowPredicate, CustomPredicate). The ChainExitERC1155Predicate implementation comes from its proxy's implementation().
- Pinned reads: `data/catalog/pinned-state-polygon-pos-bridge-2026-12-09.json` holds 124 reads. drpc and mevblocker agree on all of them, and every slot and getter read names its expected contract. The reads cover:
  - every runtime;
  - the implementation() of all 12 proxies;
  - the RootChainManager reads typeToPredicate, stateSenderAddress and checkpointManagerAddress;
  - the Registry reads getDepositManagerAddress, getWithdrawManagerAddress, erc20Predicate and erc721Predicate.
- Contracts that are on the list but not in the build are recorded in the config's `notIncluded`, each with its reason:
  - staking, governance and Timelock;
  - the token, POL migration and emission contracts;
  - FxPortal;
  - Plasma ExitNFT, PriorityQueue and EventsHub;
  - the test tokens, DummyStateSender, GasSwapper, and the standalone SafeERC20/Address library, which no contract links;
  - the Aavegotchi diamond and its five facets (see Open items).

## Four statuses (website `explorerSummaries()`, one vitest run, `--maxWorkers=1`)

| Status | Callables |
|---|---:|
| Audited, same code | 95 |
| Audited earlier version, code changed | 122 |
| Audit found, code not confirmed | 0 |
| No report found yet | 211 |
| Not checked | **0** |

Evidence: `data/supplements/full-version-polygon-pos-bridge.v1.json` (5 reports, 69 bindings, 25 earlier-version rulings), `data/supplements/full-version-polygon-pos-bridge-audit-search.v1.json` (22 searches, 10 reports checked), report candidates in `data/supplements/candidates/polygon-pos-bridge-*.json` and `data/catalog/reports/polygon-pos-bridge-chainsecurity-2023-04-*.json`. Every comparison: [defining-file-comparisons-2026-12-09.json](defining-file-comparisons-2026-12-09.json).

- **Audited, same code (95).**
  - The 9 PoS proxies (Proxy and UpgradableProxy bodies in the flattened files) give 72 callables. They match ChainSecurity V1 41d45f7 and Halborn d062711 after comments and whitespace are removed.
  - RootChainManager EIP712Base, NativeMetaTransaction and RootChainManagerStorage give 11. EIP712Base and the storage file are byte-identical at ChainSecurity ece4e54.
  - The ChainExitERC1155Predicate contract body gives 8 (ChainSecurity 41d45f7).
  - The ERC20EscrowPredicate and ERC20BasePredicate bodies give 4 (Solidified for Animoca, ethereum-contracts-assets c999eba).
- **Audited earlier version, code changed (122).**
  - RootChainManager.sol and the seven PoS predicate files give 81. The 2025 migration functions (migrateBridgeFunds, migrateTokens) were added after every reviewed revision.
  - DepositManager.sol gives 12. ChainSecurity's Plasma Bridge Update review is at e6a5e74. The deployed migrateMatic() takes no argument.
  - OpenZeppelin 2.x Ownable and ERC721Holder in the Plasma contracts give 29. Level K reviewed OpenZeppelin v2.0 at dac5bcc.
- **No report found yet (211).** These rows have no binding. Each has a search entry:
  - OpenZeppelin 3.x AccessControl and ERC165 (no held 3.x audit);
  - RootChainManagerStorageExtension.sol (added after every review);
  - the Plasma contracts from maticnetwork/contracts: Registry, StateSender, RootChain, WithdrawManager, the Plasma proxies and storage, Governable/Lockable, ChainIdMixin and the BurnOnly predicates. ChainSecurity's PoS Portal report excludes StateSender and RootChain.sol, and the two pos-contracts reports cover only /staking and DepositManager.sol;
  - CustomPredicate and PolygonERC20MintBurnPredicate.

Reports used (downloaded and hashed; the PDF page, quote and reviewed commit are in each binding):

- ChainSecurity PoS Portal, 2023-04-18, `6d0d25d1…`.
- Halborn PoS Portal, 2021-07, `2370533d…`.
- ChainSecurity Plasma Bridge Update, 2023-12-11, `8f0fbdf6…`.
- Level K OpenZeppelin v2.0, 2018-10-21, `77fd9b78…`.
- Solidified Animoca, 2021-07-26, `a7f6ae84…`.

PeckShield, CertiK, Hexens, the ChainSecurity Staking review and the October 2021 Solidified report were checked and are listed in the search file.

## Checks

- `npm run manifest`, `npm run check` and `npm run verify` pass: 67 builds, 67,085 callables, 69 pinned extensions.
- Website `explorerSummaries()` reports `not-checked` 0 for `polygon-pos-bridge`.

## Open items

1. **Aavegotchi predicate (not in the build).** The diamond `0x1906fd9c…` is registered with RootChainManager as a predicate. Neither it nor its BridgeFacet `0xb81c3263…` has a registry source: Sourcify and Blockscout return no verified source. The exact rebuilds are recorded in [verified-aavegotchi-source-rebuilds.json](verified-aavegotchi-source-rebuilds.json). Adding them needs a Sourcify submission, which is a write outside GitHub. This build does not make it, so the owner must decide.
2. **Website firm list.** Level K is not in `auditors/firms.v1.json` and not in `KNOWN_UNRESOLVED` in the website's `src/lib/site/auditorMetrics/join.test.ts`. That test's firm-resolution check will flag the 29 Level K rows until the name is added there. Halborn and Solidified are already listed. The full website suite was not run, as the brief requires.
3. Second review of the PR.

Earlier files in this folder (`callable-audit-scope.csv`, `status-candidates.csv` and the other receipts) describe the earlier 21-address, 288-definition draft inventory. This build supersedes them.
