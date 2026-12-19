# Usual USD0 on Ethereum

The follow-up adds 25 source-matched live implementation contracts selected by proxies in the [official Ethereum deployment list](https://tech.usual.money/smart-contracts/contract-deployments). The current build has 62 contract entries and 919 ABI callable entries, including 503 additions. The 416 prior entries retain their classifications, and the previous build and original pinned capture remain available.

PublicNode and Blast agreed on 238 reads at Ethereum block 26,667,312, including 87 runtime reads and 40 implementation routes. The 25 new implementation addresses are cataloged directly. Their proxy shells remain outside the source-verified catalog. The paired route receipt records each proxy address, runtime hash and current implementation.

New sources include sUSD0, rt-bUSD0, USD0a, EUR0, sEUR0, ETH0, UsualX Lockup, YieldModule, and revenue distribution, collateral, registry and swapper implementations. External oracle feeds and treasury wrappers remain outside the release. The missing proxy source gates still apply to the 25 paired routes.

The October Hexens assessment names pull request 61 and gives a separate remediation commit. The deployed defining code therefore remains unconfirmed for the named sUSD0 sources. The November Hexens report prints USD0x-protocol and the assessed SHA `c1cc5c7b98ba7aff876467cb112cc4af5e8d1918`. Its repository hyperlink instead points to susd0-protocol. Neither repository exposes the reviewed revision. The report's USD0a scope is limited to the official registry's USD0a contract identities. The October review's sUSD0 revenue module and the Cantina distribution scope are also restricted to their respective builds. The version-scope patch records the checker rules used for same-named sources and inherited OpenZeppelin proxy declarations.

| Audit status | Rows passing |
| --- | ---: |
| Same code | 0 |
| Earlier version | 20 |
| Code not confirmed | 183 |
| No report found | 716 |

Independent Codex review confirmed the paired runtime and routing evidence, ABI selectors, preserved classifications and report scope. All four status checks passed with zero failures and zero unavailable rows.
