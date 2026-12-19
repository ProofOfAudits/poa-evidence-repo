# Ethereum incident review

[Open the incident queue](incidents.csv) · [First deployment review](../101-hedgey-claims/STATUS.md)

The 19 December 2026 snapshot of [DefiLlama Hacks](https://api.llama.fi/hacks) contained 575 records listing Ethereum, including multichain losses. The 520 distinct names include aliases and product versions. Each row describes a reported incident. Amounts cover all chains in the record, before any separate recovery accounting. Empty amounts are unknown.

* One Hedgey incident has a deployment review in draft.
* 348 remaining Solidity records are prioritized for contract review by reported loss. This first pass sets aside key compromise, frontend and infrastructure, social engineering and rug pulls.
* 226 other rows still require classification. These include unknown languages, other languages, and incidents that may have affected a protocol without involving a defect in its contracts.

The 109 [Rekt](https://rekt.news/leaderboard) article links are research leads. A match requires a date within two days and a single matching title or tag after normalizing punctuation, with aliases for Euler V1, Compound V2, KyberSwap Elastic, Yearn Finance and Balancer V2. Confirm the chain and affected product against the article and primary evidence. A leaderboard label alone cannot establish audit coverage.

For each incident, identify the affected mainnet deployment and event date, check for existing catalog addresses, and find the official registry and verified sources. Separate the pre-incident version from replacements. Record report scope, exclusions, dates, original and follow-up commits, and file comparisons before assigning a function status. All candidate rows stay outside the release until independently verified.
