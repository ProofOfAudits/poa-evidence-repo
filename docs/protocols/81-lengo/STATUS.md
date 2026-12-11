# #81 Lengo (Robinhood Chain 4663): status

Lengo v1 is the first catalog protocol outside Ethereum mainnet. It runs isolated lending markets on Robinhood Chain (chain id
4663) that lend USDG against WETH, cbBTC, WBTC, USDe and tokenized stocks (NVDA, TSLA, AAPL).

## Official deployment list

Source: wealthy-org/Lengo at `951669d7fb7fa2218a8bcb5773e9924e4f9957aa`, `contracts/AUDIT_SCOPE.md` section 3 (sha256
`0e602c74…7734`), `contracts/deployments/4663.json` (sha256 `5d892115…f419`) and `contracts/deployments/4663-markets.json`
(sha256 `1b05e5df…5c95`). prepare checked 10 address pointers in the two registry files and the AUDIT_SCOPE.md line of the
timelock (line 40).

| # | Name on the list | Address | In the catalog |
|---|---|---|---|
| 1 | ChainlinkOracle (`oracle`) | `0xAc892397986B84ff42894739F05fE884D1D4c6da` | `lengo-oracle` |
| 2 | TimelockController (48h) | `0x5C0B61b5419edF0b79E35B4A6D8ADbBfab20493A` | `lengo-timelock` |
| 3 | LengoMarket WETH/USDG (`market`, `markets.WETH`) | `0x8f1CDFEa078D84d0a2f974c658f71CF4B54c5900` | `lengo-market` (deployment class sample) |
| 4 | LengoMarket cbBTC/USDG | `0x75ae697448233142Ca295262b25B55e65856352E` | `lengo-market` (same source) |
| 5 | LengoMarket WBTC/USDG | `0xC11B5cEd0A906aF856937ea64aBEeEfF04ACfAd3` | `lengo-market` (same source) |
| 6 | LengoMarket USDe/USDG | `0x781435104117c5583c6D175784007Ca171d47f30` | `lengo-market` (same source) |
| 7 | LengoMarket NVDA/USDG | `0x7D81A78F6a52264E0064764b2b1250385E5e193A` | `lengo-market` (same source) |
| 8 | LengoMarket TSLA/USDG | `0xa4CaCae0e5221d6B5a2B1630f7F6f36e6b9eF99a` | `lengo-market` (same source) |
| 9 | LengoMarket AAPL/USDG | `0xDF97819e82A634ff82689c282067b74D574467A3` | `lengo-market` (same source) |
| 10 | `chainlinkEthUsd` | `0x78F3556b67E17Df817D51Ef5a990cDaF09E8d3A9` | Not included: Chainlink EACAggregatorProxy, an external price feed the oracle reads |
| 11 | `collateral` | `0x0Bd7D308f8E1639FAb988df18A8011f41EAcAD73` | Not included: the WETH token, an external asset |
| 12 | `debtAsset` | `0x5fc5360D0400a0Fd4f2af552ADD042D716F1d168` | Not included: the USDG token, an external asset |
| 13 | `guardian` | `0x9178B573219C55586BbAf51Ecb24ACfb27BB7681` | Not included: the markets' guardian role account, not Lengo code |

All 9 included addresses are Sourcify `exact_match` on chain 4663 (solc 0.8.24+commit.e11b9ed9). The seven markets share
one verified source, compiler and settings and differ only in constructor arguments, so they form one deployment class
whose sample is the WETH market. Sourcify holds no match for the guardian. At the pinned block both providers return
`0xef010069007702764179f14f51cdce752f4f775d74e139` for `eth_getCode` of the guardian: an EIP-7702 delegation designator, so
the guardian is an externally owned account that delegates to `0x69007702764179f14F51cdce752f4f775d74E139`.

## Pinned Robinhood Chain block

- Block 135,424,417 (`0x81269a1`), hash `0x7a8f37280c700a68489e6272ac06ee8190af6899f06731c06f8c82dba5dec658`, recorded in
  `scripts/catalog-chains.mjs` (byte-identical to veersec `frontend/scripts/catalog-chains.mjs`).
- Providers: `https://rpc.mainnet.chain.robinhood.com` (Robinhood) and `https://robinhood-rpc.publicnode.com` (Allnodes
  PublicNode).
- Capture: `data/catalog/pinned-state-lengo-2026-12-11.json`, captured 2026-12-11T09:45:01Z with
  `capture-catalog-state.mjs --only lengo --pin-latest --batch 3 --concurrency 8` on the first attempt (head − 4). All 25
  reads agree between the two providers: chain id, the block header, the runtime of the oracle, the timelock and all seven
  markets, the EIP-1967 implementation and beacon slots of the three catalog entries (zero), `ChainlinkOracle.owner()` (the
  timelock) and `oracle()` of each of the seven markets (the ChainlinkOracle).
- Neither provider is an archive node (about 2,000 and about 100 blocks of state). The pinned reads cannot be repeated
  later without an archive provider. All nine contracts are immutable, so their runtime can be re-checked at a later block.

## Catalog build

`data/catalog/lengo-618f8a7830ae94d3.json` (buildId `618f8a7830ae94d34d6872b9331bf3f1685de9a76c39a53cff7123edd5fc4ee1`,
`chainId` 4663): 3 catalog contracts (oracle, timelock, the market class), 79 callable entries, 125 source nodes. Report
summary `data/catalog/reports/lengo-kann-2026-12-09.summary.json`.

## Report

Kann Audits, "Security Review for Lengo", dated 9 December 2026,
https://kannaudits.com/reports/Lengo-security-review-2026-12-09.pdf, sha256
`a1a229a83751fcb63a687ccbb37299443b1eef02e1c72d139a110fe000ddf424` (30 pages, not committed). Scope (page 5): repository
Kann-Audits/Lengo-Audit (private), audited commit `b41ee4ce0773c836acd70fc3899e1297aa174628`, files LengoMarket.sol,
ChainlinkOracle.sol and IPriceOracle.sol. The same commit is public in wealthy-org/Lengo (`contracts/src/`).

Kann Audits' report states the deployed contracts are immutable and its fixes apply only to a future v2 deployment, so the
9 reported findings (2 medium, 5 low, 2 informational) are present in these live contracts. The final commit `35b1b354`
is where the fixes were merged. It is never credited (commit-roles override in veersec
`docs/evidence/commit-roles-2026-11-30/build_commit_roles.py`: role fix).

## Statuses

Generated by `tools/gen-supplements.py` into `data/supplements/full-version-lengo.v1.json` (3 reports, 19 bindings, 11
weak earlier-version rulings) and the candidate `data/supplements/candidates/fv-lengo-kann-2026-12.json`. No file needs an
audit search, so there is no `full-version-lengo-audit-search.v1.json`.

| Defining file | Callables | Status | Evidence |
|---|---:|---|---|
| `src/LengoMarket.sol` | 41 | Audited, same code | Kann Audits p. 5 "01 LengoMarket.sol 225"; equal sha256 to wealthy-org/Lengo@b41ee4c |
| `src/ChainlinkOracle.sol` | 4 | Audited, same code | Kann Audits p. 5 "02 ChainlinkOracle.sol 65"; equal sha256 to b41ee4c |
| `lib/openzeppelin-contracts/contracts/governance/TimelockController.sol` | 20 | Audited, same code | OpenZeppelin Contracts 5.0 Release Audit, Scope Phase 5 (p. 9) at adbb8c9; same code |
| `lib/openzeppelin-contracts/contracts/access/Ownable2Step.sol` | 3 | Audited, same code | OpenZeppelin 5.0 audit, Scope Phase 3 (p. 7) at b027c35; same code |
| `lib/openzeppelin-contracts/contracts/token/ERC721/utils/ERC721Holder.sol` | 1 | Audited, same code | OpenZeppelin 5.0 audit, Scope Phase 3 (p. 8) at b027c35; same code |
| `lib/openzeppelin-contracts/contracts/access/AccessControl.sol` | 6 | Audited earlier version, code changed | OpenZeppelin 5.0 audit, Scope Phase 3 (p. 7) at b027c35; 22 normalized statements differ |
| `lib/openzeppelin-contracts/contracts/access/Ownable.sol` | 2 | Audited earlier version, code changed | OpenZeppelin 5.0 audit, Scope Phase 3 (p. 7) at b027c35; 3 normalized statements differ |
| `lib/openzeppelin-contracts/contracts/token/ERC1155/utils/ERC1155Holder.sol` | 2 | Audited earlier version, code changed | OpenZeppelin 5.0 audit, Scope Phase 1 (p. 6) at 99a4cfc; 12 normalized statements differ |

The four shown status counts: Audited, same code 69; Audited earlier version, code changed 10; Audit found, code not
confirmed 0; No report found yet 0. Not checked 0. The same deployed OpenZeppelin files (equal sha256) have the same
statuses in earlier protocols (veda, infinifi, frankencoin, balancerv3).

Files that no callable is defined in, but that a callable reaches, also carry a binding: `src/IPriceOracle.sol` (Kann
Audits p. 5, same code), SafeERC20.sol (OpenZeppelin 5.1 audit at aba9ff6, same code) and ERC165.sol (5.0 audit at b027c35,
same code), and with an earlier reviewed version Address.sol, Context.sol, Panic.sol, ReentrancyGuard.sol, Math.sol and
SafeCast.sol. The OpenZeppelin files go through the library credit path of veersec
`docs/evidence/part2-2026-11-28/build_library_audits.py` (read_scopes, judge, release_match), 5.x audits only.

## Checks

Export: `PART2_OUT=<scratch>/out/export-lengo.json npx vitest run --config scripts/part2/vitest.part2.config.ts` in veersec
`products/proofofaudits/frontend` with this branch's evidence (99,047 rows; 79 Lengo rows).

| Checker | Lengo rows | PASS | FAIL | UNAVAILABLE |
|---|---:|---:|---:|---:|
| `check_same_code.py` (export filtered to Lengo rows; expected roles 34 pairs, 0 problems) | 69 | 69 | 0 | 0 |
| `check_code_changed.py --only lengo` | 10 | 10 | 0 | 0 |
| `check_not_confirmed.py --only lengo` | 0 | 0 | 0 | 0 |
| `check_no_report.py --only lengo` | 0 | 0 | 0 | 0 |

The checkers need two veersec changes on `feat/multichain-chain-support`: the Kann document's entry in
`commit-roles-2026-11-30/commit-roles.v1.json` (b41ee4c reviewed, 35b1b35 fix) and `lengo` in
`tnlib.LATER_VERSION_PROTOCOLS`, so `check_code_changed.py` compares an OpenZeppelin file only at the scope phases that
name it.

`npm run manifest && npm run check && npm run verify` pass with 81 protocols.

## Open items

1. Both Robinhood Chain providers are non-archive: the pinned state can be re-read only with an archive provider. A later
   Robinhood Chain protocol (Covenza) cannot be captured at this block without one, or without re-pinning the chain and
   re-capturing Lengo.
2. Kann Audits needs a firm-data entry (`public/evidence/auditors/firms.v1.json`); until then the site lists it in
   `KNOWN_UNRESOLVED`.
3. After this PR merges, veersec's release-pinned test totals, `status-maps.pin.json` and `call-evidence-data.v1.pin.json`
   need the usual post-release update.

## Regenerate

```
PYTHONPATH=<pypdf 7.1.1> FV_CLONE_DIR=<clones> PART2_SCRATCH=<scratch> \
  python3 docs/protocols/81-lengo/tools/gen-supplements.py <pdf dir> --veersec <veersec clone>
```

The PDFs are read from `<pdf dir>/<sha256>.pdf` (the Kann report and the OpenZeppelin 5.x release audits).

## Guardian read (backs the guardian notIncluded reason)

```
eth_getCode(0x9178B573219C55586BbAf51Ecb24ACfb27BB7681, 0x81269a1) read on 2026-12-11 about 10:00 UTC, right after the Lengo capture
(head was 0x81269e7 on rpc.mainnet.chain.robinhood.com and 0x81269eb on robinhood-rpc.publicnode.com), same batch also read
eth_getBlockByNumber(0x81269a1) = 0x7a8f37280c700a68489e6272ac06ee8190af6899f06731c06f8c82dba5dec658 on both.
https://rpc.mainnet.chain.robinhood.com  -> 0xef010069007702764179f14f51cdce752f4f775d74e139
https://robinhood-rpc.publicnode.com     -> 0xef010069007702764179f14f51cdce752f4f775d74e139
(latest on both: the same value)
EIP-7702 delegation designator (0xef0100 || address): an EOA delegating to 0x69007702764179f14F51cdce752f4f775d74E139
(Sourcify chain 4663: match, verifiedAt 2026-08-11T21:12:38Z). Sourcify holds no match for the guardian address itself.
A repeat of the pinned read on publicnode a minute later answered "Archive requests require a personal token" (state pruned).
```

## Partial parameter mitigation

Lengo's AUDIT_SCOPE.md (section 4, wealthy-org/Lengo@951669d) records that USDe `maxStaleness` was set to 7,200 s through the 48-hour timelock at block 134,711,702 (before the pin), per Kann Audits M-01. The M-01 code in the immutable v1 market is unchanged, so the finding is still present in the code; this parameter change only narrows its effect.
