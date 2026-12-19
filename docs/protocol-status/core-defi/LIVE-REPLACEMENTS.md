# Vesper live replacements and stake.link adapter source verification

This update adds five implementation addresses and two stake.link proxy addresses to the catalog. The three Vesper implementations already serve six cataloged proxies. The five-protocol inventory grows from 3,981 to 4,132 callable entries. [Function inventory](functions.csv)

| Addition | Same code | Earlier version | Code not confirmed | No report found yet | Callable entries |
| --- | ---: | ---: | ---: | ---: | ---: |
| Vesper MorphoVaultV1_1, MorphoVaultV2, and StakeDao | 0 | 6 | 105 | 6 | 117 |
| stake.link Coinbase and Frax LSD Index adapters and proxies | 0 | 14 | 0 | 20 | 34 |
| **Added** | **0** | **20** | **105** | **26** | **151** |
| **Current five-protocol inventory** | **155** | **1,045** | **1,869** | **1,063** | **4,132** |

## Vesper snapshot

Vesper now uses Ethereum block 26,662,789. dRPC and Tenderly agreed on 127 reads, including all six changed routes and the three new runtime hashes. Sourcify matches all three replacements exactly. The prior build remains available at block 26,392,435 and records the earlier routes. The earlier implementations still appear as independently callable code addresses. [Pinned capture](../../../data/catalog/pinned-state-vesper-vausdc-2026-12-19.json) · [Prior and current routes](vesper-vausdc-follow-on-live.json) · [Capture and catalog builder patch](vesper-snapshot-builder.patch)

| Implementation | Address | Proxy routes | Callable entries |
| --- | --- | ---: | ---: |
| MorphoVaultV1_1 | `0xd8ae07567afb1589d3a69e128ae011c06ff739bf` | 2 | 32 |
| MorphoVaultV2 | `0x47bcee0607a1293bd54bf49bc005723d12efb6ae` | 2 | 32 |
| StakeDao | `0xd6c429ad5375ad246659d71b137fa0dd1765574f` | 2 | 53 |

The catalog includes 116 compiler-derived function selectors and the StakeDao `receive()` entry. The six inherited OpenZeppelin UUPS entries differ from the Phase 2 reviewed source. Sherlock names Strategy.sol, ERC4626Vault.sol, CurveBase.sol, and StakeDao.sol on page 3. The reviewed revision is unavailable for comparison. The checked reports do not establish scope for MorphoVaultBase.sol, which defines six of the callable entries. [Sherlock report](https://raw.githubusercontent.com/vesperfi/doc/f05ea7605f295ed179a2ff12b04f2f7d159eeba8/audit/v6/2026_10_24_Final_Vesper_Collaborative_Audit_Report_1792878009.pdf) · [OpenZeppelin release report](https://github.com/OpenZeppelin/openzeppelin-contracts/blob/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits/2023-10-v5.0.pdf)

## stake.link adapters

The checksum-pinned Solidity 0.8.15 compiler rebuilt CoinbaseLSDIndexAdapter at `0x70f3b8724ea96d89532089e3578aa2a31bc78c4c` and FraxLSDIndexAdapter at `0x21bb83f84d06ad561c7d35872b0dd5aa2f3c131b` from public stake.link revision `621f316`. Each 5,413-byte runtime matches through its metadata. Each of the five compiler-declared 32-byte self-address references equals the actual implementation address. Sourcify matches both proxy deployments exactly. Both providers agreed on 160 calls in the expanded pinned capture and reproduced both adapters and their proxy routes at block 26,662,789. [Rebuild and source lookup receipt](remaining-implementation-verification.json) · [Pinned capture](../../../data/catalog/pinned-state-stakedotlink-link-2026-12-17.json) · [Official deployment revision](https://github.com/stakedotlink/contracts/commit/621f316696ee3ccc89e6812a0a4656e923f1ba69)

Cyfrin reviewed the liquidSDIndex folder at `7084a32`. Git records the inherited adapter base file's rename at `125a184`. The normalized defining file differs in eight statements. The two derived adapters first appear at `4d85b16`, after the reviewed revision. The checked reports do not establish scope for their own definitions or the OpenZeppelin 4.x definitions they use. [Cyfrin report](https://raw.githubusercontent.com/stakedotlink/contracts/fea9c3db03524dd1777db1ef9ec6e0e718058a8d/audits/%5B2023-03-07%5D%20Cyfrin%20-%20LSD%20Index%20Pool%20Report.pdf) · [Base file rename](https://github.com/stakedotlink/contracts/commit/125a184923028fd52ccade75ab3ef3eaafceb9c6)

## Four CIAN sources still open

The providers reproduced the census runtime hashes and confirmed all four proxy routes. Sourcify verified the proxies. No matching implementation source surfaced in the registry lookups, public repository searches, or verified sibling sources tested. The receipt preserves the addresses, runtime hashes and metadata CIDs. These four implementation addresses remain outside the callable inventory. [Official address list](https://docs.cian.app/yieldlayer/for-builders-developer-documentation/yield-layer-contracts.md) · [Source search receipt](remaining-implementation-verification.json)

At block 26,664,259, dRPC and Tenderly reproduced all four proxy routes and runtime hashes. Sourcify’s cross-chain lookup and Blockscout’s runtime and creation-bytecode searches returned no matching source. The deployer’s 431 creation transactions in the scan window contain each metadata suffix only at its original deployment. CIAN developer support received a request for shareable Solidity build inputs for all four addresses. [Follow-up verification receipt](cian-source-follow-up.json)

| Listed product | Implementation |
| --- | --- |
| Yield Layer FBTC StrategyAAVEV3 | `0x93d3d4c4549346738223a329194394dac81aca62` |
| Yield Layer FBTC Vault | `0x616a41f3631738e5d868653cd7d569ae830cf942` |
| Yield Layer uniBTC StrategyPendle | `0x2f215028f80d4e070b8b2b12528ac6887d62a4c8` |
| Yield Layer ezETH StrategyAAVEV3 | `0xa657da7ccfcc97b572b67c4c01c88e79cd93f7a5` |

## Validation

All four status checkers passed. The previous 3,981 exported rows match in full. The release verifier passed for 100 builds and 104,184 callable entries, and rejected a test capture containing a Vesper runtime request at the wrong block. Independent Codex review confirmed the scope mappings and both stake.link runtime rebuilds. [Function inventory](functions.csv)
