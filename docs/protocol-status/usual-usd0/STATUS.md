# Usual USD0 on Ethereum

The catalog covers the 25 previously pending proxy shells as instances of a Sourcify-verified TransparentUpgradeableProxy class. It retains 62 distinct contract entries and 919 ABI callable entries. The new members share the sample’s fallback entry and each names its own source-verified implementation.

PublicNode and Blast agreed on 240 reads at Ethereum block 26,667,429. For all 26 class members, including the sample, each 1,129-byte deployed runtime matches the sample including metadata, with differences confined to its compiler-declared 32-byte admin immutable. The sixteen-byte start offset and member code are pinned with the implementation reads. The verifier recomputes the masked comparison when the pinned member bytecode is available. All 919 callable classifications and the prior builds and captures remain intact.

The class covers the additional published proxy addresses for sUSD0, rt-bUSD0, USD0a, EUR0, sEUR0, ETH0, UsualX Lockup and their registered dependencies. The [official Ethereum deployment list](https://tech.usual.money/smart-contracts/contract-deployments) identifies the proxy addresses. External oracle feeds and treasury wrappers remain outside the release.

The October Hexens assessment names pull request 61 and gives a separate remediation commit. The deployed defining code therefore remains unconfirmed for the named sUSD0 sources. The November Hexens report prints USD0x-protocol and the assessed SHA `c1cc5c7b98ba7aff876467cb112cc4af5e8d1918`. Its repository hyperlink instead points to susd0-protocol. Neither repository exposes the reviewed revision. The report's USD0a scope is limited to the official registry's USD0a contract identities. The October review's sUSD0 revenue module and the Cantina distribution scope are also restricted to their respective builds. The version-scope patch records the checker rules used for same-named sources and inherited OpenZeppelin proxy declarations.

| Audit status | Rows passing |
| --- | ---: |
| Same code | 0 |
| Earlier version | 20 |
| Code not confirmed | 183 |
| No report found | 716 |

Independent Codex review confirmed the paired runtime and routing evidence, ABI selectors, preserved classifications and report scope in the prior follow-up. Independent Codex review confirmed the proxy class and its 26 distinct implementation routes. All four status checks passed with zero failures and zero unavailable rows.
