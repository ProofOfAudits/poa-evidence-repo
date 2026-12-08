# Callable audit scope for Pyth Core Ethereum EVM

Ethereum mainnet at block **26,392,435**. Each row records the defining file where it was resolved, the report citation where it was established, and the deployed-source comparison.

These observations are the evidence for the draft scope. The published four-status catalog and its verification gates are tracked in [STATUS.md](./STATUS.md).

**124 listed callable entries**, with historical defining-file report comparisons for 98. Final statuses are pending.

## Pyth Ethereum registry entry A

`0x4305FB66699C3B2702D4d05CF36551390A4c69C6`

Delegated execution resolves to `0x3f38404a2e3cb949bcdfa19a5c3bdf3fe375feb0`. The implementation has its own table below.

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `fallback` | `fallback` | `@openzeppelin/contracts/proxy/Proxy.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |
| `receive` | `receive` | `@openzeppelin/contracts/proxy/Proxy.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |

## Pyth Ethereum registry entry B

`0x14b9932cc9AC8Ee03301665a8644A753f46D8552`

Delegated execution resolves to `0xe15357fb7ab31e091583b9c4b4135bb2f176f38e`. The implementation has its own table below.

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `fallback` | `fallback` | `node_modules/@openzeppelin/contracts/proxy/Proxy.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |
| `receive` | `receive` | `node_modules/@openzeppelin/contracts/proxy/Proxy.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |

## Pyth Ethereum registry entry A eip1967Implementation

`0x3f38404a2e3cb949bcdfa19a5c3bdf3fe375feb0`

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `chainId()` | `0x9a8a0592` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `executeGovernanceInstruction(bytes)` | `0xb6ed701e` | `contracts/pyth/PythGovernance.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `getEmaPrice(bytes32)` | `0xb5dcc911` | `node_modules/@pythnetwork/pyth-sdk-solidity/AbstractPyth.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |
| `getEmaPriceNoOlderThan(bytes32,uint256)` | `0x711a2e28` | `node_modules/@pythnetwork/pyth-sdk-solidity/AbstractPyth.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |
| `getEmaPriceUnsafe(bytes32)` | `0x9474f45b` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `getPrice(bytes32)` | `0x31d98b3f` | `node_modules/@pythnetwork/pyth-sdk-solidity/AbstractPyth.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |
| `getPriceNoOlderThan(bytes32,uint256)` | `0xa4ae35e0` | `node_modules/@pythnetwork/pyth-sdk-solidity/AbstractPyth.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |
| `getPriceUnsafe(bytes32)` | `0x96834ad3` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `getTwapUpdateFee(bytes[])` | `0x5f674e35` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `getUpdateFee(bytes[])` | `0xd47eed45` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `getUpdateFee(uint256)` | `0xe17efd48` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `getValidTimePeriod()` | `0xe18910a3` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `governanceDataSource()` | `0x426234e4` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `governanceDataSourceIndex()` | `0x6c72f51b` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `hashDataSource((uint16,bytes32))` | `0x89a5bb4d` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `initialize(address,uint16[],bytes32[],uint16,bytes32,uint64,uint256,uint256)` | `0x146faf77` | `contracts/pyth/PythUpgradable.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `isValidDataSource(uint16,bytes32)` | `0x437209a7` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `isValidGovernanceDataSource(uint16,bytes32)` | `0x58c67635` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `lastExecutedGovernanceSequence()` | `0x586d3cf8` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `latestPriceInfoPublishTime(bytes32)` | `0x4c469d8c` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `owner()` | `0x8da5cb5b` | `node_modules/@openzeppelin/contracts-upgradeable/access/OwnableUpgradeable.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |
| `parseAuthorizeGovernanceDataSourceTransferPayload(bytes)` | `0xd82d58a5` | `contracts/pyth/PythGovernanceInstructions.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parseGovernanceInstruction(bytes)` | `0x6b7f53ca` | `contracts/pyth/PythGovernanceInstructions.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parsePriceFeedUpdates(bytes[],bytes32[],uint64,uint64)` | `0x4716e9c5` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parsePriceFeedUpdatesUnique(bytes[],bytes32[],uint64,uint64)` | `0xaccca7f9` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parsePriceFeedUpdatesWithConfig(bytes[],bytes32[],uint64,uint64,bool,bool,bool)` | `0x3a229d18` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parseRequestGovernanceDataSourceTransferPayload(bytes)` | `0x7b72bcae` | `contracts/pyth/PythGovernanceInstructions.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parseSetDataSourcesPayload(bytes)` | `0x87c5bd1b` | `contracts/pyth/PythGovernanceInstructions.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parseSetFeePayload(bytes)` | `0x4d7a734e` | `contracts/pyth/PythGovernanceInstructions.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parseSetTransactionFeePayload(bytes)` | `0xc091ae7b` | `contracts/pyth/PythGovernanceInstructions.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parseSetValidPeriodPayload(bytes)` | `0x14dd317f` | `contracts/pyth/PythGovernanceInstructions.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parseSetWormholeAddressPayload(bytes)` | `0xaac41292` | `contracts/pyth/PythGovernanceInstructions.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parseTwapPriceFeedUpdates(bytes[],bytes32[])` | `0xeb942158` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parseUpgradeContractPayload(bytes)` | `0x8881016f` | `contracts/pyth/PythGovernanceInstructions.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parseWithdrawFeePayload(bytes)` | `0x6054312d` | `contracts/pyth/PythGovernanceInstructions.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `priceFeedExists(bytes32)` | `0xb5ec0261` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `proxiableUUID()` | `0x52d1902d` | `node_modules/@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |
| `pythUpgradableMagic()` | `0xe3795cc1` | `contracts/pyth/PythUpgradable.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `queryPriceFeed(bytes32)` | `0xcaaf43f1` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `renounceOwnership()` | `0x715018a6` | `node_modules/@openzeppelin/contracts-upgradeable/access/OwnableUpgradeable.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |
| `singleUpdateFeeInWei()` | `0x48b6404d` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `transactionFeeInWei()` | `0x978a800d` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `transferOwnership(address)` | `0xf2fde38b` | `node_modules/@openzeppelin/contracts-upgradeable/access/OwnableUpgradeable.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |
| `updatePriceFeeds(bytes[])` | `0xef9e5e28` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `updatePriceFeedsIfNecessary(bytes[],bytes32[],uint64[])` | `0xb9256d28` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `upgradeTo(address)` | `0x3659cfe6` | `node_modules/@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |
| `upgradeToAndCall(address,bytes)` | `0x4f1ef286` | `node_modules/@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |
| `validDataSources()` | `0xa38d81c6` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `validTimePeriodSeconds()` | `0xcb718a9b` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `version()` | `0x54fd4d50` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `wormhole()` | `0x84acd1bb` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |

## Pyth Ethereum registry entry B eip1967Implementation

`0xe15357fb7ab31e091583b9c4b4135bb2f176f38e`

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `chainId()` | `0x9a8a0592` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `executeGovernanceInstruction(bytes)` | `0xb6ed701e` | `contracts/pyth/PythGovernance.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `getEmaPrice(bytes32)` | `0xb5dcc911` | `node_modules/@pythnetwork/pyth-sdk-solidity/AbstractPyth.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |
| `getEmaPriceNoOlderThan(bytes32,uint256)` | `0x711a2e28` | `node_modules/@pythnetwork/pyth-sdk-solidity/AbstractPyth.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |
| `getEmaPriceUnsafe(bytes32)` | `0x9474f45b` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `getPrice(bytes32)` | `0x31d98b3f` | `node_modules/@pythnetwork/pyth-sdk-solidity/AbstractPyth.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |
| `getPriceNoOlderThan(bytes32,uint256)` | `0xa4ae35e0` | `node_modules/@pythnetwork/pyth-sdk-solidity/AbstractPyth.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |
| `getPriceUnsafe(bytes32)` | `0x96834ad3` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `getTwapUpdateFee(bytes[])` | `0x5f674e35` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `getUpdateFee(bytes[])` | `0xd47eed45` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `getUpdateFee(uint256)` | `0xe17efd48` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `getValidTimePeriod()` | `0xe18910a3` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `governanceDataSource()` | `0x426234e4` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `governanceDataSourceIndex()` | `0x6c72f51b` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `hashDataSource((uint16,bytes32))` | `0x89a5bb4d` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `initialize(address,uint16[],bytes32[],uint16,bytes32,uint64,uint256,uint256)` | `0x146faf77` | `contracts/pyth/PythUpgradable.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `isValidDataSource(uint16,bytes32)` | `0x437209a7` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `isValidGovernanceDataSource(uint16,bytes32)` | `0x58c67635` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `lastExecutedGovernanceSequence()` | `0x586d3cf8` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `latestPriceInfoPublishTime(bytes32)` | `0x4c469d8c` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `owner()` | `0x8da5cb5b` | `node_modules/@openzeppelin/contracts-upgradeable/access/OwnableUpgradeable.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |
| `parseAuthorizeGovernanceDataSourceTransferPayload(bytes)` | `0xd82d58a5` | `contracts/pyth/PythGovernanceInstructions.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parseGovernanceInstruction(bytes)` | `0x6b7f53ca` | `contracts/pyth/PythGovernanceInstructions.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parsePriceFeedUpdates(bytes[],bytes32[],uint64,uint64)` | `0x4716e9c5` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parsePriceFeedUpdatesUnique(bytes[],bytes32[],uint64,uint64)` | `0xaccca7f9` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parsePriceFeedUpdatesWithConfig(bytes[],bytes32[],uint64,uint64,bool,bool,bool)` | `0x3a229d18` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parseRequestGovernanceDataSourceTransferPayload(bytes)` | `0x7b72bcae` | `contracts/pyth/PythGovernanceInstructions.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parseSetDataSourcesPayload(bytes)` | `0x87c5bd1b` | `contracts/pyth/PythGovernanceInstructions.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parseSetFeePayload(bytes)` | `0x4d7a734e` | `contracts/pyth/PythGovernanceInstructions.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parseSetTransactionFeePayload(bytes)` | `0xc091ae7b` | `contracts/pyth/PythGovernanceInstructions.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parseSetValidPeriodPayload(bytes)` | `0x14dd317f` | `contracts/pyth/PythGovernanceInstructions.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parseSetWormholeAddressPayload(bytes)` | `0xaac41292` | `contracts/pyth/PythGovernanceInstructions.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parseTwapPriceFeedUpdates(bytes[],bytes32[])` | `0xeb942158` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parseUpgradeContractPayload(bytes)` | `0x8881016f` | `contracts/pyth/PythGovernanceInstructions.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parseWithdrawFeePayload(bytes)` | `0x6054312d` | `contracts/pyth/PythGovernanceInstructions.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `priceFeedExists(bytes32)` | `0xb5ec0261` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `proxiableUUID()` | `0x52d1902d` | `node_modules/@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |
| `pythUpgradableMagic()` | `0xe3795cc1` | `contracts/pyth/PythUpgradable.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `queryPriceFeed(bytes32)` | `0xcaaf43f1` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `renounceOwnership()` | `0x715018a6` | `node_modules/@openzeppelin/contracts-upgradeable/access/OwnableUpgradeable.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |
| `singleUpdateFeeInWei()` | `0x48b6404d` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `transactionFeeInWei()` | `0x978a800d` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `transferOwnership(address)` | `0xf2fde38b` | `node_modules/@openzeppelin/contracts-upgradeable/access/OwnableUpgradeable.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |
| `updatePriceFeeds(bytes[])` | `0xef9e5e28` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `updatePriceFeedsIfNecessary(bytes[],bytes32[],uint64[])` | `0xb9256d28` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `upgradeTo(address)` | `0x3659cfe6` | `node_modules/@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |
| `upgradeToAndCall(address,bytes)` | `0x4f1ef286` | `node_modules/@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |
| `validDataSources()` | `0xa38d81c6` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `validTimePeriodSeconds()` | `0xcb718a9b` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `version()` | `0x54fd4d50` | `contracts/pyth/Pyth.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `wormhole()` | `0x84acd1bb` | `contracts/pyth/PythGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |

## WormholeReceiver proxy

`0x3a2dd09b4739d905183d503d594c8fb3e3d41820`

The shared receiver proxy routes to `0x8d289cdd60e7f73f352f42c8524a06ef1ad746f8` at the pinned block.

The callable list comes from the registry ABI. Defining-file assignment remains open.

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `fallback` | `fallback` | `node_modules/@openzeppelin/contracts/proxy/Proxy.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |
| `receive` | `receive` | `node_modules/@openzeppelin/contracts/proxy/Proxy.sol` | [Inherited source recorded](./inherited-source-provenance.json). File-specific audit scope still needs verification. |

## WormholeReceiver implementation

`0x8d289cdd60e7f73f352f42c8524a06ef1ad746f8`

The checksum-pinned compiler reproduced this implementation runtime byte for byte. The following callables map to their compiler-defined source files.

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `chainId()` | `0x9a8a0592` | `contracts/wormhole-receiver/ReceiverGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `fallback` | `fallback` | `contracts/wormhole-receiver/ReceiverImplementation.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `getCurrentGuardianSetIndex()` | `0x1cfe7951` | `contracts/wormhole-receiver/ReceiverGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `getGuardianSet(uint32)` | `0xf951975a` | `contracts/wormhole-receiver/ReceiverGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `getGuardianSetExpiry()` | `0xeb8d3f12` | `contracts/wormhole-receiver/ReceiverGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `governanceActionIsConsumed(bytes32)` | `0x2c3c02a4` | `contracts/wormhole-receiver/ReceiverGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `governanceChainId()` | `0xfbe3c2cd` | `contracts/wormhole-receiver/ReceiverGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `governanceContract()` | `0xb172b222` | `contracts/wormhole-receiver/ReceiverGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `isInitialized(address)` | `0xd60b347f` | `contracts/wormhole-receiver/ReceiverGetters.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parseAndVerifyVM(bytes)` | `0xc0fd8bde` | `contracts/wormhole-receiver/ReceiverMessages.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parseGuardianSetUpgrade(bytes)` | `0x04ca84cf` | `contracts/wormhole-receiver/ReceiverGovernanceStructs.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `parseVM(bytes)` | `0xa9e11893` | `contracts/wormhole-receiver/ReceiverMessages.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `receive` | `receive` | `contracts/wormhole-receiver/ReceiverImplementation.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `submitNewGuardianSet(bytes)` | `0x6606b4e0` | `contracts/wormhole-receiver/ReceiverGovernance.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `verifySignatures(bytes32,(bytes32,bytes32,uint8,uint8)[],(address[],uint32))` | `0xa0cce1b3` | `contracts/wormhole-receiver/ReceiverMessages.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
| `verifyVM((uint8,uint32,uint32,uint16,bytes32,uint64,uint8,bytes,uint32,(bytes32,bytes32,uint8,uint8)[],bytes32))` | `0x875be02a` | `contracts/wormhole-receiver/ReceiverMessages.sol` | [Historical reports name this file](./historical-report-source-comparisons.json). Reviewed-commit roles and the final status remain under review. |
