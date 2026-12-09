# #60 Silo V3 (id `silo`): status

Ethereum mainnet block 26,392,435. Work in progress; not ready for merge.

The root `STATUS.md` on `main` contains unresolved merge markers from other protocols and is left untouched. This file is the Silo status.

## Done so far

- Branch `protocol/60-silo` merged with `origin/main` (root `STATUS.md` and `release.json` taken from `main`; `release.json` is regenerated with `npm run manifest` before hand-off).
- Market inventory read on two providers (drpc, mevblocker) at the pinned block: SiloFactory `0x1dab4a31…` `getNextSiloId()` = 3054, `idToSiloConfig(3001..3053)` = 53 SiloConfig contracts, 106 silos.

## Open

- Catalog build, audit supplements and site check are in progress.
