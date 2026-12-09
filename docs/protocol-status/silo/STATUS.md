# #60 Silo V3 (id `silo`): status

Ethereum mainnet block 26,392,435 (hash `0xb91f33be…2a54`). The root `STATUS.md` on `main` has unresolved merge markers from other protocols and is left untouched; this file is the Silo status.

**State: not ready for merge.** Three deployed contracts have no registry-verified source and are not in the build (see "Open"). Everything else is done: 0 callables are unchecked by the website's status code, and `npm run manifest`, `npm run check` and `npm run verify` pass.

## Official list used

`silo-finance/silo-contracts-v2` (the repository is also published as `silo-contracts-v3`; both names resolve to the same repository) at commit `ed18f3a33be1a08e786279c50b914b1d6eaf04c7`:

- `silo-core/deployments/mainnet/*.json`: 24 files (SiloFactory, SiloDeployer, Silo, ShareProtectedCollateralToken, ShareDebtToken, SiloHookV1/V2/V3, InterestRateModelV2 and its factory, DynamicKinkModelFactory, SiloLens, SiloRouterV2, LeverageRouter, Tower, GlobalPause, liquidation helpers, flashloan, incentives factories).
- `silo-oracles/deployments/mainnet/*.json`: 19 files (oracle factories, RevertingOracle, virtual assets, VirtualTokenPrice, WstEthToStEthAdapterMainnet).

Every address is checked by JSON pointer `/address` (`deploymentRegistry` in `scripts/catalog-sources/silo.json`).

The markets come from SiloFactory `0x1dab4a31…b48f` at the pinned block: `getNextSiloId()` = 3054 and `idToSiloConfig(3001..3053)` = 53 SiloConfig contracts. Each config is read with `getSilos()` and `getConfig(silo)` for both silos (106 silos). These reads are two-provider extraReads and `pinned-state-silo-2026-12-09-markets.json`.

## Every address accounted for

| Group | Count | How it is in the build |
| --- | ---: | --- |
| Official deployments | 42 of 43 | direct contracts (`deployments` pointer). SiloHookV1 is open (below). |
| SiloConfig | 53 | one instance class (sample `0x03c34bda…f147`, Sourcify exact_match); every member's runtime equals the sample outside the immutable ranges (enumeration `silo-configs`, two providers). |
| Silo clones | 106 | EIP-1167 proxies of Silo `0x1f39ed01…`. |
| ShareProtectedCollateralToken clones | 106 | EIP-1167 proxies of `0x81f55f37…`. |
| ShareDebtToken clones | 106 | EIP-1167 proxies of `0xd9070b73…`. Each silo is its own collateral share token. |
| Interest rate models | 44 | 42 EIP-1167 clones of DynamicKinkModel `0x09402f0f…`, 1 clone of InterestRateModelV2 `0xc77d7de0…`, and 1 direct (the official InterestRateModelV2 `0xa418681a…`). |
| Hook receivers | 53 | 49 EIP-1167 clones of 8 implementations (SiloHookV2 `0xda39759b…` ×21, PausableHookReceiver `0x55cfd65b…` ×16, six others ×2 each), and 4 direct PausableHookReceiver deployments. |
| Oracles | 62 | 38 EIP-1167 clones of ManageableOracle `0x577bfb0c…`, 22 direct verified oracles, and 2 open (below). |
| Clone implementations not on the official list | 11 | direct contracts (8 hook implementations, ManageableOracle, DynamicKinkModel, InterestRateModelV2 `0xc77d…`). |
| Linked libraries | 12 | from the verified compiler settings (Actions, Views, SiloLendingLib, ShareTokenLib ×2, ShareCollateralTokenLib ×2, DefaultingRepayLib ×2, PartialLiquidationExecLib ×2, SiloLensLib). |

Totals: 92 sourced catalog contracts (36 Sourcify, 39 Blockscout full verification recompiled byte for byte, 17 Blockscout partial verification recompiled apart from metadata and immutables), plus 448 EIP-1167 clones. The catalog has 540 contracts and **20,994 callables**. Build `silo-fb1763c8d096c807.json`.

## Audit statuses (website `explorerSummaries()`, one run, `--maxWorkers=1`)

| Status | Callables |
| --- | ---: |
| Audited, same code | 17,085 |
| Audit found, code not confirmed | 1,926 |
| Audited earlier version, code changed | 991 |
| No report found yet | 992 |
| Not checked | **0** |

The evidence is in `data/supplements/full-version-silo.v1.json` (14 reports, 207 bindings, 120 credit rulings) and `full-version-silo-audit-search.v1.json` (25 searches). The work is done per defining file: 100 (path, deployed sha256) groups.

- Reports: Certora (Continuous Audit Mar 2026, Liquidations by Defaulting ×2 Feb 2026, Aggregator and Manageable Oracle Feb 2026, Kink Model Oct 2025, Leverage Jul 2025, SiloCore v2 May 2025, Nov 2024), Enigma Dark (Silo V3 Feb 2026, Silo v2 Core Apr 2025), Sigma Prime (Silo Core Apr 2025), Cantina (Dynamic Kink Model Oct 2025), OpenZeppelin (Contracts 5.0 and 5.1 release audits). Sources: the repository `audits/` folder at `ed18f3a`, https://docs.silo.finance/docs/audits/ and its report links, and the OpenZeppelin repository.
- Each binding records the document sha256, the page and quote that put the file or its folder in scope, the reviewed commit, and the comparison with the file at that commit: same sha256, or a statement-level comparison where only comments, whitespace, pragma or imports differ. A differing file gets a `weak` / `earlier-version` ruling.
- No report found: the Yield Basis integration contracts (`contracts/*.sol`, UNLICENSED, outside the Silo repository; the Yield Basis audits page was also searched), `common/access/Ownable1and2Steps.sol` and `common/utils/PausableWithAccessControl.sol`, and Silo files added after the last folder-scoped review (`9ff762f`): AaveFlashloan, RescueTokens, PermissionedLiquidationControllerFactory, FlatPriceOracleFactory, RevertingOracle, SiloVirtualAssetBTC/EUR/USD, VirtualTokenPrice.
- Audit found, code not confirmed: the OpenZeppelin upgradeable files (ERC20Upgradeable, ERC20PermitUpgradeable, EIP712Upgradeable). The 5.0 release audit names the non-upgradeable sources these files are generated from.

## Open

1. **SiloHookV1 `0x4bdde891aa6bb8f94d014bbd7bd5eca3fd54e9bb`** (official list) is not in the build. Sourcify answers 404 and Blockscout has no verification (rechecked 2026-12-09). No market uses it as a hook receiver. The draft's rebuild from the official artifact (28 callables) is not a registry source. A Sourcify submission would close the gap; it was not made (read-only rule).
2. **Oracles `0x9a57747671578829edb659c76312c34c90c7d1e5`** (market 3015, yb-cbBTC) **and `0x506f1154e22ff3ba8276e3e5460095562ca12bcc`** (market 3016, wsyb-cbBTC) are not in the build. Neither Sourcify nor Blockscout holds a source or ABI, and they are not on the official list. Both are in `notIncluded`.
3. **Draft report.** 7,806 of the same-code callables rest only on Certora's "Silo Enterprise Continuous Audit", whose cover reads "Draft Report". Its scope is `silo-core/contracts/**` and `silo-oracles/contracts/**` at `9ff762f`. The report is recorded with `draft: true`, so the site shows the draft qualifier. ShareToken, ShareDebtToken, ShareProtectedCollateralToken, DynamicKinkModel and SiloHookV2 `0xda39…` are among these files.
4. **Local pipeline changes.** The website pipeline (`ProofOfAudits/veersec` `main`) was run with three small local changes, recorded in `tools/pipeline-local-changes.diff`:
   - a per-entry `blockscoutShape` override, so partially verified Blockscout entries use the existing `bytecode-db` shape;
   - the Blockscout runtime check accepts a library's PUSH20 address guard;
   - the check zeroes the IPFS hash of every trailing CBOR metadata section; InterestRateModelV2Factory has two.

   The clones were added after the build with `tools/add-eip1167-clones.mjs`, because the builder has no EIP-1167 role; `verify-function-catalog.mjs` checks them. The changes are not in the website repository.

## Reproduce

`tools/inventory.mjs` and `tools/registry-status.mjs` (read-only inventory; outputs `inventory.json`, `registry-status.json`), `tools/gen-config.py`, the pipeline steps of the brief, `tools/capture-markets.mjs`, `tools/add-eip1167-clones.mjs`. The audit comparison generator is `tools/gen-supplements.py` with `tools/stmts.py`.
