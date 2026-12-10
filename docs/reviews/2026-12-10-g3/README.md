# Review 2026-12-10, group g3: status corrections (work in progress)

Protocols: compoundv2 aavev2 origin reserve defisaver mellow veda lagoon wbeth falcon re upshift theo aavev4
fxprotocol frankencoin inversefirm infinifi. Base: main 77e4765 (release 83fc5fa0). Website code: veersec main 724497b8.

## Resume note

- Workspace: /projects/sandbox/work/review-g3 (ev = this repo on branch review/2026-12-10-g3, web = veersec worktree).
- Baseline export of the site status for the group: `tools/export.vitest.ts` (throwaway vitest, copied into
  `web/.../src/` only while it runs).
- Steps done: see the progress list below. Steps open: everything not ticked.

## Progress

- [x] Baseline status export of main (site code), all 18 protocols.
- [x] Reports downloaded (187 by recorded sha256; OpenZeppelin HTML pages re-rendered: 8 sha256 mismatches;
      Hacken 2 and docsend 9 answer 403).
- [ ] Scope classification (full / diff-only) of every report.
- [ ] Rule checks per binding and credit ruling.
- [ ] Corrections, site check, per-function diff CSV.
