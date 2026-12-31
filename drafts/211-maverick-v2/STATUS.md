# Maverick V2 on Ethereum

This draft records the pinned Ethereum factory inventory, verified callable interfaces and report scope checks for the DefiLlama product.

The [Ethereum registry](https://docs.mav.xyz/technical-reference/contract-addresses/v2-contract-addresses.md) names 19 addresses including the shared WETH dependency. The DefiLlama adapter names the same pool factory. The pinned review includes **171 Ethereum addresses with code**. The [factory event replay](routescan-inventory.json) covers 72 distinct pools. The [onchain range getters](auxiliary-factory-enumeration.json) returned 80 additional unique addresses across the six auxiliary factories. Both Ethereum providers agreed on the code observations and the auxiliary factory results at block 26,392,435.

The official registry and auxiliary children include 61 addresses with individual runtime-to-source matches. Their [retrieved ABIs](verified-callables.json) contain 2,555 function, fallback or receive entries across 61 addresses. The pool factory and all 72 pool addresses lacked matching Sourcify source in this pass. Their callable counts were omitted from the ABI totals.

Omniscia's four [original publisher scope pages](report-scope-receipt.json) name the reviewed Maverick V2 repository and revisions. The cited AMM source revision returned HTTP 404 through the public GitHub API. The remaining official OpenZeppelin and Hunter attachment routes returned Page Not Found content. Exact deployed-source and report bindings for the in-scope callable set are still open.

Blockscout returned HTTP 403 for the factory and a representative Ethereum pool. The reviewed Omniscia repository and the deployed pool code therefore still lack a qualifying comparison path in the available sources. The existing 2,555 ABI entries are verified interface observations. No audit statuses were released.
