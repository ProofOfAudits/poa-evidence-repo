# NiftyConnect Legacy Marketplace on Ethereum

NiftyConnect's immutable Ethereum deployment list names four contracts, including `NiftyConnectExchange`. All four have verified Solidity source records in Sourcify. Two Ethereum providers reproduce their verified runtimes at catalog block 26,392,435. The December 14 public incident report identifies an older NiftyConnect marketplace. The incident-to-address link remains open.

[Official deployment list](https://github.com/NiftyConnect/document/blob/edcd8dc3ca9ffd8ca4a7c9fb5a01b7e96f416cfa/docs/contract-addresses.md) · [Verified source records](../../../drafts/niftyconnect/nifty-source-records.json) · [Two-provider runtime evidence](../../../drafts/niftyconnect/nifty-runtime-verification.json) · [Incident report](https://thedefiant.io/news/hacks/old-niftyconnect-contract-used-to-drain-29-ethereum-nfts)

PeckShield's May 3, 2022 report names `NiftyConnectExchange` and identifies `15f3565` in `NiftyConnect-Contracts-Audit` as the reviewed revision. The reviewed repository is unavailable through the public GitHub endpoint, and the same revision is absent from the public deployment repository. The code linkage remains open. The release evidence is recorded below.

[PeckShield report](https://github.com/NiftyConnect/NiftyConnect-Contracts/blob/66656f575f9d54bcb9d0424dbecbedc116818c61/audit/PeckShield-Audit-Report-NiftyConnect-v1.0.pdf)

## Function scope candidate

The verified Explorer build contains 61 callable entries. PeckShield's finding targets name the defining `ExchangeCore`, `NiftyConnectExchange`, and `TokenTransferProxy` contracts for 38 of them. The draft bindings are narrowed to those exact definitions in the flattened source. The report prints the short commit `15f3565` and the public audit-repository endpoint is unavailable, so the reviewed code for these entries remains unconfirmed. The remaining 23 callable entries are recorded in the audit search below.

[Build verification](../../../drafts/niftyconnect/structural-build-verification.json) · [Function scope](../../../drafts/niftyconnect/function-audit-scope.json) · [Validated report candidate](../../../drafts/niftyconnect/report-candidate.json)


## Deployment source comparison

The checksum-pinned Solidity 0.4.26 build again produced 61 callable entries across the four official Ethereum deployments. The normalized definitions for 27 callable entries match the public NiftyConnect source repository at revision 66656f575f9d54bcb9d0424dbecbedc116818c61, and the defining source for 34 entries differs. The public project revision contains the report but remains separate from PeckShield’s named initial audit revision 15f3565 and its subsequent fix revision 047ed3e in the audit repository.

The 23 remaining callable entries come from MerkleValidator, RoyaltyRegisterHub, Governable, and the project-local Ownable definitions. The held PeckShield report does not name these definitions. The project’s deployed Ownable body differs from the reviewed OpenZeppelin bodies cited in the New Alchemy and LevelK reports. The search record keeps those two earlier reviews separate from any attribution on the deployed definitions.

[Public project revision](https://github.com/NiftyConnect/NiftyConnect-Contracts/tree/66656f575f9d54bcb9d0424dbecbedc116818c61/contracts) · [Deployment source comparisons](../../../drafts/niftyconnect/deployment-source-lineage.json) · [Defining-source review search](../../../drafts/niftyconnect/function-audit-search.json)

## Function status checks

The release candidate covers the four entries in NiftyConnect’s official Ethereum deployment list. All 61 callables passed the four status checks with zero unchecked entries. The reviewed source remains unconfirmed for the 38 definitions named by PeckShield. The search found no matching report scope for the other 23. The independent reviewer verified the official deployment list, report digest, scope, and unavailable reviewed revision. The release candidate preserves all 170 prior catalog rows and release files apart from the updated catalog index and manifest.

[Function audit-status checks](audit-status-checks.json) · [Cited report scope](../../../data/supplements/full-version-niftyconnect.v1.json)
