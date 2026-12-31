# Ethena USDtb on Ethereum

The official [USDtb deployment registry](https://docs.usdtb.money/key-addresses.md) and the DefiLlama adapter list the Ethereum token proxy. The official SDK names the minting contract. Both runtimes match verified source at block 26,392,435 on dRPC and Blast. The official custody address has empty code at the pin.

The proxy's implementation and admin slots agree on both providers. The Anchorage implementation and its ProxyAdmin have deployed code, and their exact source was unavailable through Sourcify. Blockscout returned HTTP 403 for both. The [callable inventory](verified-callables.json) preserves 53 minting functions and two proxy ABI entries. The Anchorage implementation's callable surface is still open.

The [scope receipt](report-scope-receipt.json) contains the Cyfrin, Quantstamp and Pashov report hashes and citations. Quantstamp names the original private revision. The public Code4rena competition supplies a separate scope and source snapshot. The deployed minting file matches the current Ethena archive byte for byte and differs from the file in the public Code4rena snapshot. The original report revision is unavailable from the queried public GitHub repositories, and the new Anchorage implementation needs a separate source and report check.
