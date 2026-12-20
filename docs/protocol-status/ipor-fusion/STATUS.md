# IPOR Fusion on Ethereum

The inventory reconciles the [IPOR address registry](https://github.com/IPOR-Labs/ipor-abi/blob/HEAD/mainnet/addresses.json), [factory documentation](https://ipor.io/docs/build-on-fusion/developer-guide/addresses), and [vault API](https://api.ipor.io/v2/fusion/vaults) at Ethereum block **26,392,435**. [Deployment inventory](inventory.json)

- Of 604 addresses, 465 had runtime. The catalog represents 439 live registry addresses and 17 additional source and routing dependencies.
- The catalog contains 282 source-backed code entries, 31 deployed instances matched outside compiler-declared immutable ranges, and 143 canonical clones represented by their template functions.
- The inventory records 139 addresses with no runtime and 26 external vault assets. It retains each asset's registry references, including the external Vyper crvUSD token.
- Tenderly and Blast agreed on 1,143 pinned reads. The catalog derives 3,269 callable entries from verified builds. Each callable has a defining source node.
- The published BlockSec, Protofire and Three Sigma assessments provide first-party scope evidence. Library releases are evaluated against the report's stated version and source repository.
