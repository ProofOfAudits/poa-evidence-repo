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
- 2026-12-10 checkpoint 2: tools in `tools/` (apply.py applies all corrections from a clean main; g4lib.py helpers;
  rule2.py descent check of every earlier-version credit). Done so far: llamapay, sablierlockup. Next: the rest in
  apply.py PROTOCOLS order.
