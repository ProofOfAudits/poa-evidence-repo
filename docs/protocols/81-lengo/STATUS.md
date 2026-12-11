# #81 Lengo (Robinhood Chain 4663): status

First protocol outside Ethereum mainnet. Draft: the catalog pipeline, the verifier and the site still assume chain 1, so
no catalog build is in this PR yet.

## Evidence collected (2026-12-11)

- Report: Kann Audits, "Security Review of Lengo", dated 9 December 2026,
  https://kannaudits.com/reports/Lengo-security-review-2026-12-09.pdf,
  sha256 a1a229a83751fcb63a687ccbb37299443b1eef02e1c72d139a110fe000ddf424 (30 pages).
- Scope (page 5): repository Kann-Audits/Lengo-Audit (private), audited commit b41ee4ce0773c836acd70fc3899e1297aa174628,
  final commit 35b1b354b1942b6f41d48ae7545bfd8c8a43378e; files LengoMarket.sol, ChainlinkOracle.sol, IPriceOracle.sol.
  The same commit b41ee4c is public in wealthy-org/Lengo (contracts/src/).
- The report states the deployed contracts are immutable and the fixes take effect only with a v2 deployment, so the
  live contracts are the audited, unfixed code (2 medium, 5 low, 2 informational findings open in them).
- Official deployment list: wealthy-org/Lengo@951669d contracts/AUDIT_SCOPE.md section 3 and
  contracts/deployments/4663.json, 4663-markets.json: ChainlinkOracle 0xAc89…c6da, TimelockController 0x5C0B…493A,
  seven LengoMarket instances (WETH, cbBTC, WBTC, USDe, NVDA, TSLA, AAPL).
- Sourcify (chain 4663): every Lengo contract is exact_match. LengoMarket.sol, ChainlinkOracle.sol and IPriceOracle.sol
  of the WETH and NVDA markets and the oracle are byte-identical to wealthy-org/Lengo@b41ee4c, so they would be
  "Audited, same code". TimelockController (OpenZeppelin 5.1.0) is outside the report's scope.

## Open

1. Multi-chain support: chain id and pinned block per catalog in prepare/capture/build scripts, RPC providers for chain
   4663, verifier chain checks, site chain labels and explorer links.
2. Pinned block for Robinhood Chain.
3. Catalog build, supplement, four statuses, checks, site check.
