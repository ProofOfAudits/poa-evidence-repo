## Protocol
`#<n> <Name>` — branch `protocol/<n>-<id>`

## Handoff checklist (builder fills this in; Kiro finalizes)
- [ ] Official deployment list used (URL + commit/date): 
- [ ] Every address on it is included, or listed in STATUS.md as left out with a reason
- [ ] Build is in `data/catalog/` + `data/supplements/` (not only `data/drafts/`), and in `catalog/index.json`
- [ ] Every callable function has one of the four statuses, **0 unchecked**
- [ ] `npm run manifest`, `npm run check`, `npm run verify` pass
- [ ] Functions / contracts / status counts: 

When every box is ticked: mark the PR **Ready for review**, add the label `ready-for-kiro`, and comment `READY FOR KIRO`. Do not merge.
