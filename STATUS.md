# Tokemak Autopilot evidence draft

Ethereum block 26,392,435. The checkpoint includes the deployed registry, vault and destination routes, the later proxy administrator inventory, and the defining source for discovered callable functions.

The linked-library follow-up reproduces three previously unavailable executable bodies from their callers' compiler inputs and maps 14 callable functions. The standalone addresses still lack the required source-registry confirmation. Four proxy administrators and other versions only have partial registry verification. Reviewed source remains unavailable for several cited phases, including the Hexens SwapRouter review.

The JSON records evidence observations for review. The protocol has no published catalog entry and the four protocol status gates have not passed.

## Vault dependency follow-up

The pinned vault and registry reads identify additional strategy, rewarder, and factory contracts. Four strategy clone routes resolve to three verified implementations. Repeated calls to the two vaults whose strategy pointer is the burn address agree on that pointer, and two providers confirm it has no deployed code.

There are 675 callable entries across the 22 dependency version records. Of these, 441 have both approved source-registry provenance and a matching executable rebuild. Fourteen entries have a reviewed defining-source match. Several factory candidates still fail the runtime rebuild even after retrying the source settings. Other entries still require scope attribution, and the earlier standalone-library registry gaps remain open.

## Factory bytecode reconciliation

Two factories that had appeared to differ now reproduce their pinned runtime. The independent compiler output agrees with the Sourcify recompilation outside the documented relocations. Applying only the validated immutable and CBOR metadata ranges, including metadata embedded in factory-produced bytecode, reproduces the runtime returned by both Ethereum providers.

This resolves the runtime and source provenance for 29 callable entries. Four inherited entries, accessController and getSystemRegistry on each factory, match reviewed defining source. The other 25 still need final audit-scope evidence. Three other factory builds now reproduce the pinned executable after the compiler metadata digests and immutable values are accounted for. These 45 entries still have only partial Blockscout source verification.

The standalone AutopoolFactory now has a documented earlier audit observation for 12 callable entries. GitHub records both path renames from LMPVaultFactory.sol to AutopoolFactory.sol and confirms that the original Halborn-reviewed commit is an ancestor of the change. Halborn's preliminary report covers that earlier file under its page 21 source-folder scope. The deployed defining source differs at that reviewed revision. The final status still depends on completing the applicable later audit comparisons.

## Catalog size check (2026-12-09): build paused for a representation decision

No catalog has been built yet. The size check says a per-address catalog would pass 10,000 callables, so the build is paused until someone chooses how identical-code instances are represented.

Official list: Auto Finance (formerly Tokemak) docs, "Contract Addresses", Eth Mainnet tab, https://docs.auto.finance/developer-docs/contracts-overview/contract-addresses.md (read 2026-12-09, sha256 29963225…53dec6). The tab lists 157 addresses. 101 of them are not in the draft yet: calculator templates, calculators, oracles, swappers and misc.

Factory instances at block 26,392,435:
- Destination vaults: 177 addresses in the on-chain DestinationVaultRegistry. The docs list 28 of them. All are EIP-1167 clones of 31 implementations.
- Autopools: 11 EIP-1167 clones of 5 implementations.
- Stats calculators: 52 on the docs list. The sampled ones are EIP-1167 clones of the 22 calculator templates.

Estimated callables:
- Per-clone entries (as silo, 20,994, and superformv1, 15,234, do): about 18,500. That is 3,888 shared implementation, library and dependency callables, 11,593 for the destination clones, 836 for the autopool clones, and about 2,250 for the calculators and templates.
- Instance-class entries (one sample per implementation, with the clones in an instance enumeration, as morpho, balancer, maple and compound do): about 4,800 to 5,000.
- Per-clone entries limited to the 28 destinations on the docs list, with the other 149 registry destinations in notIncluded: about 8,000.

Open: the representation choice, then the whole pipeline from step 1 (config, collection, state capture, build, audit statuses).

## Build session 2026-12-09 (instance classes, option B): progress and resume point

Decision (Kiro): instance classes. One sample contract per implementation; every docs and registry address is an instance of its class, with its runtime read on two providers.

Done so far (read-only; files in `docs/protocol-status/tokemak/`):
- `inventory/docs-eth.json`: the 157 unique addresses of the docs Eth Mainnet tab (page sha256 29963225…53dec6, unchanged since the size check).
- `inventory/inventory.json`: 311 unique addresses = 157 docs + 177 DestinationVaultRegistry.listVaults() + 11 AutopoolRegistry.listVaults() at block 26,392,435, read on mainnet.gateway.tenderly.co and rpc.mevblocker.io (identical answers). 233 are EIP-1167 clones (52 targets), 7 are EIP-1967 proxies (the autoUSD, autoDOLA, siloUSD, anchrgUSD and three registry-only autopools), 71 have their own code. drpc refuses batches above 3 and rate-limits, so the reads use Tenderly plus MEV Blocker.
- `inventory/sourcify.json`: Sourcify status of every class address and linked library. `inventory/blockscout-missing-sourcify.txt`: Blockscout status of the ones Sourcify does not have.
- `inventory/deps.json`: SystemRegistry getters, autopool rewarder/strategy/factory, proxy admin slots. The registry's current systemSecurity() (0xe57a2ec5…) and swapRouter() (SwapRouterV2 0x955b5adc…) differ from the docs entries (0x027a3359…, 0x62015231…); both are included.
- `inventory/dvdeps.json`: rewarder(), getStats() and extension() of each of the 177 destinations. 177 rewarders (own code, two runtime sizes), 36 stats calculators (clones of calculator templates and 6 own-code contracts), extension() is zero for all.

Not verifiable without a source submission (Sourcify 404; Blockscout partial or none), so they go in notIncluded: the SiloMainnetDestinationVault implementation 0x679d6fa2… (5 registry clones), rewarders 0xe041b3b1…, 0xf590865e…, 0xc707ea01…, 0xfec9c1d4…, UpgradeableAutopoolFactory 0x90f74abb…, 0x866cf49b…, 0x2567c995…, the four ProxyAdmins, three autopool proxies (0x408b6a3e…, 0x52f0d57f…, 0xc7d7f434…; their implementations are included), and 23 linked libraries (one, DestinationVaultExtension 0x00de12a6…, has a full Blockscout verification and can be included).

Pipeline state (resume here):
- `scripts/catalog-sources/tokemak.json`: generated by `docs/protocol-status/tokemak/tools/gen-config.py`, then `exclude-unlinked.py` and `fix-links.py`. The shared builder requires every linked library a callable reaches to be a configured, verified contract. 14 contracts reach a library without verified source, so they are left out (notIncluded, with the library named). These are the four AutopoolETH proxy implementations (so the seven TransparentUpgradeableProxy autopools are left out too), four destination templates (15 clones), UpgradeableAutopoolFactory 0x2b2ca9b7…, and five library versions. 20 libraries that only those contracts linked are left out as well. Result: 146 contracts.
- prepare, compile, capture (1,006 reads, Tenderly plus MEV Blocker, all agree) and build pass: 3,220 callables, 7,527 nodes.
- Clone instances: done. `pinned-state-tokemak-2026-12-09-clones.json` holds `eth_getCode` of 248 clones on two providers. `tools/add-clone-instances.mjs` records 224 of them as `eip1167Instances` of 51 template classes. The other 24 are clones of templates left out (notIncluded). `scripts/verify-function-catalog.mjs` now checks every clone instance: two-provider read, canonical EIP-1167 runtime naming the class, recorded hash, and no clone listed twice. `tokemak` is added to the verifier id list.
- Catalog in `data/catalog`: `tokemak-9e8f346edf39677f.json` (146 contracts, 3,220 callables). `npm run manifest`, `npm run check` and `npm run verify` pass.
- Audit statuses: `data/supplements/full-version-tokemak.v1.json` (113 bindings, 46 earlier-version rulings) and `-audit-search.v1.json` (47 searches) are written by `tools/gen-supplements.py` from `inventory/compare.json`. Expected per callable: 953 Audited, same code (948 identical plus 5 import-only); 1,589 Audited earlier version; 17 Audit found, code not confirmed; 661 No report found yet.
- Next: site check (`explorerSummaries`, not-checked must be 0), then the PR comment and label.
