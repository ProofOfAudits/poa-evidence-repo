# Review 2026-12-10, group g1: status corrections

Protocols: aave uniswap compound morpho lido safe pendle sky euler eigenlayer ethena spark rocketpool balancer etherfi
liquityv2 fluid gearbox. Base: main 77e4765 (release 83fc5fa0). Rules: owner-approved rules 1-6 of 2026-12-09.

## Resume note (in progress)

- Baseline site export of main done (veersec main 724497b8, `buildStatusMap` / `explorerSummaries`).
- Report scope classification written: `work/report-scope-classification.json` (diff-only reports, per-file diff lists for
  OZ 5.0/5.1/4.9/5.3, reports with no scope list, undecided). 330 report documents downloaded and hashed (8 sha256
  mismatches: 5 OpenZeppelin HTML pages re-rendered, 2 gzip-served ConsenSys pages that match after gunzip, 1 Spark ALM PDF).
- Next: rule 2 descent checks (blobless clones of 85 repos), rule 4 (Safe 1.4.0 'with all imports'), apply rulings.
- No data changes yet.
