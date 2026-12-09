# 72 USDT0

Snapshot at Ethereum mainnet block 26,392,435. Status on 2026-12-09: catalog built, every callable has one of the
four statuses, 0 unchecked, repository checks pass. Ready for Kiro.

## Official deployment list and completeness

Official list: [USDT0 contract deployments](https://docs.usdt0.to/technical-documentation/deployments), read
2026-12-09. Its Ethereum section (chain ID 1, LZ EID 30101) lists three entries: OFT Adapter, OFT Adapter (IOTA
Lockbox) and Safe.

| Address | Role | In the build |
|---|---|---|
| `0x6c96de32cea08842dcc4058c14d3aaad7fa41dee` | OFT Adapter (TransparentUpgradeableProxy) | yes, `usdt0-oft-adapter` |
| `0xcd979b10a55fcdac23ec785ce3066c6ef8a479a4` | its implementation, OAdapterUpgradeable (EIP-1967 slot) | yes, `usdt0-oft-adapter-implementation` |
| `0x4de7096b2131e84fd6b2042ad8cd9b4e43f728fc` | its ProxyAdmin (EIP-1967 admin slot) | yes, `usdt0-oft-adapter-proxy-admin` |
| `0xaef027f94008430bf4fc27ffabb49ea6f1dd3414` | OFT Adapter (IOTA Lockbox) (TransparentUpgradeableProxy) | yes, `usdt0-oft-adapter-iota-lockbox` |
| `0x1ab288f49e18884b3a5358f4079ca0f40b891d99` | its implementation, OAdapterUpgradeable | yes, `usdt0-oft-adapter-iota-lockbox-implementation` |
| `0xa7d54c767364fff0e31199dd65f0a4243054ae52` | its ProxyAdmin | yes, `usdt0-oft-adapter-iota-lockbox-proxy-admin` |
| `0x4dff9b5b0143e642a3f63a5bcf2d1c328e600bf8` | Safe (owner of both adapters and ProxyAdmins) | yes, `usdt0-owner-safe` |
| `0x41675c099f32341bf84bfc5382af534df5c7461a` | Safe 1.4.1 singleton (slot 0 of the Safe) | yes, `usdt0-owner-safe-singleton` |

Left out (`notIncluded` in `scripts/catalog-sources/usdt0.json`):
- Tether USD token and the LayerZero V2 endpoint: public external contracts the adapters call.
- USDT0 deployments on the other networks of the page: not on Ethereum mainnet.
- XAUT0 and USAT deployments on the same page: separate tokens; this catalog covers USDT0 only.

The pre-crime and message-inspector routes are unset on both adapters ([live-contract-coverage.json](live-contract-coverage.json)).

## Catalog build

- Config: `scripts/catalog-sources/usdt0.json`, added to `scripts/catalog-sources/index.json` and to the verifier id list.
- Build: `data/catalog/usdt0-305158c9ea60a83c.json`, 8 contracts, 131 callables, 328 source nodes.
- Sourcify exact_match for all 8 contracts. Pinned state: `data/catalog/pinned-state-usdt0-2026-12-08.json`,
  29 reads agreeing between ethereum.drpc.org and rpc.mevblocker.io.
- Catalog report: Hexens, `data/catalog/reports/usdt0-hexens-2024-11.summary.json` and its candidate.

## Audit status per callable (website code, `explorerSummaries()`)

| Status | Callables | Defining files |
|---|---:|---|
| Audited, same code | 74 | 7 LayerZero upgradeable OApp/OFT files (Hexens at b509b39, 60), 6 Safe files (Ackee at cb4b2b1 / eb93dbb, 14) |
| Audited earlier version, code changed | 19 | Safe.sol (13) and ModuleManager.sol (6), Safe 1.4.1 vs Ackee 1.4.0 |
| Audit found, code not confirmed | 8 | OAdapterUpgradeable.sol (ChainSecurity, commit a53ae58 not public, 2); OwnableUpgradeable.sol 5.0.0 (OpenZeppelin 5.0 release audit, inferred, 6) |
| No report found yet | 30 | hardhat-deploy vendored OpenZeppelin 4.4 files: TransparentUpgradeableProxy (10), ProxyAdmin (10), Ownable (6), Proxy (4) |
| Not checked | 0 | |

Evidence: `data/supplements/full-version-usdt0.v1.json` (reports, bindings, creditRulings) and
`data/supplements/full-version-usdt0-audit-search.v1.json`. New candidate: `data/supplements/candidates/usdt0-chainsecurity.json`.
Every quote was checked against the cited PDF page text.

Reports (sha256 recomputed on 2026-12-09):
- Hexens, Upgradeable OApp & OFT, 1 Nov 2024: `dc8a95ec9ed1ff349147c513ffff40684020d162689dc1176e256c03b529000a`.
  Scope is LayerZero-Labs/devtools PR #934 (page 5); fixes validated (page 4) at `b509b39f72e1c841a3217096278952e4bb4f19ab` (page 5).
  All 7 deployed LayerZero defining files are byte-identical to the file at b509b39, including OAppReceiverUpgradeable.sol
  (`297331fa…`, which PR #934 changes; it differs from 91f18a7).
- Ackee Blockchain, Safe 1.4.0: `bd64303f4ae90130b6b6d855078413d7c55ab371bacf322d6828f5749668072a`. Scope SafeL2.sol etc. with all
  imports (page 9), initial eb93dbb, fix review cb4b2b1 (page 10). Safe.sol differs from cb4b2b1 only in `VERSION` "1.4.1";
  ModuleManager.sol differs in the setupModules gas argument (`type(uint256).max`).
- ChainSecurity, USDT0: `08b2d93fd18fedff9de46aff028535fb8cf256f34de03484e9109bc0d1117586`. Lists
  contracts/OAdapterUpgradeable.sol (page 5) at a53ae58, which is not in any public repository checked.
  Guardian (2025-01-14) and Paladin (2025-01-10) name the same private commit.
- OpenZeppelin Contracts 5.0 release audit: `681c82a5…`, names Ownable.sol (page 7); deployed OwnableUpgradeable.sol equals the
  v5.0.0–v5.1.0 release file. Credit is inferred, as for pendle and euler.
- OtterSec Upgradeable OFT: `b0f99a68cd2585ee8b34782da3275828eeafbc12be63fe56becabe4b5c92f8ba`, searched; not used for a binding.

## Checks

- `npm run manifest`, `npm run check`, `npm run verify`: pass (67 builds, 66,788 callables).
- Site check (`explorerSummaries()`, vitest, `--maxWorkers=1`): usdt0 131 functions, not-checked 0; all protocols not-checked 0.
  Run on build 6a88722a; the final rebuild 305158c9 changed only the `limitations` and `notIncluded` text and the buildId
  (functions, nodes and contracts are identical), so the site check was not repeated.
- Every earlier catalog file is unchanged against `origin/main`; `index.json` only gains the usdt0 entry.

## Open items

- Second reviewer approval (CONTRIBUTING section 3).
- The 30 no-report rows stay open until a report covers the hardhat-deploy OpenZeppelin 4.4 proxy files.
- The two ChainSecurity rows become comparable only if commit a53ae58 is published.
- Older draft files in this folder (status-candidates.csv and others) are the earlier working notes; the supplements above are authoritative.
