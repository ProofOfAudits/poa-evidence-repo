# #66 Superfluid V1 on Ethereum

Draft PR 7 covers Ethereum mainnet at block **26,392,435**, hash
`0xb91f33be3eab6abc885f2ef8adfb404f72a328fb053c4a68180b635415222a54`.
Release is blocked on source qualification, historical callable evidence, canonical catalog integration and independent review.

## Official Ethereum deployment lists

The Ethereum entry in the [protocol monorepo network directory](https://github.com/superfluid-org/protocol-monorepo/blob/efb215f3d2c1dc73bf77d181ff95def19fe9335f/packages/metadata/networks.json) was last changed before the pin at commit
`efb215f3d2c1dc73bf77d181ff95def19fe9335f` on 3 November 2026. Its Ethereum entry also matches the checked 19 November monorepo head.
All 20 addresses below have deployed bytecode on two providers at the pin and appear in the draft callable inventory.

| Directory entry | Ethereum address | Draft rows |
| --- | --- | ---: |
| `contractsV1.resolver` | `0xee4cd028f5fdaadea99f8fc38e8ba8a57c90be53` | 11 |
| `contractsV1.host` | `0x4e583d9390082b65bef884b629dfa426114ced6d` | 60 |
| `contractsV1.governance` | `0xe2e14e2c4518cb06c32cd0818b4c01f53e1ba653` | 41 |
| `contractsV1.cfaV1` | `0x2844c1bbda121e9e43105630b9c8310e5c72744b` | 38 |
| `contractsV1.cfaV1Forwarder` | `0xcfa132e353cb4e398080b9700609bb008eceb125` | 14 |
| `contractsV1.idaV1` | `0xbcf9cfa8da20b591790df27de65c1254bf91563d` | 25 |
| `contractsV1.gdaV1` | `0xaadbb3eee3bd080f5353d86ddf1916aca3fac842` | 39 |
| `contractsV1.gdaV1Forwarder` | `0x6da13bde224a05a288748d857b9e7ddeffd1de08` | 15 |
| `contractsV1.superTokenFactory` | `0x0422689cc4087b6b7280e0a7e7f655200ec86ae1` | 18 |
| `contractsV1.superfluidLoader` | `0xcb05535bd212ecfc4b7b9db81d6c2c768b726776` | 1 |
| `contractsV1.toga` | `0x8b5a2cf69a56d7f8fa027edca23594cddf544ddc` | 7 |
| `contractsV1.batchLiquidator` | `0x42b709822f18595443c308c1be5e63cbfef06481` | 5 |
| `contractsV1.flowScheduler` | `0xaa0cd305ed020137e302cecede7b18c0a05accda` | 13 |
| `contractsV1.vestingScheduler` | `0x39d5cbba9adebc25085a3918d36d5325546c001b` | 17 |
| `contractsV1.vestingSchedulerV3` | `0xbeedf563d41dcb3e1b7e0b0f7a86685fd73ce84c` | 27 |
| `contractsV1.autowrap.manager` | `0x30ae282cf477e2ef28b14d0125acead57fe1d7a1` | 20 |
| `contractsV1.autowrap.wrapStrategy` | `0x1d65c6d3ad39d454ea8f682c49ae7744706ea96d` | 8 |
| `contractsV1.macroForwarder` | `0xfd0268e33111565de546af2675351a4b1587f89f` | 2 |
| `contractsV1.clearMacroForwarderV1WithPermit2` | `0xc1eab73855155d4e021f7eb4f866996bac2fe25e` | 13 |
| `nativeTokenWrapper` | `0xc22bea0be9872d8b7b3933cec70ece4d53a900da` | 82 |

The [official token list](https://tokenlist.superfluid.org/superfluid.tokenlist.json) is version 5.48.0, dated 6 October 2026.
The Ethereum list identifies 12 SuperTokens and 11 external underlying ERC-20s.
ETHx also appears as the directory's native wrapper. Each listed address has paired pinned bytecode evidence.

| Token | Ethereum address | Disposition |
| --- | --- | --- |
| USDCx | `0x1ba8603da702602a8657980e825a6daa03dee93a` | Included in the draft (79 rows) |
| USDC | `0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48` | Excluded as an external underlying ERC-20 |
| ETHx | `0xc22bea0be9872d8b7b3933cec70ece4d53a900da` | Included in the draft (82 rows) |
| DAIx | `0x4f228bf911ed67730e4b51b1f82ac291b49053ee` | Included in the draft (79 rows) |
| DAI | `0x6b175474e89094c44da98b954eedeac495271d0f` | Excluded as an external underlying ERC-20 |
| FUNDx | `0x479347dfd0be56f2a5f7bb1506bfd7ab24d4ba26` | Included in the draft (79 rows) |
| FUND | `0xe9b076b476d8865cdf79d1cf7df420ee397a7f75` | Excluded as an external underlying ERC-20 |
| REVVx | `0x3fa59ea0eee311782c5a5062da1fabd1a70e1d6d` | Included in the draft (79 rows) |
| REVV | `0x557b933a7c2c45672b610f8954a3deb39a51a8ca` | Excluded as an external underlying ERC-20 |
| SWIVx | `0x8f6f22a962899ade3c46627df45d4a05622cebf2` | Included in the draft (79 rows) |
| SWIV | `0xbf30461210b37012783957d90dc26b95ce3b6f2d` | Excluded as an external underlying ERC-20 |
| PSPx | `0x3d352a3db6b0509d3aa8a1f97e8731a36798309a` | Included in the draft (79 rows) |
| PSP | `0xcafe001067cdef266afb7eb5a286dcfd277f3de5` | Excluded as an external underlying ERC-20 |
| ANTx | `0xd70408b34ed121722631d647d37c4e6641ec363d` | Included in the draft (79 rows) |
| ANT | `0xa117000000f279d81a1d3cc75430faa017fa5a2e` | Excluded as an external underlying ERC-20 |
| BITCOINx | `0x2db017cb7cbfc0846b8bec8a863e28a9913a0a1f` | Included in the draft (79 rows) |
| BITCOIN | `0x72e4f9f808c49a2a61de9c5896298920dc4eeea9` | Excluded as an external underlying ERC-20 |
| USDSx | `0x7367ab6df2af082f04298196167f37f1e1629d1e` | Included in the draft (79 rows) |
| USDS | `0xdc035d45d973e3ec169d2276ddab16f1e407384f` | Excluded as an external underlying ERC-20 |
| WOETHx | `0x4400739e153af87fb50a9734300725651d96e076` | Included in the draft (79 rows) |
| WOETH | `0xdcee70654261af21c44c093c300ed3bb97b78192` | Excluded as an external underlying ERC-20 |
| WOUSDx | `0xccae82e3fef132ed091a4d5f48d3f3e1b31a8790` | Included in the draft (79 rows) |
| WOUSD | `0xd2af830e8cbdfed6cc11bab697bb25496ed6fa62` | Excluded as an external underlying ERC-20 |

The [deployment ledger](data/drafts/66/provenance/deployment-scope.json) records the source digests, pinned reads,
implementations, linked libraries and other dependencies in the draft. Two archive providers independently
reconciled 18 token and 128 pool creation events from genesis through the pin. Host history has one complete archive
log replay, with transaction receipt checks and two-provider historical getter checks in the underlying evidence.
The [second-provider log probes](data/drafts/66/provenance/host-log-registry-probes.json) returned HTTP 429
for all three Host event topics.

## Callable audit evidence

The [checkpoint](data/drafts/66/checkpoint.json) and [scope index](data/drafts/66/scope/README.md) contain 7,548 draft rows
across 184 entry addresses. Of these, 7,288 link to quoted report scope and 260 link to report-search evidence.
The standalone checks replayed 119 quote checks and 53 reviewed-source comparisons across the baseline and follow-up,
and verified all 7,469 baseline rows and the 79 added GLMx rows. These checks cover the draft inventory.

| Draft status | Rows |
| --- | ---: |
| Audited, same code | 636 |
| Audited earlier version, code changed | 6,634 |
| Audit found, code not confirmed | 18 |
| No report found yet | 260 |

## Source registry results

- Both pool proxy runtime classes have a fully verified Blockscout source witness. Checksum-pinned Solidity 0.8.30
  rebuilt both complete runtimes using the compiler-declared beacon immutable. The complete bytes match both pinned
  RPC reads for each of the 128 pools. The [source witness ledger](data/drafts/66/provenance/pool-source-witnesses.json)
  lists the witnesses, their source and compiler digests, and every covered instance.
- GLMx `0xcdcd482a4e3ac03d1e3927e291397b23f103f445` still returns Sourcify HTTP 404 and Blockscout partial
  verification, including a matching pinned runtime but no verified twin. The byte-exact child reconstruction from
  the [Sourcify-exact creation-time factory](data/drafts/66/followup/glmx-registry-rebuild-receipt.json) supports 79
  draft rows. Accepted registry evidence for the child runtime is still required.
- Three token proxy addresses share the full runtime of Sourcify-exact, Blockscout-fully-verified
  `0x0043d7c85c8b96a49a72a92c0b48cdc4720437d7`. The draft uses that source witness. Direct Sourcify lookups
  return 404 for all three. Blockscout reports partial verification for
  `0x2db017cb7cbfc0846b8bec8a863e28a9913a0a1f` and `0x5ca039dd9ff82c4550087674ee118d9fcb5f7c8a`,
  and an unverified address with a twin for `0x5000a4b01c0cfa41850a2f42819e570dec8cd121`.
  The [registry receipts](data/drafts/66/provenance/registry-probes.json) record direct lookups and runtime digests.
  The [scratch proxy-class build](data/drafts/66/provenance/same-runtime-token-proxy-class.json) passes the existing
  EIP-1967 class checks for all three addresses using the exact witness and separate two-provider implementation
  slot checks. Canonical catalog integration still needs to carry that class and its per-instance statuses.

## Historical deployments awaiting audit status

Eight historical implementations have live bytecode on two providers at the pin. Their Sourcify source and
checksum-pinned compiler output identify 257 direct callables outside the draft count. They require per-file report
search, scope and reviewed-code comparison, and the library callable evidence below. The [compiler receipt](data/drafts/66/provenance/historical-implementation-source.json)
records the callable rosters and the library addresses extracted from deployed bytecode.

| Implementation | Ethereum address | Direct callables |
| --- | --- | ---: |
| GDA | `0xf8e8ddfc64b83905913881ff8197f034f54f3fd7` | 32 |
| GDA | `0x35aed9e37fc7b8030d4b643139bfe63f15d12ead` | 32 |
| GDA | `0x7f64b0d694e1c506cab5b20a4d73551d926f08b9` | 33 |
| GDA | `0xd5529d1f9bd3aee2efe7a5d6c2330541d2030879` | 33 |
| GDA | `0xf10e526e33f3f377e5b11d62e091fe3f4162a3d0` | 36 |
| GDA | `0x9da054d80de6fcf920d4e22346ccf20aafdc83b5` | 36 |
| GDA | `0x25456ab28afc368c39e5274af59c4028e85718bf` | 36 |
| SuperToken factory | `0xa90e28d1d0eb9ff67018dbdd315ea3e7d28783e1` | 19 |

The [linked-library ledger](data/drafts/66/provenance/historical-library-source.json) reconciles all 12 distinct
historical link addresses to two pinned runtime reads. Ten have exact Sourcify matches and complete runtime rebuilds,
including the current SlotsBitmapLibrary already in the draft. The other nine qualified libraries add 20 compiler
methods awaiting per-file audit status. Two SuperfluidPoolDeployerLibrary addresses still need accepted source.

| Library address | Consumer implementation | Source gap |
| --- | --- | --- |
| `0x614af783f33707236afee6144fe99650cd5815a5` | `0xd5529d1f9bd3aee2efe7a5d6c2330541d2030879` | Sourcify 404 and Blockscout partial. The partial source rebuild matches the executable bytes and differs in metadata. |
| `0x7ecd98cd9de70e5465b36533e95d86e5fd578b88` | `0x25456ab28afc368c39e5274af59c4028e85718bf` | Sourcify 404 and Blockscout partial. The partial source rebuild matches the executable bytes and differs in metadata. |

The [historical report comparisons](data/drafts/66/provenance/historical-report-comparisons.json) recheck the held
report bytes, quoted scope, reviewed-commit roles and exact defining paths for 21 file comparisons.
Five normalized files equal their reviewed revisions and 16 differ. The
[historical callable source ledger](data/drafts/66/provenance/historical-callable-source.json) maps all 277 known
registry-qualified historical callables to compiler AST definitions. It links 244 to the historical comparisons
and 33 to exact-path, exact-hash file evidence in the earlier inventory. Function-level classification still
requires replaying the held-report search and the callable inline closure before assigning final statuses.

## Release gates

The repository manifest and catalog verifier pass for the existing branch catalog (55 protocols, 49,891 callables).
The comparison checkout of `origin/main` at `f5ce73b` also passes both checks (61 protocols, 50,631 callables).
The Superfluid catalog build in scratch stops first at the byte-identical proxy source-address assertion. A
diagnostic subset without those proxies and GLMx then stops on the linked-library address mapping for
`0x658aace714e6307f89b7740e07aa0838416c9abd`. The collection has the verified runtime link offsets but the builder
looks for their addresses in compiler settings. Wiring the pinned link addresses into the scratch settings let
the diagnostic subset build 692 callable entries with zero scope bindings across 54 contracts. The existing
proxy-class configuration then represented the three token proxy instances with the same witness. The diagnostics also
flagged Solidity library ABI inputs typed as `ISuperfluidToken` that the current ABI parser skips. The website's
four status checkers require a canonical Superfluid
export, including immutable-beacon routing and per-instance expansion. Independent PR review is pending.
The [preservation check](data/drafts/66/provenance/release-readiness.json) reconciles every draft row and confirms
that the website Part 2 exports from current main and the draft overlay are byte-identical across all 50,631
existing rows. Both exports cover the released catalog. The Superfluid status-row export and four checkers
remain blocked on canonical integration.

## Canonical build (Kiro, 2026-12-09) — supersedes the draft counts above

The draft rows above were per instance (7,548). The canonical catalog follows the pipeline's class model: each SuperToken
and pool proxy runtime is one class (a verified sample, every instance enumerated and runtime-checked on two providers),
so instance functions are counted once.

- Build `data/catalog/superfluid-be6aecb50975e980.json`: **665 callables, 45 contracts**, config
  `scripts/catalog-sources/superfluid.json`, pinned reads `data/catalog/pinned-state-superfluid-2026-12-09.json`
  (563 reads agree on drpc and mevblocker).
- Official list: `packages/metadata/networks.json` at superfluid-org/protocol-monorepo `efb215f3` (sha256 3c7fd19c…):
  all 20 Ethereum addresses are included (registry pointers checked by prepare). Token list v5.48.0 SuperTokens and the
  factory's 18 SuperTokenCreated tokens: 15 UUPSProxy tokens in 3 runtime classes, ETHx and SunoUSDCx as own entries,
  GLMx left out (below). 128 GDA pools in 2 BeaconProxy classes (Blockscout full samples). Protocol contracts reached
  through getters (implementations, pool beacon and logic, PoolAdminNFT, host forwarders, SimpleACL, yield backends,
  current SuperToken logic, GDA linked libraries) are included.
- notIncluded: GLMx 0xcdcd482a… (unverifiable: Sourcify 404, Blockscout partial, no verified twin; no Sourcify
  submission made), 8 superseded implementations (7 GDA, 1 SuperTokenFactory), the 11 libraries only those link,
  underlying ERC-20s, third-party DeFi contracts.

| Status | Callables |
| --- | ---: |
| Audited, same code | 37 |
| Audited earlier version, code changed | 435 |
| Audit found, code not confirmed | 18 |
| No report found yet | 175 |
| Not checked | 0 |

Evidence: `data/supplements/full-version-superfluid.v1.json` (8 reports, 50 bindings, 44 credit rulings) and
`full-version-superfluid-audit-search.v1.json` (27 searches). Credit is given only where the report's scope section names
the file, its contract or its repository, with page and quote, and the deployed file is compared with the reviewed commit:
PeckShield 2021-01 (repository at e31d135, p5), Halborn 2022-02 (file list at 2fb0afd, p10), Trail of Bits 2023-12
(GDA and SuperfluidPool contracts at 4ece1a3, p10), Sherlock 2026-01 (file list at d69e4b0, p2), Sherlock 2026-05
(file list at cd60029, p2), OpenZeppelin 5.0 and 5.4 release audits for the v5 library files. "And their dependencies"
(Trail of Bits) and finding locations are not treated as scope. FlowScheduler and VestingScheduler are in the 2022
scheduler review's scope, but its commit 0b82188 is not public: Audit found, code not confirmed. Sherlock "Final Commit"
values are recorded as cited only; comparisons use the audited commit.

Checks: `npm run manifest`, `npm run check`, `npm run verify` pass (75 protocols, 91,358 callables). Site check with
`explorerSummaries()`: same-code 37, earlier-version 435, not-compared 18, no-report 175, not-checked 0.

Open for the finalizer:
- The build used one local change to `build-function-catalog.mjs` (veersec): `librariesOf()` falls back to Sourcify's
  `runtimeBytecode.transformationValues.libraries` (checked against `linkReferences`) when `compilerSettings.libraries` is
  empty. Sourcify records the GDA's two library links only there. Without it the two linked libraries cannot be built
  as `linked library` entries. The patch is ~15 lines and is not in veersec main; rebuilding this catalog needs it.
- GLMx stays out until its source is verified by someone allowed to submit it.
