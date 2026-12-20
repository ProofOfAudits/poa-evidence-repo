# Nomad on Ethereum

Nomad's official Ethereum core and bridge registry lists 26 unique addresses. At Ethereum block 26,392,435, the verified beacon routes pointed to six active implementations outside that registry list. Two providers agreed on the runtimes for all 32 catalog contracts, and on the implementation read from each of the six beacons. The catalog preserves the ten distinct proxy addresses and their embedded beacon words. The five replica proxies share the same active implementation address.

[Official deployment registry](https://github.com/nomad-xyz/config/blob/95881d0ed973e353a408abd141349c40ad39194d/production.json) · [Pinned deployment evidence](../../../drafts/131-nomad-ethereum/Ethereum-deployment-evidence.json)

## Quantstamp scope

The June 9 report names monorepo revision `17f055736e36a4b5b98ea767067b33305f985a8a` and auditors Souhail Mssassi, Andy Lin and Alejandro Padilla Gaeta on page 1. The reviewed-file appendix beginning on page 17 provides a SHA-256 checksum for each cited source path. The official Quantstamp certificate and the June 6 report copy name the same revision and agree on all 19 source checksums used by this catalog build. They record the same review.

The 329 catalog rows use the project’s four audit statuses. Fifty rows have defining statements that match reviewed files whose checksums were reproduced. Ten rows have defining statements that differ from reviewed files whose checksums were reproduced. On 242 rows the report names the defining file, and both the deployed file and the published Git file differ from the appendix checksum. Their reviewed bytes remain unresolved. The 27 other rows come from inherited OpenZeppelin defining files with no located report establishing their file scope.

The compiler maps all 318 callable interfaces across the 24 distinct runtimes to defining sources. The deployed-address catalog contains 329 rows because some addresses share a runtime. All four status checks passed and an independent review reproduced the 45 pinned reads and sampled the published audit evidence.

[Quantstamp report](https://raw.githubusercontent.com/nomad-xyz/docs/9df8b2b54514ba688f404f20adfa7ab460d7c2b5/docs/public/Nomad-Audit.pdf) · [Quantstamp certificate](https://certificate.quantstamp.com/full/nomad.pdf) · [Defining source comparison](../../../drafts/131-nomad-ethereum/Quantstamp-reviewed-source-comparison.json)
