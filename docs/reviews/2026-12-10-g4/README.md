# Review 2026-12-10, group g4: status corrections (work in progress)

Brief: owner-approved rules of 2026-12-09 (rule 1 diff-only reviews, rule 2 descent for earlier version, rule 3 scope
section only, rule 4 direct imports, rule 5 fix-review commits, rule 6 library diff audits).

Protocols: resolv llamapay swell pooltogetherv5 sablierlockup uma-oov3 angletransmuter entrypoint-v08 uniswapx-v2
pyth-core-evm stargate-v2 superformv1 usdt0 layerzero-v2 circle-cctp-v2 seaport-v16 polygon-pos-bridge
zerox-exchange-proxy silo.

## Resume note

- Branch `review/2026-12-10-g4`, based on main 77e4765 (release 83fc5fa0).
- Step 1 done: site export of main (veersec main 724497b8) for the 19 protocols, all credit-giving reports (68)
  downloaded and text-extracted. Next: per-protocol review of scope sections and bindings.
- 2026-12-10 checkpoint 3: done llamapay, sablierlockup, uma-oov3, entrypoint-v08, uniswapx-v2, angletransmuter,
  pyth-core-evm (no change), seaport-v16. Tools in tools/ (apply.py from a clean main; rule2_pass runs the rule-2 descent
  check on every earlier-version credit). Next: swell, resolv, pooltogetherv5, usdt0, layerzero-v2, cctp, stargate, polygon, zerox, superform, silo.
