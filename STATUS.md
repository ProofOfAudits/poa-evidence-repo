# Lido: CuratedModule upgraded at block 26,506,947 (issue ProofOfAudits/veersec#174)

Draft. Do not merge. A second reviewer must approve this PR (CONTRIBUTING.md section 3).

This file replaces the `STATUS.md` of `main`, which still holds unresolved git conflict markers from #65, #69 and #70
(Sablier Lockup, UMA Optimistic Oracle V3, Angle Transmuter). This PR does not carry those markers. It does not
resolve them for those protocols either: their own PRs keep their status text.

## What changed on chain

The Curated Module v2 proxy `cmv2-curatedmodule` (OssifiableProxy `0xda5f930ce326eb5205085d66c72a4e79d60cb8c1`) was
upgraded after the pinned block 26,392,435.

| Item | Value |
|---|---|
| Upgrade transaction | `0x7dc0be52b99a08b164af88e01dba740f79114ee29fc6c04ea5f03a11b17ff261` (status 1, from `0xdad91c34dad7261c0c1211d3a2f79c2cc70fca51`, to `0xce0425301c85c5ea2a0873a2dee44d78e02d2316`) |
| Upgrade block | 26,506,947 (`0x19476c3`), hash `0x5a87a1936b56096ecb9ed5f65149183ec533c8c0cd663443dc64e5f00ce78f81` |
| Log | `Upgraded(address)` (topic0 `0xbc7cd75a20ee27fd9adebab32041f755214dbc6bffa90cc0225b39da2e5c2d3b`), log index 11, emitted by the proxy, implementation `0x02befd784c6c382a021774472563671ae23980c0` |
| `Upgraded` logs of the proxy in blocks 26,392,435 to 26,606,129 | exactly 1 (the one above) |
| EIP-1967 implementation slot | `0x959fc67f...` at blocks 26,392,435 and 26,506,946; `0x02befd78...` at 26,506,947 and 26,606,129 |
| Old implementation | `0x959fc67fe53c8a6c7a1aed73430aa07a36ed9337`, runtime 23,505 bytes, keccak `0xf7bc4da51d6f2f0f1394fd0bd084feaf2bde68a4dcb00d5354d679761c9c0560` |
| New implementation | `0x02befd784c6c382a021774472563671ae23980c0`, runtime 24,517 bytes, keccak `0x23876d16958f96487f26a614eaeb0221d6893da75fb49df6896ec233697c405c` |
| Linked library, old | CuratedDepositAllocator `0xa4fcd4dda0e4a847142e3592c97c77d8b9b3cf5f`, runtime keccak `0xbf5741f29e625cc0675d04bc3823ddecf78e7443e33f554e6fd6f4a3a22caf5f` |
| Linked library, new | CuratedDepositAllocator `0x691e8ba3dbf3e2e33a8c5641b15d4d24f3837f37`, runtime keccak `0xca5fa0f7c9384915de5d443b59119ffb2c5a4719808535a855321c563dd832ce` |

No other Lido contract changed. All 584 reads of `pinned-state-lido-2026-11-21.json` (189 runtimes, beacon and
implementation slots, the version read and the beacon implementation call) were sent again at block 26,606,129 to
two providers. The answers agree between the providers, and the only answer that differs from block 26,392,435 is
the CuratedModule proxy implementation slot. The Staking Vault Factory has one more `VaultCreated` event (43 at
block 26,606,129, 42 at 26,392,435; the new vault was created in blocks 26,493,048 to 26,503,047). It is one more
instance of the existing `staking-vault-proxy` class (same sample and implementation); the capture updates the
instance count. It is not a changed contract.

## Blocks

- **Lido is rebuilt at finalized block 26,606,129** (`0x195fa31`), hash
  `0xa272960bf00d8d37cae6c9f8f301acca2122b689c9929ca082a63abfaa0b0c92`, timestamp `0x6b1bc4d7`. The same hash was
  returned by mevblocker, tenderly, flashbots and publicnode. The finalized head at the time of the read was 26,608,557.
- **Every other protocol stays at block 26,392,435** (`manifest.snapshotBlock`), unchanged.
- **The earlier Lido evidence at 26,392,435 is kept** for history: `data/catalog/lido-41dc8d0e72b1b0db.json` and
  `data/catalog/pinned-state-lido-2026-11-21.json` are byte-identical to `main`. `data/catalog/index.json` lists the new
  build `data/catalog/lido-64161b57d931d482.json` (buildId `64161b57d931d4824f83f87ad73c71fc79a102b76d62c11f2a95f499e7e14aac`)
  and names `lido-41dc8d0e...` under `supersedes` with the upgrade transaction and block as the reason.
- New pinned reads: `data/catalog/pinned-state-lido-2026-12-11.json` (609 reads; base block `0x195fa31` and its hash;
  includes the upgrade receipt and the `Upgraded` log windows as `upgrade-event` reads).

## Providers used

| Read | Provider |
|---|---|
| Catalog capture at 26,606,129 (`pinned-state-lido-2026-12-11.json`), primary | mevblocker (`https://rpc.mevblocker.io`) |
| Same capture, cross-check (every read must agree) | tenderly public gateway (`https://gateway.tenderly.co/public/mainnet`) |
| `Upgraded` log scan and the `VaultCreated` count (log windows of 10,000 blocks) | mevblocker; the log scan was also matched on tenderly |
| Block hash of 26,606,129 | mevblocker, tenderly, flashbots and publicnode (publicnode only for this current-state read; it keeps no archive state) |
| Replay of the 584 reads of 2026-11-21 at 26,606,129 | mevblocker and tenderly |

drpc (the scripts' default primary) was not used.

## Source verification (Sourcify v2, chain 1)

| Address | Contract | match | creationMatch | runtimeMatch | verifiedAt | Deployed in |
|---|---|---|---|---|---|---|
| `0x02befd784c6c382a021774472563671ae23980c0` | `src/CuratedModule.sol:CuratedModule` (0.8.33) | match | match | match | 2026-11-10T18:00:57Z | block 26,385,554, tx `0x3022badc...3ec0f` |
| `0x691e8ba3dbf3e2e33a8c5641b15d4d24f3837f37` | `src/lib/allocator/CuratedDepositAllocator.sol` (0.8.33) | match | match | match | 2026-11-19T19:13:14Z | block 26,385,524, tx `0xdce1809e...eebeb` |
| `0x959fc67fe53c8a6c7a1aed73430aa07a36ed9337` | `src/CuratedModule.sol:CuratedModule` (0.8.33) | match | match | match | 2026-07-03T12:31:54Z | block 25,451,059 |
| `0xa4fcd4dda0e4a847142e3592c97c77d8b9b3cf5f` | `src/lib/allocator/CuratedDepositAllocator.sol` (0.8.33) | match | match | match | 2026-07-03T12:32:03Z | block 25,451,051 |
| `0xda5f930ce326eb5205085d66c72a4e79d60cb8c1` | `src/lib/proxy/OssifiableProxy.sol` (0.8.33) | match | match | match | 2026-07-03T12:31:24Z | block 25,451,053 |

The Sourcify sources of `0x02befd78` equal the files at the audited commit
`lidofinance/community-staking-module@7bdcfb631b13d24e8fae3b5ba0e11d4be07b84f9` (fetched from raw.githubusercontent.com):

| File | sha256 (Sourcify = commit 7bdcfb63) |
|---|---|
| `src/CuratedModule.sol` | `0084c467b1d1f8400c69ede636d46103950688fec936c96fab0cf55a2ae15413` |
| `src/interfaces/ICuratedModule.sol` | `83c4376529d03c704518efcbcc3d5dbc8a714024dcf6f86cb2f047c1cd89ad60` |
| `src/lib/allocator/CuratedDepositAllocator.sol` | `697701799d25dd92724df52c0c5e1a784a9dde932fefd1a46190b600a75ebdc7` |
| `src/lib/TopUpAllocationLib.sol` | `bf2269b3d4b86eab998c5b4468c35751a7fc7ed4db46dc5d694dc0f8fd39e322` |

## Catalog entries

| Key | Address | On `main` (block 26,392,435) | On this branch (block 26,606,129) |
|---|---|---|---|
| `cmv2-curatedmodule` | `0xda5f930c...` | proxy, routed to `0x959fc67f` | proxy, routed to `0x02befd78` (9 functions, unchanged) |
| `cmv2-curatedmodule-implementation-active` | | `0x959fc67f` (103 functions) | `0x02befd78` (108 functions) |
| `cmv2-curatedmodule-implementation-previous` | `0x959fc67f` | (did not exist) | direct contract, not routed at the block (103 functions) |
| `cmv2-curatedmodule-implementation-proposed` | | `0x02befd78`, `deploymentState: proposed` (108 functions) | removed |
| `cmv2-curateddepositallocator-active` | | `0xa4fcd4dd` | `0x691e8ba3` (linked library) |
| `cmv2-curateddepositallocator-previous` | `0xa4fcd4dd` | (did not exist) | linked library of the previous implementation |
| `cmv2-curateddepositallocator-proposed` | | `0x691e8ba3`, proposed | removed |

The build still has 189 contracts with the same 189 addresses as the build on `main`, and 4,335 functions.

## Changed rows

Function ids are `<catalog key>:<selector>`. The key renames move rows between keys without changing them:

- the 108 rows of `cmv2-curatedmodule-implementation-proposed` on `main` (code `0x02befd78`) are now the rows of
  `cmv2-curatedmodule-implementation-active`, equal in status, group, lead, firms and reviewed commits (0 differences);
- the 103 rows of `cmv2-curatedmodule-implementation-active` on `main` (code `0x959fc67f`) are now the rows of
  `cmv2-curatedmodule-implementation-previous`, equal in the same fields (0 differences).

Compared by function id, these are the rows of `cmv2-curatedmodule-implementation-active` whose status or source
changed (the code behind the id is now `0x02befd78`):

| Function | Selector | Source file | Status on main (`-active`, 0x959fc67f) | Status on this branch (`-active`, 0x02befd78) |
|---|---|---|---|---|
| `META_REGISTRY` | `0x03a3279d` | `src/CuratedModule.sol` | same-code (Certora, Statemind; 3b0c016c, 4d3de665) | same-code (MixBytes; 7bdcfb63) |
| `allocateDeposits` | `0x783b8a65` | `src/CuratedModule.sol` | same-code (Certora, Statemind; 3b0c016c, 4d3de665) | same-code (MixBytes; 7bdcfb63) |
| `getDepositAllocationTargets` | `0xc3b497f9` | `src/CuratedModule.sol` | same-code (Certora, Statemind; 3b0c016c, 4d3de665) | same-code (MixBytes; 7bdcfb63) |
| `getDepositsAllocation` | `0xc82b1bb1` | `src/CuratedModule.sol` | same-code (Certora, Statemind; 3b0c016c, 4d3de665) | same-code (MixBytes; 7bdcfb63) |
| `getNodeOperatorWeightAndExternalStake` | `0x9703e7bc` | `src/CuratedModule.sol` | same-code (Certora, Statemind; 3b0c016c, 4d3de665) | same-code (MixBytes; 7bdcfb63) |
| `getOperatorWeights` | `0x08ca8c6d` | `src/CuratedModule.sol` | same-code (Certora, Statemind; 3b0c016c, 4d3de665) | same-code (MixBytes; 7bdcfb63) |
| `getTopUpAllocationTargets` | `0x7fd63efb` | `src/CuratedModule.sol` | same-code (Certora, Statemind; 3b0c016c, 4d3de665) | same-code (MixBytes; 7bdcfb63) |
| `initialize` | `0xc4d66de8` | `src/CuratedModule.sol` | same-code (Certora, Statemind; 3b0c016c, 4d3de665) | same-code (MixBytes; 7bdcfb63) |
| `notifyNodeOperatorWeightChange` | `0x20a55b48` | `src/CuratedModule.sol` | same-code (Certora, Statemind; 3b0c016c, 4d3de665) | same-code (MixBytes; 7bdcfb63) |
| `obtainDepositData` | `0xbee41b58` | `src/CuratedModule.sol` | same-code (Certora, Statemind; 3b0c016c, 4d3de665) | same-code (MixBytes; 7bdcfb63) |
| `ENABLE_TOP_UP_ALLOCATION_ROLE` | `0xd51b1f2b` | `src/CuratedModule.sol` | not in the contract (added by the new implementation) | same-code (MixBytes; 7bdcfb63) |
| `disableTopUpAllocation` | `0x7ec9ffe3` | `src/CuratedModule.sol` | not in the contract (added by the new implementation) | same-code (MixBytes; 7bdcfb63) |
| `enableTopUpAllocation` | `0xa391de18` | `src/CuratedModule.sol` | not in the contract (added by the new implementation) | same-code (MixBytes; 7bdcfb63) |
| `finalizeUpgradeV2` | `0x88984a97` | `src/CuratedModule.sol` | not in the contract (added by the new implementation) | same-code (MixBytes; 7bdcfb63) |
| `isTopUpAllocationEnabled` | `0xe598a1bf` | `src/CuratedModule.sol` | not in the contract (added by the new implementation) | same-code (MixBytes; 7bdcfb63) |


The other 93 functions of the contract keep their status, group, lead, firms and reviewed commits. The proxy
`cmv2-curatedmodule` keeps its 9 rows byte-identical; its routing reads now name `0x02befd78`. Lido group counts are
unchanged in total (same-code 3,392, no-report 755, earlier-version 136, inferred 43, commit-not-public 9; 0 not checked).

Statemind ("Lido CSM V3 and CM V2 audit", commit `4d3de665`) and Certora ("Lido CSM v3 and CM v2 security review", commit `3b0c016c`) no longer credit
`src/CuratedModule.sol` of the active implementation: they reviewed the code of `0x959fc67f`, and their bindings now
name `cmv2-curatedmodule-implementation-previous`. The MixBytes CMv2 Top-Up Control audit (timeline 29.10.2026 to
30.10.2026, audited commit `7bdcfb63`, commit role `reviewed` by rule `audited-version`, quote on page 6) credits
`src/CuratedModule.sol`, `src/interfaces/ICuratedModule.sol` and `src/lib/allocator/CuratedDepositAllocator.sol` of the
active implementation through its existing `scope-list` binding (quote on page 5, "Scope of Audit"), with
`codeMatch` source-identical at `7bdcfb63`.

### Unchanged rows

Part 2 export of `main` 922a117 (98,968 functions, sha256 `6cee8e6e...0a8687`) compared per function with the export of
this branch (98,968 functions, sha256 `f98feb7f...c66c6a`), by sha256 of the full row:

| Rows | Main | Byte-identical on the branch |
|---|---:|---:|
| 79 other protocols | 94,633 | 94,633 |
| Lido, every contract except the CuratedModule proxy and implementations | 4,115 | 4,115 |
| Lido `cmv2-curatedmodule` (proxy) | 9 | 9 |

Output: `docs/changes/2026-12-11-lido-curatedmodule/checker-output-rowdiff-vs-main.txt`.

## Supplements

The binding generator `docs/evidence/full-versions-2026-11-21/build_lido_bindings.py` of ProofOfAudits/veersec (veersec
`main` 52c6fb81a) was run twice with the same held documents: once on the data of `main` and once on the data of this
branch. The difference between the two runs is the effect of this change, and only that difference is applied to the
committed files:

| File | Change |
|---|---|
| `data/supplements/full-version-lido.v1.json` | `contractIds` of 10 bindings: MixBytes Top-Up Control on `CuratedModule.sol`, `ICuratedModule.sol`, `CuratedDepositAllocator.sol` (`-proposed` to `-active`); Statemind CSM V3 and CM V2 and Certora CSM v3 and CM v2 on `CuratedModule.sol` and `CuratedDepositAllocator.sol` (`-active` to `-previous`); the `AssetRecovererLib.sol` binding of each of these three reports (`-proposed` to `-previous` in its contract list) |
| `data/supplements/candidates/lido-fv-mb-cmv2-topup.json` | the generator's own output; two claims change order (TopUpAllocationLib.sol, CuratedDepositAllocator.sol), no text changes |
| `data/supplements/commit-search-leads.v1.json` | the 2 Lido leads (OpenZeppelin `AccessControlUpgradeable.sol`, `AccessControlEnumerableUpgradeable.sol`): `-proposed` to `-previous` in `contractIds`, from two runs of `docs/evidence/part2-2026-11-28/build_commit_leads.py` (main export, branch export) |

No contract key `-proposed` is left in any supplement. `full-version-lido-audit-search.v1.json` is unchanged (both runs
give the same file).

Point for the reviewer: a fresh run of these two generators on the data of `main` does not reproduce the committed bytes
of `main` (for example the committed Statemind Staking Router v3 binding of `WithdrawalVault.sol` uses `4920732c`, which
`commit-roles.v1.json` classifies as ambiguous; the committed leads file has 241 leads, a fresh run 322). That
difference exists before this change and is not part of it, so the committed bytes are kept, as the runbook did for
morpho and euler (`full-versions-2026-11-21/README.md`). It should be looked at separately.

## Checkers

Run from ProofOfAudits/veersec `main` 52c6fb81a (checkers not edited) on the Part 2 export of this branch, with the
held documents of `docs/evidence/part2-2026-11-28/fetch_documents.py` plus three Lido reports the binding generator
needs (Composable Security EDF on-chain audit `357f3e0d...`, MixBytes two-phase voting `c92a2f23...`, Statemind Lido V2
`2c51f905...`; each downloaded from lidofinance/audits@606ee4f8 and checked against its recorded sha256). Full outputs
are in `docs/changes/2026-12-11-lido-curatedmodule/`.

| Checker | Scope | PASS | FAIL | UNAVAILABLE | Per function against `main` |
|---|---|---:|---:|---:|---|
| `part2-2026-11-28/check_same_code.py` | Lido | 3,392 | 0 | 0 | 0 changed |
| `part2-2026-11-28/check_same_code.py` | all 80 protocols | 16,521 | 19,470 | 1,785 | per-protocol lines identical to `main`; 37,776 rows, 0 changed |
| `true-negatives-2026-12-03/check_code_changed.py --only lido` | Lido | 136 | 0 | 0 | 0 changed |
| `true-negatives-2026-12-03/check_not_confirmed.py --only lido` | Lido | 7 | 45 | 0 | 0 changed, 0 new FAIL |
| `true-negatives-2026-12-03/check_no_report.py --only lido` | Lido | 462 | 293 | 0 | 0 changed, 0 new FAIL |
| `full-versions-2026-11-21/tp_gate.py` (`gate()`) on the 7 source-identical CuratedModule bindings | Lido | 7 | 0 | 0 | |

- The 45 and 293 Lido FAIL rows of `check_not_confirmed.py` and `check_no_report.py` exist on `main` as well (the same
  counts as the documented baseline in `true-negatives-2026-12-03/README.md`). This change adds none and removes none.
- "Per function against `main`" compares each row's state, category and reason with the same checker run on the export
  of `main`, mapping the renamed keys to the code they hold (`-proposed` on `main` to `-active` here, `-active` on
  `main` to `-previous` here). The `main` runs of the three Lido checkers used the same held documents
  (`checker-output-*-lido-main.txt`). With the documents held at the earlier baseline, 12 `check_no_report.py` rows
  (FAIL on both sides) quoted another report in their reason, because the Statemind Lido V2 report was not held then.
- The FAIL and UNAVAILABLE rows of the all-protocol `check_same_code.py` run are in later protocols and exist on `main`
  with the same counts.
- `build_lido_bindings.py` does not call `tp_gate.py` (only the newer generators do), so the gate was run directly on
  the source-identical bindings of the CuratedModule implementations.
- 0 Lido functions are "not checked": each of the 4,335 is in one of the five groups listed under "Changed rows".

## Function ids and claim ids

- Function ids under `cmv2-curatedmodule-implementation-active` and `cmv2-curateddepositallocator-active` now name the
  new code (`0x02befd78`, `0x691e8ba3`), where on `main` they named `0x959fc67f` and `0xa4fcd4dd`. An external reference
  to such an id stored before this change must be read against the old build `lido-41dc8d0e...`, or mapped to the
  `-previous` key. This follows the owner's key renaming (`-proposed` to `-active`); the owner is asked to confirm it.
- In `data/supplements/candidates/lido-fv-mb-cmv2-topup.json` the claims `lido-fv-mb-cmv2-topup-10` and `-11` swap
  targets (TopUpAllocationLib.sol and CuratedDepositAllocator.sol) because of the generator's ordering. Nothing in this
  repository refers to these claim ids. Consumers outside this repository must not rely on them across this change.
- The generator side (veersec) and its consumers were not checked against `manifest.protocolBlocks`. Merging uploads
  the release and marks it active, so the veersec change, or a check that its readers accept a Lido block different
  from the manifest block, should come first.
- This `STATUS.md` replaces the file of `main`, which holds unresolved conflict markers and the blurbs of #65, #69 and
  #70. Those texts stay in their PRs, as `CONTRIBUTING.md` asks for one status per PR.

## Reviewer point: MixBytes diff scope (base 31e9f1f4)

The MixBytes "Lido CMv2 Top-Up Control" report (`MixBytes Lido CMv2 Top-Up Control Security Audit Report 11-2026.pdf`,
lidofinance/audits@606ee4f87f49afb4b1d79c49f79e5164ae20507e, sha256
`6fb41291e7ada467e44aaf4541f54ef7753ff00e5b49d305efe77a763442550e`, downloaded again for this PR) reads:

- page 5, "Scope of Audit": `src/lib/TopUpAllocationLib.sol`, `src/CuratedModule.sol`,
  `src/interfaces/ICuratedModule.sol`, `src/lib/allocator/CuratedDepositAllocator.sol`; "Versions Log":
  `31e9f1f4ea410b541293648c7bfb7dbed9b372bb` "Diff Base", `7bdcfb631b13d24e8fae3b5ba0e11d4be07b84f9` "Audited Commit";
- page 6, "Mainnet Deployments": "CuratedModule.sol (implementation) 0x02bEFd784c6C382a021774472563671Ae23980C0" and
  "CuratedDepositAllocator.sol 0x691e8BA3DBf3E2E33a8C5641B15d4d24F3837F37"; "Both contracts were deployed from the
  audited commit 7bdcfb631b13d24e8fae3b5ba0e11d4be07b84f9";
- page 3, "Executive Summary": "The review covered TopUpAllocationLib.sol in full and the target-commit diffs of the
  other scoped files against previous audit commit 31e9f1f4ea410b541293648c7bfb7dbed9b372bb".

So for `src/CuratedModule.sol` the report reviewed the diff against `31e9f1f4`, not the whole file. The existing
`scope-list` binding (page 5 quote `src/CuratedModule.sol`) is what credits the whole file, and with it all 15 changed
rows above. **The second reviewer must confirm that reading** (or decide that only the functions the diff touched may
be credited, which would be a new creditRuling in the generator). In `commit-roles.v1.json` of veersec, `31e9f1f` of
this document has role `reviewed` (rule `audited-version`, page 3 quote) and `7bdcfb6` role `reviewed` (rule
`audited-version`, page 6); the bindings compare the deployed files with `7bdcfb63` only.

## Verifier change (per-catalog block)

`scripts/verify-function-catalog.mjs` assumed one block for every catalog. The change is backward compatible:

- `data/catalog/manifest.json` gets an optional `protocolBlocks` map (here only
  `lido: {snapshotBlock: "0x195fa31", snapshotHash: "0xa272960b...b0c92"}`). A catalog is checked at
  `protocolBlocks[id]` when present, else at `manifest.snapshotBlock` (26,392,435) as before. An entry must name an
  existing protocol and a block different from the manifest block.
- Pinned-state extension files: an extension's base hash must be the manifest hash or the `protocolBlocks` hash of the
  protocol in its file name; then its request blocks and block read must equal that block. A catalog is checked only
  against the pinned sets at its own block. The old Lido catalog (`lido-41dc8d0e...`) is no longer in `index.protocols`,
  so nothing is verified against the old extension (`pinned-state-lido-2026-11-21.json`) any more. Both are protected
  by their manifest and `release.json` hashes, and the verifier now also checks that every build listed under
  `supersedes` still matches its recorded `buildId` and content digest. The reads of the old extension are not
  re-checked semantically.
- New check of `upgrade-event` reads: the receipt has status 1 and the recorded block, the log windows are contiguous
  up to the catalog block, and they hold exactly one `Upgraded` log in the named transaction that names the catalog's
  implementation. The first window must start at the block of the build named first under `supersedes`
  (26,392,435 for Lido), and the upgrade block must lie after that block and up to the catalog block. A catalog listed
  in `protocolBlocks` must carry this record; for other catalogs the record is checked when present.
- Every other protocol is verified exactly as before. The generator side (capture `--block`, `--endpoint`,
  `--cross-check-endpoint`, per-protocol block in `build-function-catalog.mjs`) is a separate veersec change, not in
  this repository.

## Official deployment list

Lido docs, deployed contracts page:
[lidofinance/docs@69250e35 `docs/deployed-contracts/index.md`](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md)
(commit of 2026-11-10, the same list as the build on `main`). The build's scope is the Ethereum mainnet part of that
page: core, stVaults, consolidation, oracles, EDF, Aragon DAO, Dual Governance, CircuitBreaker, TokenRateNotifier, the
staking modules (Curated v1, Simple DVT, CSM, CSM 0x02, Curated v2) and the Lido-owned L1 bridges (Arbitrum,
Optimism, Base, Unichain). Implementations the page does not list are read from their proxies at the pinned block.

The page has 553 distinct addresses: 177 are catalog contracts (table below, with their line), 376 are left out
(second table). 12 catalog contracts are not on the page (implementations read from proxies, one linked library and
the stVault proxy class). The address set is the same as in the build on `main`; only the meaning of the CuratedModule
and CuratedDepositAllocator keys changed (see "Catalog entries").

The docs moved on after 69250e35. At `main` 1e44223d (2026-12-11):

- commit a6091ca (2026-11-27) removed the "proposed" markers: only the new CuratedModule implementation `0x02befd78`
  and allocator `0x691e8ba3` are listed; the old `0x959fc67f` and `0xa4fcd4dd` are no longer listed. This build has
  both, with the old ones as `-previous`.
- commit c64f303 (2026-11-27) lists a new Curated Verifier `0x8c9C8c8C91D6de09D256264B33E7C54794feb033` (no code at
  26,392,435; 11,473 bytes at 26,606,129) in place of `0xC392F457960f1B13Ebaf1aa6C065479dD507E1E3` (catalog
  `cmv2-verifier`, code unchanged on chain). Not added here: a new contract is a separate new-contract report. Neither
  CuratedModule implementation embeds either verifier address.
- new rows: a CMv2 to CMv2 Consolidation Migrator (proxy `0xc8a7F4917cA03FDCD24a5E11A48Ab448318976e7`, implementation
  `0x5D2DDD6817180c2135b4652503bD555c2d3Bb392`), the Lido Automation Owner Safe `0x23AC4BF8...`, and new
  Wormhole/Axelar transceiver implementation rows. Not added (new-contract reports or outside the scope above).

The build keeps 69250e35 as `deploymentDoc`: pinning the newer page would move every line number and drop
`0xC392...` from the list. The two new active entries carry a note that 69250e35 still lists them as proposed.

### Left out

| Docs section (69250e35) | Distinct addresses left out | Reason (catalog notIncluded) |
|---|---:|---|
| Dual Governance | 4 (4 named one by one in notIncluded) | 3 committees are Safe multisigs, not Lido code; the Veto Signaling Escrow instance is an EIP-1167 clone with no verified source (catalog `notIncluded`, one entry each) |
| Covered pausables and their pausers | 3 | the pausers (CircuitBreaker Committee, CSM Committee, CMC Committee) are committee accounts, not Lido contract code; every covered pausable of the table is in the build |
| Data Bus | 1 | DataBus is deployed on Gnosis Chain, Base, Optimism and Polygon PoS, not on Ethereum mainnet |
| Liquidity Pools | 6 | outside the build's scope (catalog `notIncluded`: "Easy Track and its factories, Stonks, NEST, CCIP Direct Staking, price feeds, liquidity pools, reward programs, legacy contracts, L2-side contracts") |
| Price Feeds | 10 | outside the build's scope (catalog `notIncluded`: "Easy Track and its factories, Stonks, NEST, CCIP Direct Staking, price feeds, liquidity pools, reward programs, legacy contracts, L2-side contracts") |
| Reward Programs | 7 | outside the build's scope (catalog `notIncluded`: "Easy Track and its factories, Stonks, NEST, CCIP Direct Staking, price feeds, liquidity pools, reward programs, legacy contracts, L2-side contracts") |
| Legacy Aave V2 Integration | 7 | outside the build's scope (catalog `notIncluded`: "Easy Track and its factories, Stonks, NEST, CCIP Direct Staking, price feeds, liquidity pools, reward programs, legacy contracts, L2-side contracts") (legacy integration) |
| DAO Ops Contracts & Addresses | 2 | outside the build's scope (catalog `notIncluded`: "Easy Track and its factories, Stonks, NEST, CCIP Direct Staking, price feeds, liquidity pools, reward programs, legacy contracts, L2-side contracts") (reward programs tooling) |
| Bots | 1 | a bot account (Depositor bot), not Lido contract code |
| Lido Stonks Contracts | 9 | outside the build's scope (catalog `notIncluded`: "Easy Track and its factories, Stonks, NEST, CCIP Direct Staking, price feeds, liquidity pools, reward programs, legacy contracts, L2-side contracts") |
| Lido NEST Contracts | 9 | outside the build's scope (catalog `notIncluded`: "Easy Track and its factories, Stonks, NEST, CCIP Direct Staking, price feeds, liquidity pools, reward programs, legacy contracts, L2-side contracts") |
| Easy Track | 2 | outside the build's scope (catalog `notIncluded`: "Easy Track and its factories, Stonks, NEST, CCIP Direct Staking, price feeds, liquidity pools, reward programs, legacy contracts, L2-side contracts") |
| Easy Track Factories for Core Protocol | 1 | outside the build's scope (catalog `notIncluded`: "Easy Track and its factories, Stonks, NEST, CCIP Direct Staking, price feeds, liquidity pools, reward programs, legacy contracts, L2-side contracts") |
| Easy Track Factories for Staking Modules | 26 | outside the build's scope (catalog `notIncluded`: "Easy Track and its factories, Stonks, NEST, CCIP Direct Staking, price feeds, liquidity pools, reward programs, legacy contracts, L2-side contracts") |
| Easy Track Factories for Token Transfers | 49 | outside the build's scope (catalog `notIncluded`: "Easy Track and its factories, Stonks, NEST, CCIP Direct Staking, price feeds, liquidity pools, reward programs, legacy contracts, L2-side contracts") |
| Easy Track Factories for MEV-Boost Relay Allowed List management | 4 | outside the build's scope (catalog `notIncluded`: "Easy Track and its factories, Stonks, NEST, CCIP Direct Staking, price feeds, liquidity pools, reward programs, legacy contracts, L2-side contracts") |
| Easy Track Factories for stVaults Management | 10 | outside the build's scope (catalog `notIncluded`: "Easy Track and its factories, Stonks, NEST, CCIP Direct Staking, price feeds, liquidity pools, reward programs, legacy contracts, L2-side contracts") |
| Committees | 10 | multisig or team accounts listed by the docs page, not Lido contract code |
| Alliance | 2 | multisig or team accounts listed by the docs page, not Lido contract code |
| Dev Team Multisigs | 2 | multisig or team accounts listed by the docs page, not Lido contract code |
| Emergency Brakes Multisigs | 14 | multisig or team accounts listed by the docs page, not Lido contract code |
| Liquidity Observation Lab Multisigs | 14 | multisig or team accounts listed by the docs page, not Lido contract code |
| Other | 1 | multisig or team accounts listed by the docs page, not Lido contract code |
| Arbitrum part | 11 | L2-side contracts (catalog `notIncluded`, scope); the Lido-owned L1 bridge side of this section is in the build |
| Optimism part | 15 | L2-side contracts (catalog `notIncluded`, scope); the Lido-owned L1 bridge side of this section is in the build |
| Base part | 11 | L2-side contracts (catalog `notIncluded`, scope); the Lido-owned L1 bridge side of this section is in the build |
| Ethereum part | 7 | Linea L1 TokenBridge and its ProxyAdmin (Consensys bridge code, catalog `notIncluded`) and the Ethereum part of CCIP Direct Staking (outside the build's scope (catalog `notIncluded`: "Easy Track and its factories, Stonks, NEST, CCIP Direct Staking, price feeds, liquidity pools, reward programs, legacy contracts, L2-side contracts")) |
| Linea part | 13 | L2-side contracts (catalog `notIncluded`, scope); the Lido-owned L1 bridge side of this section is in the build |
| a.DI governance forwarding | 15 | BSC: third-party bridge code (BGD a.DI, Wormhole NTT) for wstETH on BSC, Ethereum part and BSC part (catalog `notIncluded`) |
| wstETH on BSC endpoints | 12 | BSC: third-party bridge code (BGD a.DI, Wormhole NTT) for wstETH on BSC, Ethereum part and BSC part (catalog `notIncluded`) |
| Unichain part | 9 | L2-side contracts (catalog `notIncluded`, scope); the Lido-owned L1 bridge side of this section is in the build |
| Lido Multichain Liquidity pools | 9 | outside the build's scope (catalog `notIncluded`: "Easy Track and its factories, Stonks, NEST, CCIP Direct Staking, price feeds, liquidity pools, reward programs, legacy contracts, L2-side contracts") |
| Ethereum (common) | 3 | CCIP Direct Staking (LidoCustomReceiver and its ProxyAdmin): outside the build's scope (catalog `notIncluded`: "Easy Track and its factories, Stonks, NEST, CCIP Direct Staking, price feeds, liquidity pools, reward programs, legacy contracts, L2-side contracts") |
| Legacy Contracts | 113 | outside the build's scope (catalog `notIncluded`: "Easy Track and its factories, Stonks, NEST, CCIP Direct Staking, price feeds, liquidity pools, reward programs, legacy contracts, L2-side contracts") |

### Included (189 catalog contracts)

| # | Catalog key | Address | Role | Docs line (69250e35) |
|---:|---|---|---|---|
| 1 | `lido-implementation` | `0x028271e30a695c0527a0c50ca30603fed004cdb0` | implementation | [L23](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L23) |
| 2 | `lido` | `0xae7ab96520de3a18e5e111b5eaab095312d7fe84` | proxy surface | [L22](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L22) |
| 3 | `lido-locator` | `0xc1d0b3de6792bf6b4b37eccdcc24e45978cfd2eb` | proxy surface | [L20](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L20) |
| 4 | `lido-locator-implementation` | `0x60e09f1791f1168d0450e4f100616b4a3f95119c` | implementation | [L21](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L21) |
| 5 | `accounting` | `0x23ed611be0e1a820978875c0122f92260804cddf` | proxy surface | [L24](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L24) |
| 6 | `accounting-implementation` | `0x3aa937ac2ab89cdd363edc6b5a4d4a42df5bc043` | implementation | [L25](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L25) |
| 7 | `wsteth-token` | `0x7f39c581f595b53c5cb19bd0b3f8da6c935e2ca0` | direct contract | [L26](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L26) |
| 8 | `wsteth-referral-staker` | `0xa88f0329c2c4ce51ba3fc619bbf44efe7120dd0d` | direct contract | [L27](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L27) |
| 9 | `eip712-steth` | `0x8f73e4c2a6d852bb4ab2a45e6a9cf5715b3228b7` | direct contract | [L28](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L28) |
| 10 | `staking-router` | `0xfddf38947afb03c621c71b06c9c70bce73f12999` | proxy surface | [L29](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L29) |
| 11 | `staking-router-implementation` | `0xdd76927045435c7605cf6f5f978cfb8cabdb5f80` | implementation | [L30](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L30) |
| 12 | `sr-lib` | `0xc0be9942fd8f54ab126a5f0ba649a90049ccad14` | linked library | [L31](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L31) |
| 13 | `beacon-chain-depositor` | `0xf98ac162eab766bdb9507c3584c00c535b8f6216` | linked library | [L32](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L32) |
| 14 | `deposit-security-module` | `0x39bb5d491e98a44d1bfe8047a737a81e296a63e0` | direct contract | [L33](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L33) |
| 15 | `execution-layer-rewards-vault` | `0x388c818ca8b9251b393131c08a736a67ccb19297` | direct contract | [L34](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L34) |
| 16 | `withdrawal-queue-erc721` | `0x889edc2edab5f40e902b864ad4d7ade8e412f9b1` | proxy surface | [L35](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L35) |
| 17 | `withdrawal-vault` | `0xb9d7934878b5fb9610b3fe8a5e441e8fad7e293f` | proxy surface | [L36](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L36) |
| 18 | `withdrawal-vault-implementation` | `0xfb4521bd151bfb45db6045d2d07e58e0f597e340` | implementation | [L37](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L37) |
| 19 | `burner` | `0xe76c52750019b80b43e36df30bf4060eb73f573a` | proxy surface | [L38](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L38) |
| 20 | `burner-implementation` | `0xee1e3b4f047122650086985f794f0db5f10ae49d` | implementation | [L39](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L39) |
| 21 | `mev-boost-relay-allowed-list` | `0xf95f069f9ad107938f6ba802a3da87892298610e` | direct contract | [L40](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L40) |
| 22 | `min-first-allocation-strategy` | `0x98f1da239a199574a4f7f371fd8fc0a872022c73` | linked library | [L41](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L41) |
| 23 | `triggerable-withdrawals-gateway` | `0xdc00116a0d3e064427da2600449cfd2566b3037b` | direct contract | [L42](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L42) |
| 24 | `top-up-gateway` | `0x3fc2c71579d80790aaa3fc7be8b66ac39dc57374` | proxy surface | [L43](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L43) |
| 25 | `top-up-gateway-implementation` | `0xb08dbc68c521cd7a4318dc4c807a42beb20f1106` | implementation | [L44](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L44) |
| 26 | `validator-exit-delay-verifier` | `0xbdb567672c867db533119c2dcd4fb9d8b44ec82f` | direct contract | [L45](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L45) |
| 27 | `vault-hub` | `0x1d201be093d847f6446530efb0e8fb426d176709` | proxy surface | [L46](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L46) |
| 28 | `vault-hub-implementation` | `0x6330fe7756fbe8649adfb9a541d61c5edb8b4d70` | implementation | [L47](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L47) |
| 29 | `predeposit-guarantee` | `0xf4bf42c6d6a0e38825785048124dbad6c9eaaac3` | proxy surface | [L48](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L48) |
| 30 | `predeposit-guarantee-implementation` | `0xe78717192c45736df0e4be55c0219ee7f9addd0d` | implementation | [L49](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L49) |
| 31 | `operator-grid` | `0xc69685e89cefc327b43b7234ac646451b27c544d` | proxy surface | [L50](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L50) |
| 32 | `operator-grid-implementation` | `0xa612e30d71d7d54aeaf4e5a21023f3f270932c2c` | implementation | [L51](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L51) |
| 33 | `staking-vault-factory` | `0x02ca7772ff14a9f6c1a08af385aa96bb1b34175a` | direct contract | [L55](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L55) |
| 34 | `staking-vault-beacon` | `0x5fbe8cef9ccc56ad245736d3c5baf82ad54ca789` | direct contract | [L56](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L56) |
| 35 | `staking-vault-implementation` | `0x06a56487494aa080dec7bf69128eda9225784553` | implementation | [L57](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L57) |
| 36 | `staking-vault-proxy` | `0x62e0d92cf7b8752b5292b9bcbbace4cfa1633428` | proxy class | not listed; PinnedBeaconProxy class of the Staking Vault Factory (sample vault) |
| 37 | `dashboard-implementation` | `0x294825c2764c7d412dc32d87e2242c4f1d989af3` | direct contract | [L58](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L58) |
| 38 | `validator-consolidation-requests` | `0xac4aae7123248684c405a4b0038c1560ec7fe018` | direct contract | [L59](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L59) |
| 39 | `defi-wrapper-factory` | `0x3f221b8e5bc098cc6c23611beeacaecfd77e1587` | direct contract | [L63](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L63) |
| 40 | `defi-wrapper-earn-strategy-factory` | `0x8fac09fd82f031d390b94622e2e4babf16fd2236` | direct contract | [L64](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L64) |
| 41 | `consolidation-migrator` | `0x9dc70b5a4f4f5e4af9058c983d560564f031f1d7` | proxy surface | [L68](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L68) |
| 42 | `consolidation-migrator-implementation` | `0x6fb4c152f092373dd71f0c07c83c1e77406599ab` | implementation | [L69](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L69) |
| 43 | `consolidation-bus` | `0xd907ce33b4be423823d1cffe80bd147e8b8554c8` | proxy surface | [L70](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L70) |
| 44 | `consolidation-bus-implementation` | `0xffde8acab9d7037f29198ad03ad6d05bac8b0a2e` | implementation | [L71](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L71) |
| 45 | `consolidation-gateway` | `0x17be979344f2c2cc806229a532d92f8742c10462` | direct contract | [L72](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L72) |
| 46 | `accounting-oracle` | `0x852ded011285fe67063a08005c71a85690503cee` | proxy surface | [L77](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L77) |
| 47 | `accounting-oracle-implementation` | `0xe4f03d1107d1905b6f2a28fcb6af221e0ce19136` | implementation | [L78](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L78) |
| 48 | `accounting-oracle-hash-consensus` | `0xd624b08c83baecf0807dd2c6880c3154a5f0b288` | direct contract | [L79](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L79) |
| 49 | `validators-exit-bus-oracle` | `0x0de4ea0184c2ad0baca7183356aea5b8d5bf5c6e` | proxy surface | [L81](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L81) |
| 50 | `validators-exit-bus-oracle-implementation` | `0x2c3386b39db89eef0f362a3be0c05a6811e809e3` | implementation | [L82](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L82) |
| 51 | `validators-exit-bus-hash-consensus` | `0x7fadb6358950c5faa66cb5eb8ee5147de3df355a` | direct contract | [L83](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L83) |
| 52 | `oracle-report-sanity-checker` | `0x147f8d3cf3004faf9bf94e88b54b6c06de507be9` | direct contract | [L84](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L84) |
| 53 | `oracle-daemon-config` | `0xbf05a929c3d7885a6aead833a992da6e5ac23b09` | direct contract | [L85](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L85) |
| 54 | `lazy-oracle` | `0x5db427080200c235f2ae8cd17a7be87921f7ad6c` | proxy surface | [L86](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L86) |
| 55 | `lazy-oracle-implementation` | `0x96c9a897d116ef660086d3aa67b3af653324ab37` | implementation | [L87](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L87) |
| 56 | `edf-delegation-factory` | `0xd990770eb2b4b6062eddb06892ff179c693b46e6` | direct contract | [L91](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L91) |
| 57 | `dao-kernel` | `0xb8ffc3cd6e7cf5a098a1c92f48009765b24088dc` | proxy surface | [L95](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L95) |
| 58 | `dao-ldo-token` | `0x5a98fcbea516cf06857215779fd812ca3bef1b32` | direct contract | [L96](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L96) |
| 59 | `dao-aragon-voting` | `0x2e59a20f205bb85a89c53f1936454680651e618e` | proxy surface | [L97](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L97) |
| 60 | `dao-aragon-token-manager` | `0xf73a1260d222f447210581ddf212d915c09a3249` | proxy surface | [L98](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L98) |
| 61 | `dao-aragon-finance` | `0xb9e5cbb9ca5b0d659238807e84d0176930753d86` | proxy surface | [L99](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L99) |
| 62 | `dao-aragon-agent` | `0x3e40d73eb977dc6a537af587d48316fee66e9c8c` | proxy surface | [L100](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L100) |
| 63 | `dao-aragon-acl` | `0x9895f0f17cc1d1891b6f18ee0b483b6f221b37bb` | proxy surface | [L101](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L101) |
| 64 | `dao-evmscriptregistry` | `0x853cc0d5917f49b57b8e9f89e491f5e18919093a` | proxy surface | [L102](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L102) |
| 65 | `dao-aragon-pm` | `0x0cb113890b04b49455dfe06554e2d784598a29c9` | proxy surface | [L103](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L103) |
| 66 | `dao-voting-repo` | `0x4ee3118e3858e8d7164a634825bfe0f73d99c792` | proxy surface | [L104](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L104) |
| 67 | `dao-lido-app-repo` | `0xf5dc67e54fc96f993cd06073f71ca732c1e654b1` | proxy surface | [L105](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L105) |
| 68 | `dao-node-operators-registry-repo` | `0x0d97e876ad14db2b183cfeeb8aa1a5c788eb1831` | proxy surface | [L106](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L106) |
| 69 | `dao-simple-dvt-repo` | `0x2325b0a607808de42d918db07f925ffccfbb2968` | proxy surface | [L107](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L107) |
| 70 | `dao-reserve-fund` | `0x8b3f33234abd88493c0cd28de33d583b70bede35` | direct contract | [L108](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L108) |
| 71 | `dg-emergency-protected-timelock` | `0xce0425301c85c5ea2a0873a2dee44d78e02d2316` | direct contract | [L112](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L112) |
| 72 | `dg-admin-executor` | `0x23e0b465633ff5178808f4a75186e2f2f9537021` | direct contract | [L115](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L115) |
| 73 | `dg-dual-governance` | `0xc1db28b3301331277e307fdcff8de28242a4486e` | direct contract | [L116](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L116) |
| 74 | `dg-dual-governance-config-provider` | `0xa1692af6fdfdd1030e4e9c4bc429986fa64cb5ef` | direct contract | [L117](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L117) |
| 75 | `dg-emergency-governance` | `0x553337946f2fab8911774b20025fa776b76a7cce` | direct contract | [L118](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L118) |
| 76 | `dg-veto-signaling-escrow-implementation` | `0xd6a67636c05beb5b4a5c90d408b03a63c4e39426` | direct contract | [L120](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L120) |
| 77 | `dg-reseal-manager` | `0x7914b5a1539b97bd0bbd155757f25fd79a522d24` | direct contract | [L121](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L121) |
| 78 | `dg-tiebreaker-core-committee` | `0xf65614d73952be91ce0ae7dd9cff25ba15bee2f5` | direct contract | [L123](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L123) |
| 79 | `dg-builders-sub-committee` | `0x3d3ba54d54bbff40f2dfa2a8e27bd4de3dab2951` | direct contract | [L125](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L125) |
| 80 | `dg-node-operators-sub-committee` | `0xdbfa0b8a15a503f25224fca5f84a3853230a715c` | direct contract | [L126](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L126) |
| 81 | `dg-ethereum-ecosystem-sub-committee` | `0xbf048f2111497b6df5e062811f5fc422804d4bae` | direct contract | [L127](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L127) |
| 82 | `dg-time-constraints` | `0x2a30f5ac03187674553024296bed35aa49749dda` | direct contract | [L128](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L128) |
| 83 | `circuit-breaker` | `0x6019cb557978296ba3c08a7b73225c0975dfb2f7` | direct contract | [L132](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L132) |
| 84 | `token-rate-notifier` | `0xbe05d12fd10919f1881125006523452f6aff791b` | direct contract | [L174](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L174) |
| 85 | `nor-node-operators-registry` | `0x55032650b14df07b85bf18a3a3ec8e0af2e028d5` | proxy surface | [L180](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L180) |
| 86 | `nor-node-operators-registry-implementation` | `0x6828b023e737f96b168acd0b5c6351971a4f81ae` | implementation | [L181](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L181) |
| 87 | `sdvt-node-operators-registry` | `0xae7b191a31f627b4eb1d4dac64eab9976995b433` | proxy surface | [L185](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L185) |
| 88 | `csm-permissionlessgate` | `0xb8cd8f059ad7a5db8cafde34aab007317f7156c8` | direct contract | [L191](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L191) |
| 89 | `csm-vettedgate-identified-community-stakers-gate` | `0xb314d4a76c457c93150d308787939063f4cc67e0` | proxy surface | [L192](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L192) |
| 90 | `csm-vettedgate-identified-dvt-cluster-gate` | `0xa12760721a72a7199ab38059da6690b9cd4ed7b8` | proxy surface | [L193](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L193) |
| 91 | `csm-vettedgate-implementation` | `0x66adb8b3f58d3dfdf6badb595e41f19e947e5c14` | implementation | [L194](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L194) |
| 92 | `csm-csmodule` | `0xda7de2ecddfccc6c3af10108db212acbbf9ea83f` | proxy surface | [L195](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L195) |
| 93 | `csm-csmodule-implementation` | `0x63992a86f009fcc796a8369feefb68880aef4e3a` | implementation | [L196](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L196) |
| 94 | `csm-accounting` | `0x4d72bff1beac69925f8bd12526a39baab069e5da` | proxy surface | [L197](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L197) |
| 95 | `csm-accounting-implementation` | `0xe768572cc5ae5c698345c59288d871a949ea8bd3` | implementation | [L198](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L198) |
| 96 | `csm-parametersregistry` | `0x9d28ad303c90df524ba960d7a2dac56dcc31e428` | proxy surface | [L199](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L199) |
| 97 | `csm-parametersregistry-implementation` | `0x107d287f178cd54792614d7d63c47d8242240bed` | implementation | [L200](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L200) |
| 98 | `csm-feedistributor` | `0xd99cc66fec647e68294c6477b40fc7e0f6f618d0` | proxy surface | [L201](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L201) |
| 99 | `csm-feedistributor-implementation` | `0x936da7cdb7eed1084d294e23ea1d7ad72dccfe0e` | implementation | [L202](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L202) |
| 100 | `csm-verifier` | `0xfce7ab839e55de77730716d05b3553e45ab3a5ba` | direct contract | [L203](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L203) |
| 101 | `csm-feeoracle` | `0x4d4074628678bd302921c20573eea1ed38ddf7fb` | proxy surface | [L205](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L205) |
| 102 | `csm-feeoracle-implementation` | `0xece6e0cde61078f76b66ef0c338a6875e5d01f79` | implementation | [L206](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L206) |
| 103 | `csm-hashconsensus` | `0x71093eff8d8599b5fa340d665ad60fa7c80688e4` | direct contract | [L207](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L207) |
| 104 | `csm-validatorstrikes` | `0xaa328816027f2d32b9f56d190bc9fa4a5c07637f` | proxy surface | [L208](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L208) |
| 105 | `csm-validatorstrikes-implementation` | `0xd25e7c3923d2e68c325980b0e15ed20d62b2691f` | implementation | [L209](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L209) |
| 106 | `csm-ejector` | `0x610b517d380f287c239c93f8ef6ffbd567aa4ba5` | direct contract | [L210](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L210) |
| 107 | `csm-exitpenalties` | `0x06cd61045f958a209a0f8d746e103ecc625f4193` | proxy surface | [L211](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L211) |
| 108 | `csm-exitpenalties-implementation` | `0xa5b9e96e951089e629ab0834aeaf242a81394ea0` | implementation | [L212](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L212) |
| 109 | `csm-vettedgatefactory` | `0xc0f110af6ea9119037a71c84d14506a22ae43dde` | direct contract | [L214](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L214) |
| 110 | `csm-assetrecovererlib` | `0x37ada408ae3c3992953688e2ccb9ee7a3dfda902` | linked library | [L216](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L216) |
| 111 | `csm-bondcurveslib` | `0xc4511d09639e5e174506083443da230d39196323` | linked library | [L217](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L217) |
| 112 | `csm-depositqueueops` | `0xb430aa6c70a352c2aac9813ae049a210db11ab41` | linked library | [L218](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L218) |
| 113 | `csm-generalpenalty` | `0xf05545ed71c60bbba6e73b6b70b15d4f5f22c0f4` | linked library | [L219](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L219) |
| 114 | `csm-noaddresses` | `0x9d9c8799189c797f6e2da74f71adf84492ada7d3` | linked library | [L220](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L220) |
| 115 | `csm-nodeoperatorops` | `0xdd42ee5d54a1822021782f3f455bb99fbc19499a` | linked library | [L221](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L221) |
| 116 | `csm-staketracker` | `0xbb6e4db18182d45038f91b9f1195291c206fd8d2` | linked library | [L222](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L222) |
| 117 | `csm-topupqueueops` | `0xda104f5f2a18405fc7ccd6e0a7feb5b824843606` | linked library | [L223](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L223) |
| 118 | `csm-withdrawnvalidatorlib` | `0x3bf9674f062af9ba94fdae9fcdf2d0001fff0a3a` | linked library | [L224](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L224) |
| 119 | `csm-dvt-cluster-curve-setup` | `0x711985e069f4d702e0457c0dacade3d3894ce4e3` | direct contract | [L228](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L228) |
| 120 | `csm02-permissionlessgate` | `0x78e36353fe904c3685585d9f3204d4aacb3ad506` | direct contract | [L233](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L233) |
| 121 | `csm02-csmodule` | `0x792cd25e4ae3578375031fb55e048e163a804f7b` | proxy surface | [L234](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L234) |
| 122 | `csm02-csmodule-implementation` | `0xf66826cefdd4f163f1e8bfb6c0b6808744264d46` | implementation | [L235](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L235) |
| 123 | `csm02-accounting` | `0x3696ddd942a9e156f5d4728505d1b9a32dcef900` | proxy surface | [L236](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L236) |
| 124 | `csm02-accounting-implementation` | `0x1e262530c7d142b2d1c113c11778294cc662874c` | implementation | [L237](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L237) |
| 125 | `csm02-parametersregistry` | `0x5352b3d8274933c72dc774dcccd12b7301edbfd7` | proxy surface | [L238](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L238) |
| 126 | `csm02-parametersregistry-implementation` | `0x122e385434eb5dd0a2a1edf7b3b13e369c730e6e` | implementation | [L239](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L239) |
| 127 | `csm02-feedistributor` | `0x122cdedd0da630b555050976052c262ea25f8335` | proxy surface | [L240](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L240) |
| 128 | `csm02-feedistributor-implementation` | `0x4e939b8c69e53900b2330a8c68e29953118ca1c7` | implementation | [L241](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L241) |
| 129 | `csm02-verifier` | `0x69b4c32a43565e768794d41b4a265f86de61b861` | direct contract | [L242](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L242) |
| 130 | `csm02-feeoracle` | `0x0fb5ec09cc975d8e1af43063e51882798814f311` | proxy surface | [L244](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L244) |
| 131 | `csm02-feeoracle-implementation` | `0x607cbd562f83736bb258fc50b6d0ceb323471ff9` | implementation | [L245](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L245) |
| 132 | `csm02-hashconsensus` | `0xd5a965faab2d02d3cc2286a9da42d09f0f2ae210` | direct contract | [L246](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L246) |
| 133 | `csm02-validatorstrikes` | `0x89bd84481f7679732eaddf7d99d02abd8309df65` | proxy surface | [L247](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L247) |
| 134 | `csm02-validatorstrikes-implementation` | `0x855ead6778b1162bdb728e4613af852cb2eb73c4` | implementation | [L248](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L248) |
| 135 | `csm02-ejector` | `0x2ee500885870b020e84e86a09a5d26d1eeec3e5e` | direct contract | [L249](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L249) |
| 136 | `csm02-exitpenalties` | `0xa96021eff64e8fe927424c77902c56c4f17d10a5` | proxy surface | [L250](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L250) |
| 137 | `csm02-exitpenalties-implementation` | `0x5131f7f71c69b25ae320457d5543ae0a26e4a7c2` | implementation | [L251](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L251) |
| 138 | `cmv2-curatedgate-professional-operator-gate` | `0x6093efa6b5e2ff3be54d1c895c9dea932805c49f` | proxy surface | [L266](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L266) |
| 139 | `cmv2-curatedgate-professional-trusted-operator-gate` | `0x8c002c6ee10cf8adb78d1f9eb2e134fdaf8a7c1a` | proxy surface | [L267](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L267) |
| 140 | `cmv2-curatedgate-public-good-operator-gate` | `0x207798e6fd1aa7ee8a63782a64c959cd6727b78c` | proxy surface | [L268](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L268) |
| 141 | `cmv2-curatedgate-decentralization-operator-gate` | `0xef273ca4a21ba7b414ae3c9f9b443038cb133f72` | proxy surface | [L269](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L269) |
| 142 | `cmv2-curatedgate-extra-effort-operator-gate` | `0x3bbbb175f7f07954de00052b20e1c5572223f24d` | proxy surface | [L270](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L270) |
| 143 | `cmv2-curatedgate-intra-operator-dvt-cluster-gate` | `0x86a8d4e0db5938d21d98047544668fccb1a9adc8` | proxy surface | [L271](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L271) |
| 144 | `cmv2-curatedgate-intra-operator-dvt-cluster-plus-gate` | `0x773933f9db8964a17d62fb808f2ec7a2de4247cc` | proxy surface | [L272](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L272) |
| 145 | `cmv2-curatedgate-implementation` | `0x3cb948fd454ad6b20de67633f25dcbdbeaa0e849` | implementation | [L273](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L273) |
| 146 | `cmv2-curatedmodule` | `0xda5f930ce326eb5205085d66c72a4e79d60cb8c1` | proxy surface | [L274](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L274) |
| 147 | `cmv2-curatedmodule-implementation-active` | `0x02befd784c6c382a021774472563671ae23980c0` | implementation | [L276](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L276) |
| 148 | `cmv2-curatedmodule-implementation-previous` | `0x959fc67fe53c8a6c7a1aed73430aa07a36ed9337` | direct contract | [L275](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L275) |
| 149 | `cmv2-metaregistry` | `0xa64b339eebd3dc3de848298b6a140955932901d8` | proxy surface | [L277](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L277) |
| 150 | `cmv2-metaregistry-implementation` | `0x6d852907463496622bb5fe5bc55cc30c4682e10e` | implementation | [L278](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L278) |
| 151 | `cmv2-accounting` | `0x2f91e3a8c5d6593bf4f8403fcfeccd62df59f6f6` | proxy surface | [L279](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L279) |
| 152 | `cmv2-accounting-implementation` | `0xb41f5d2721906b3be4fc7ae08261266c801076c2` | implementation | [L280](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L280) |
| 153 | `cmv2-parametersregistry` | `0xffc1c5d59ceac6f6c27e701f04a70cb50474607c` | proxy surface | [L281](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L281) |
| 154 | `cmv2-parametersregistry-implementation` | `0xff419bbbc5f44d46547079922a88d691886d192a` | implementation | [L282](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L282) |
| 155 | `cmv2-feedistributor` | `0x367d23c756599c20dcc8d6943f4976e8f88d60d7` | proxy surface | [L283](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L283) |
| 156 | `cmv2-feedistributor-implementation` | `0x7c8fee1dcc95df60fc9b5be7603c28eb3af16753` | implementation | [L284](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L284) |
| 157 | `cmv2-verifier` | `0xc392f457960f1b13ebaf1aa6c065479dd507e1e3` | direct contract | [L285](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L285) |
| 158 | `cmv2-feeoracle` | `0x8eefcdbd984c30e472bcbf545783d051cb5114e5` | proxy surface | [L287](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L287) |
| 159 | `cmv2-feeoracle-implementation` | `0x16804084408b6caad10046f49ad421cba56c0b5e` | implementation | [L288](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L288) |
| 160 | `cmv2-hashconsensus` | `0x902d64c93f6595339aa46105627a085591051afb` | direct contract | [L289](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L289) |
| 161 | `cmv2-validatorstrikes` | `0xf4618370a1fbf46905b16c10817c8cfad924d6db` | proxy surface | [L290](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L290) |
| 162 | `cmv2-validatorstrikes-implementation` | `0x239ee6ab18fb06370ad53ce05097b32208fb0a30` | implementation | [L291](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L291) |
| 163 | `cmv2-ejector` | `0xe181a377a2d2bde9a83f1474bc3db7a412de091e` | direct contract | [L292](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L292) |
| 164 | `cmv2-exitpenalties` | `0x004afb7daa7dea20ebaab75c9f4892c879facce0` | proxy surface | [L293](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L293) |
| 165 | `cmv2-exitpenalties-implementation` | `0x3766abba4635ee0fc3e6a7eb3ef169fe930df9c2` | implementation | [L294](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L294) |
| 166 | `cmv2-curatedgatefactory` | `0xdde99d63b352a665d04339d4792e6852ce89d1b7` | direct contract | [L296](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L296) |
| 167 | `cmv2-curateddepositallocator-active` | `0x691e8ba3dbf3e2e33a8c5641b15d4d24f3837f37` | linked library | [L306](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L306) |
| 168 | `cmv2-curateddepositallocator-previous` | `0xa4fcd4dda0e4a847142e3592c97c77d8b9b3cf5f` | linked library | [L305](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L305) |
| 169 | `withdrawal-queue-erc721-implementation` | `0xe42c659dc09109566720ea8b2de186c2be7d94d9` | implementation | not listed; implementation read from `withdrawal-queue-erc721` |
| 170 | `dao-kernel-implementation` | `0x2b33cf282f867a7ff693a66e11b0fcc5552e4425` | implementation | not listed; implementation read from `dao-kernel` |
| 171 | `dao-aragon-voting-implementation` | `0xf165148978fa3ce74d76043f833463c340cfb704` | implementation | not listed; implementation read from `dao-aragon-voting` |
| 172 | `dao-aragon-token-manager-implementation` | `0xde3a93028f2283cc28756b3674bd657eafb992f4` | implementation | not listed; implementation read from `dao-aragon-token-manager` |
| 173 | `dao-aragon-finance-implementation` | `0x836835289a2e81b66ae5d95b7c8dbc0480dcf9da` | implementation | not listed; implementation read from `dao-aragon-finance` |
| 174 | `dao-aragon-agent-implementation` | `0x3a93c17fc82cc33420d1809dda9fb715cc89dd37` | implementation | not listed; implementation read from `dao-aragon-agent` |
| 175 | `dao-aragon-acl-implementation` | `0x9f3b9198911054b122fdb865f8a5ac516201c339` | implementation | not listed; implementation read from `dao-aragon-acl` |
| 176 | `dao-evmscriptregistry-implementation` | `0xbf1ce0bc4edaad8e576b3b55e19c4c15cf6999eb` | implementation | not listed; implementation read from `dao-evmscriptregistry` |
| 177 | `dao-aragon-pm-implementation` | `0x83a67f510ccbeb4430753950942f3c7b51ff4656` | implementation | not listed; implementation read from `dao-aragon-pm` |
| 178 | `dao-voting-repo-implementation` | `0xa8a358e9bbb9ff60d4b89cbe5b2fe88f98b51b9d` | implementation | not listed; implementation read from `dao-voting-repo`, `dao-lido-app-repo`, `dao-node-operators-registry-repo`, `dao-simple-dvt-repo` |
| 179 | `arbitrum-l1-token-gateway` | `0x0f25c1dc2a9922304f2eac71dca9b07e310e8e5a` | proxy surface | [L601](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L601) |
| 180 | `arbitrum-l1-token-gateway-implementation` | `0xc4e3ff0b5b106f88fc64c43031be8b076ee9f21c` | implementation | [L602](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L602) |
| 181 | `optimism-token-rate-pusher` | `0xd54c1c6413caac3477ac14b2a80d5398e3c32ffe` | direct contract | [L617](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L617) |
| 182 | `optimism-l1-tokens-bridge` | `0x76943c0d61395d8f2edf9060e1533529cae05de6` | proxy surface | [L618](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L618) |
| 183 | `optimism-l1-tokens-bridge-implementation` | `0x168cfea1ad879d7032b3936ef3b0e90790b6b6d4` | implementation | [L619](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L619) |
| 184 | `base-l1-token-bridge` | `0x9de443adc5a411e83f1878ef24c3f52c61571e72` | proxy surface | [L637](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L637) |
| 185 | `base-l1-token-bridge-implementation` | `0x313819736457910ac1dd21a712a37f3d7595645a` | implementation | [L638](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L638) |
| 186 | `unichain-token-rate-pusher` | `0x3f9600439ad97fc6f55c2ac7c118f8fd0595eb74` | direct contract | [L717](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L717) |
| 187 | `unichain-l1-tokens-bridge` | `0x755610f5be536ad7afbaa7c10f3e938ea3aa1877` | proxy surface | [L718](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L718) |
| 188 | `unichain-l1-tokens-bridge-implementation` | `0x6078232c54d956c901620fa4590e0f7e37c2b82f` | implementation | [L719](https://github.com/lidofinance/docs/blob/69250e35511deb5c552ffe35654f2189e757890a/docs/deployed-contracts/index.md#L719) |
| 189 | `nor-min-first-allocation-strategy` | `0x7e70de6d1877b3711b2beda7ba00013c7142d993` | linked library | not listed; library linked by `nor-node-operators-registry-implementation` |

## Open points

- Do not merge. A second reviewer must approve (CONTRIBUTING.md section 3), including the MixBytes diff-scope point
  above.
- The website does not show a per-protocol block yet: showing Lido at 26,606,129 while the other protocols show
  26,392,435 is out of scope here.
- The veersec copies (`status-maps.pin.json`, the registry pins and the veersec copy of `verify-function-catalog.mjs`)
  need a follow-up in ProofOfAudits/veersec, together with the generator change for the per-catalog block.
- Gap finding (`poa-gap-finder`) was skipped: no Exa API key was available in this run, so there is no cost to report.
- The new Curated Verifier `0x8c9C...feb033` and the CMv2 to CMv2 Consolidation Migrator from the newer docs need their
  own new-contract reports.
- A fresh run of `build_lido_bindings.py` and `build_commit_leads.py` on `main` data does not reproduce `main`'s
  committed supplements (see "Supplements"). That predates this change and needs its own review.
