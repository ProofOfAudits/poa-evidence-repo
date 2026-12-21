# UXLINK Ethereum deployment evidence

The legacy and replacement UXLINK tokens are verified at their documented Ethereum addresses. PeckShield’s NFT report also names the three Ethereum V2 NFTs, UXFRENS, UXMOON, and UXTRUST. The five runtime reads and proxy slots match across two Ethereum providers. The ABI and compiler inventory has 174 callable rows.

[UXLINK deployment registry](https://docs.uxlink.io/layer/api-and-sdk/smart-contracts-and-security/contracts) · [Verified Ethereum contracts](../../../drafts/uxlink-ethereum-versions/ethereum-deployments.json) · [Pinned Ethereum reads](../../../drafts/uxlink-ethereum-versions/ethereum-pinned-reads.json)

## Report references

PeckShield’s legacy report names an Arbitrum Sepolia reference deployment whose verified UXLINKToken defining file matches the legacy Ethereum file byte for byte. The new-token report names a second Sepolia deployment whose defining file matches the replacement Ethereum deployment. Exvul names a different Sepolia deployment. Its defining token file has four normalized differences from the replacement Ethereum file. All three reference runtimes were checked across three providers.

The five-contract ABI inventory distinguishes the token-specific code, Manager, shared NFT base, and the inherited library definitions. The three NFT V2 contracts have byte-identical defining UXNFTBASE source relative to the report’s UXLINKV1 representative. Source-file equivalence remains subject to the report scope and the final Explorer evidence checks.

[PeckShield’s legacy token report](https://static.uxlink.io/developer/PeckShield-Audit-Report-ERC20-UXLINK-v1.0.pdf) · [PeckShield’s replacement token report](https://static.uxlink.io/developer/PeckShield-Audit-Report-ERC20-UXLINK-NEW-v1.0.pdf) · [PeckShield’s NFT report](https://static.uxlink.io/developer/PeckShield-Audit-Report-ERC721-UXLINK-v1.0.pdf) · [Exvul’s report](https://static.uxlink.io/developer/UXLINKToken-Smart-Contract-Audit-Report-Exvul.pdf) · [Source comparison evidence](../../../drafts/uxlink-ethereum-versions/review-address-comparisons.json) · [Testnet runtime receipts](../../../drafts/uxlink-ethereum-versions/review-testnet-receipts.json)
