# Pine Protocol verified Ethereum deployments

The Functions Explorer release covers 32 independently pinned compiler-backed contracts and 129 canonical minimal proxies with verified implementations. The manifest verifies 4,226 callable rows. The proxy shells and application implementations are separate records where their verified ABIs differ. Library routes recorded on the catalog follow the resolved calls from the verified compiler graph.

| Audit status | Rows |
| --- | ---: |
| Audited, same code | 18 |
| Audited earlier version, code changed | 0 |
| Audit found, code not confirmed | 3,101 |
| No report found yet | 1,107 |

Nassec reports an initial V1 source revision `2b708dae0cf03990b9b31f7893bd3eba8cfb2ad8` and a three-file scope. Two named defining contracts appear in this verified release. The reviewed repository is unavailable, so its 115 callable rows carry the code-unconfirmed status. Quantstamp’s final V2 report prints `fea59e1`, `f7c110c`, and `9b7f7cf` and publishes whole-file SHA-256 values. Eighteen rows have defining source matches from the checksum evidence. For the other 2,986 scoped rows, the evidence does not establish the function’s code against all applicable reviewed revisions. The separate V3 control plane and pool source paths do not receive credit from the V2 report. Nassec is added to the firm registry. Quantstamp was already registered.

The [Pine registry](https://github.com/pinedefi/pine-v3-contracts-deployment/blob/8936339db781af642655d02e4e338e76c8185809/README.md) lists control plane `0x9c2780f9e427e29ba77edc34c3f42e0865c3fbdf`, router `0x19c56cb20e6e9598fc4d22318436f34981e481f9`, rollover router `0xa5835db17e67c8d55c472bb1b1711ccf4d91bcd6`, and lending pool template `0x90dfb72736481bbacc7938d2d3673590b92647ae`. The router and template are included. The control plane lacks compiler verification, and the rollover router currently points to an implementation without exact source and ABI. The [PINE token registry](https://docs.pine.loans/faqs/usdpine-governance) identifies the separately indexed governance token and its verified implementation.

[Draft #108](https://github.com/ProofOfAudits/poa-evidence-repo/pull/108) holds the independently read runtime evidence for the 182 pool deployments on the current ERC-721 beacon route, 13 minimal proxies with unverified implementations, and three verified SFT implementation routes whose proxy shells lack verified compiler source. The SFT implementation is included as a separate contract in this release. The draft also records the other unresolved direct and proxy addresses.

[Scoped audit evidence](../../../data/supplements/full-version-pine-ethereum.v1.json) · [Reviewed file fingerprints](../../../data/supplements/pine-ethereum-reviewed-fingerprints.v1.json) · [Pinned Ethereum reads](../../../data/catalog/pinned-state-pine-ethereum-2026-12-21.json)
