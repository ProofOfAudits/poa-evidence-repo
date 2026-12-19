# Next five StakeWise vaults

Five Ethereum vaults have been added to the catalog with pinned proxy routing and function-level evidence. The selection covers public ETH vaults with and without an ERC-20 share token, private vaults with the same two models, and the named FoxVault. Each candidate has a verified proxy runtime and a distinct implementation with an exact Sourcify match and no unresolved compiler library links.

| Vault | Ethereum proxy | Implementation ABI entries |
| --- | --- | ---: |
| EthVault | [`0x9dbd6adc62501498fde816004e790d253b5ac188`](https://eth.blockscout.com/address/0x9dbd6adc62501498fde816004e790d253b5ac188) | 44 |
| EthErc20Vault | [`0xea6db44b0d7e20f72f2b4b3deaaa9e710e718bd9`](https://eth.blockscout.com/address/0xea6db44b0d7e20f72f2b4b3deaaa9e710e718bd9) | 56 |
| EthPrivVault | [`0x91804d6d10f2bd4e03338f40dee01cf294085cd1`](https://eth.blockscout.com/address/0x91804d6d10f2bd4e03338f40dee01cf294085cd1) | 48 |
| EthPrivErc20Vault | [`0xdd7de0cbb422ae28ee3a519f1add9eed32fc2273`](https://eth.blockscout.com/address/0xdd7de0cbb422ae28ee3a519f1add9eed32fc2273) | 59 |
| EthFoxVault | [`0x4fef9d741011476750a243ac70b9789a63dd47df`](https://eth.blockscout.com/address/0x4fef9d741011476750a243ac70b9789a63dd47df) | 44 |

dRPC and MEV Blocker agreed on registry membership, proxy runtime, EIP-1967 implementation slots and implementation code at blocks 26,392,435 and 26,649,373. All five proxies share the same runtime hash as the exact Sourcify match for FoxVault's ERC1967Proxy. All five implementation runtimes rebuilt with the checksum-pinned compiler and matched outside compiler-reported immutable ranges. [Read and rebuild evidence](next-five-evidence.json) · [Implementation ABI signatures](implementation-abi.csv)

The four standard vault files differ from the June 2024 Sigma Prime revision `919b273`. Page 4 defines the initial revision and excludes third-party dependencies. Page 20 lists all contracts for the general-comments finding. The deployed FoxVault file differs from the Consensys Diligence revision `eb90843`, which names FoxVault in its scope on page 2 and lists it in the appendix on page 29. These comparisons apply to the five top-level files. Each inherited defining file still needs its own comparison and scope evidence. [Report sources and hashes](reports.csv)

Two additional reports narrow the comparison work. EthErc20Vault and EthPrivVault match the files at `eb90843`, and Consensys Diligence mentions both in the unused-imports finding on page 28. The scope appendix omits both vault implementations. EthVault matches at the same revision and still needs a scope citation. EthPrivErc20Vault matches the September 2024 Sigma Prime revision `dc5f9d8`. Page 4 limits that review to PR 97 changes, so confirm the covered lines before applying any credit.

All four catalog status checkers passed. The five implementations contribute 251 ABI entries and their proxy shells contribute ten fallback and receive entries. The 261 new entries comprise 179 same-code and 82 earlier-version rows. The 193 previous StakeWise rows match the prior export. The function inventory gives the defining source and report citation for each entry. [Function evidence](functions.csv)
