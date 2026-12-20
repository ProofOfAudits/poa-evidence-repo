# Yearn ySwaps on Ethereum

The deployment table in the MixBytes report identifies two unique Ethereum addresses. The TradeFactory at `0x7baf843e06095f68f4990ca50161c2c4e4e01ec6` has 31 callable rows. The MultiCallOptimizedSwapper at `0x711d1d8e8b2b468c92c202127a2bbfefc14bf105` has 14. Both pinned runtimes agreed across two Ethereum providers and have Sourcify source matches.

[MixBytes deployment table](https://raw.githubusercontent.com/yearn/yearn-security/5926ebdd9a441a47d334ba31a43f0b3565931144/audits/20220409_Mixbytes_Yearn_Yswaps/Mixbytes_-_Yearn_Yswaps_Security_Audit_Report.pdf#page=10) · [Pinned runtime evidence](../../../data/catalog/pinned-state-yearn-yswaps-2026-12-19.json)

## Audit scope

MixBytes’ initial file scope on pages 7 and 8 links revision `ecc0b5147992b34c315e08af170ceb4a5fe071ee`. The deployed-code table on page 10 links the listed files to `a1b210e78f6e7936ca0d7d79d512800b794fff2a` and identifies those deployments as verified code that matches the audited scope. Comparing each defining file to its cited revision supports **Audited, same code** for 38 callable rows. The final-revision attribution is limited to the source files linked from the deployed-code table.

The other seven callable rows inherit AccessControl from OpenZeppelin v4.3.2. The examined Certora report covers an AccessControl revision with the same normalized statements as v4.4.0 and four differences from the deployed v4.3.2 source. The seven rows have **No report found yet** for the deployed defining version.

[MixBytes report and scoped comparisons](../../../data/supplements/full-version-yearn-yswaps.v1.json) · [Inherited library audit search](../../../data/supplements/full-version-yearn-yswaps-audit-search.v1.json)
