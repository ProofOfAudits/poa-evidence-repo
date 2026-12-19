# Seven additional Ethereum deployments

This update adds seven products across four of the five protocols already in the batch. It covers 14 Ethereum addresses and adds 462 callable entries. Counts include implementation functions and distinct proxy functions. CAP Debt USDC shares the cUSD proxy runtime and has its own implementation route.

| Protocol | Product | Proxy | Implementation | New entries |
| --- | --- | --- | --- | ---: |
| CAP | Debt USDC | `0xfa8c6d0b95d9191b5a1d51c868da2bdfd6c04ff9` | `0xaf2084df1ff172b1d39a94680c9b8bd42b55e20c` | 16 |
| CIAN Yield Layer | rsETH | `0xd87a19ff681ae98bf10d2220d1ae3fbd374ade4e` | `0x90639665f88fb7a8258608fcc6d5e2bf8d5dfc01` | 84 |
| CIAN Yield Layer | BTCLST | `0x6c77bde03952bbcb923815d90a73a7ed7ec895d1` | `0xa994911ee05de3c183533b2dd68ceeb7490de97c` | 78 |
| CIAN Yield Layer | uniBTC | `0xcc7e6de27ddf225e24e8652f62101dab4656e20a` | `0xa47f02f475ca9032975da63aebc600f1b1cddd8f` | 77 |
| stake.link | LINK Priority Pool | `0xddc796a66e8b83d0bccd97df33a6ccfba8fd60ea` | `0x855039b459cea56707a61e641110097623de1bc3` | 53 |
| Vesper | vaETH | `0xd1c117319b3595fbc39b471ab1fd485629eb05f2` | `0xf296b1113cc49ae4c6890e7b5dd3bed780407487` | 80 |
| Vesper | vaSTETH | `0x4dbe3f01abe271d3e65432c74851625a8c30aa7b` | `0xd948ba1b50c474199db204ef128ba413c49fd9b8` | 74 |

dRPC and Tenderly agreed on 117 pinned reads across the four expanded builds at Ethereum block 26,392,435. They also reproduced the seven product routes and runtime hashes at block 26,651,865. The compiled ABIs map callable entries to their defining files. [Live routing and source registry receipt](implementation-shortlist-live.json) · [Function and report inventory](functions.csv)

## Audit status

| Scope | Same code | Earlier version | Code not confirmed | No report found yet | Entries |
| --- | ---: | ---: | ---: | ---: | ---: |
| CAP | 28 | 92 | 41 | 0 | 161 |
| 3Jane | 21 | 16 | 0 | 0 | 37 |
| CIAN Yield Layer | 0 | 4 | 315 | 0 | 319 |
| stake.link | 0 | 41 | 44 | 26 | 111 |
| Vesper | 0 | 0 | 157 | 72 | 229 |
| **Total** | **49** | **153** | **557** | **98** | **857** |
| New entries | 13 | 6 | 386 | 57 | 462 |

- CAP’s DebtToken and MintableERC20 defining files match the initial Sherlock review at `0a57fbf`. The deployed UUPS defining file differs from the reviewed OpenZeppelin source. [Sherlock report](https://github.com/cap-labs-dev/cap-audits/blob/996b94bd3cee2096b284cc49d8be9c20475a76b5/2025-09-03-Sherlock.pdf)
- CIAN’s non-strategy files are mapped to the scope in Ackee’s report. The public report does not identify a repository for revision `54e9538`, so the associated reviewed source remains unconfirmed. [Ackee report](https://github.com/Ackee-Blockchain/public-audit-reports/blob/master/2025/ackee-blockchain-cian-yield-layer-report.pdf)
- Trust Security’s September 27, 2023 report names PriorityPool.sol on page 5 at `38ee079`. That revision could not be resolved through the public repository. The report identifies `f8ee1b5` as the mitigation revision. [stake.link audit archive](https://github.com/stakedotlink/contracts/tree/fea9c3db03524dd1777db1ef9ec6e0e718058a8d/audits)
- For Vesper, the reviewed VPool.sol hash in Coinspect’s February report differs from the public Git file at the cited revision. January’s cited revision for VETH.sol and PoolStorage.sol remains unavailable from the public mirror. [Vesper audit archive](https://github.com/vesperfi/doc/tree/main/audit/v3%2B)

All four status checks passed with zero failures and zero unavailable rows. The previous 395 exported rows match the new export exactly. The repository verifier passed for 100 builds and 100,909 callable entries. Apply the [implementation checker patch](implementation-checker-registration.patch) after the two earlier patches when reproducing the report role checks.

At this stage, 78 source-matched implementations were outside the catalog. The next update added both [3Jane vaults and their shared Yearn implementation](3JANE-USD3.md).
