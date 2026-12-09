# Callable audit scope for Circle CCTP V2

Ethereum mainnet at block **26,392,435**. Each row records the defining file where it was resolved, the report citation where it was established, and the deployed-source comparison.

These observations are the evidence for the draft scope. The published four-status catalog and its verification gates are tracked in [STATUS.md](./STATUS.md).

**155 listed callable entries**, including eight with same-code OpenZeppelin defining-file evidence and two legacy fallback entries with a different reviewed version.

## TokenMessengerV2

`0x28b5a0e9C621a5BadaA536219b3a228C8168cf5d`

Delegated execution resolves to `0x555e272506c06e7e559d57418563742afe363ec8`. The implementation has its own table below.

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `admin()` | `0xf851a440` | `src/proxy/AdminUpgradableProxy.sol` | Reviewed file and commit citation still needed. |
| `changeAdmin(address)` | `0x8f283970` | `src/proxy/AdminUpgradableProxy.sol` | Reviewed file and commit citation still needed. |
| `fallback` | `fallback` | `lib/openzeppelin-contracts/contracts/proxy/Proxy.sol` | OpenZeppelin v5.0 Audit, PDF page 7, Scope Phase 2. The defining source at `8fff87558944` differs. [Evidence](./openzeppelin-library-scope.json). |
| `implementation()` | `0x5c60da1b` | `src/proxy/AdminUpgradableProxy.sol` | Reviewed file and commit citation still needed. |
| `receive` | `receive` | `lib/openzeppelin-contracts/contracts/proxy/Proxy.sol` | The reviewed v5 Proxy.sol versions omit the legacy receive entry point. A report citation for this callable remains open. |
| `upgradeTo(address)` | `0x3659cfe6` | `src/proxy/AdminUpgradableProxy.sol` | Reviewed file and commit citation still needed. |
| `upgradeToAndCall(address,bytes)` | `0x4f1ef286` | `src/proxy/AdminUpgradableProxy.sol` | Reviewed file and commit citation still needed. |

## TokenMessengerWithFees

`0x71f54F818671cD0D7ea140Da213e5C8b5C92a408`

Delegated execution resolves to `0x5fb936acceadbe82e1474cbda0a44cf5a600210f`. The implementation has its own table below.

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `fallback` | `fallback` | `node_modules/@openzeppelin/contracts/proxy/Proxy.sol` | OpenZeppelin v5.6 Audit, PDF page 6, Scope. Same normalized defining source at `68e4095c1de9`. [Evidence](./openzeppelin-library-scope.json). |

## MessageTransmitterV2

`0x81D40F21F12A8F0E3252Bccb954D722d4c464B64`

Delegated execution resolves to `0xa30c41865729c248067704d4db9f38385cbe1186`. The implementation has its own table below.

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `admin()` | `0xf851a440` | `src/proxy/AdminUpgradableProxy.sol` | Reviewed file and commit citation still needed. |
| `changeAdmin(address)` | `0x8f283970` | `src/proxy/AdminUpgradableProxy.sol` | Reviewed file and commit citation still needed. |
| `fallback` | `fallback` | `lib/openzeppelin-contracts/contracts/proxy/Proxy.sol` | OpenZeppelin v5.0 Audit, PDF page 7, Scope Phase 2. The defining source at `8fff87558944` differs. [Evidence](./openzeppelin-library-scope.json). |
| `implementation()` | `0x5c60da1b` | `src/proxy/AdminUpgradableProxy.sol` | Reviewed file and commit citation still needed. |
| `receive` | `receive` | `lib/openzeppelin-contracts/contracts/proxy/Proxy.sol` | The reviewed v5 Proxy.sol versions omit the legacy receive entry point. A report citation for this callable remains open. |
| `upgradeTo(address)` | `0x3659cfe6` | `src/proxy/AdminUpgradableProxy.sol` | Reviewed file and commit citation still needed. |
| `upgradeToAndCall(address,bytes)` | `0x4f1ef286` | `src/proxy/AdminUpgradableProxy.sol` | Reviewed file and commit citation still needed. |

## TokenMinterV2

`0xfd78EE919681417d192449715b2594ab58f5D002`

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `acceptOwnership()` | `0x79ba5097` | `src/roles/Ownable2Step.sol` | Reviewed file and commit citation still needed. |
| `addLocalTokenMessenger(address)` | `0x36a816da` | `src/TokenMinter.sol` | Reviewed file and commit citation still needed. |
| `burn(address,uint256)` | `0x9dc29fac` | `src/TokenMinter.sol` | Reviewed file and commit citation still needed. |
| `burnLimitsPerMessage(address)` | `0xa56ec632` | `src/roles/TokenController.sol` | Reviewed file and commit citation still needed. |
| `getLocalToken(uint32,bytes32)` | `0x78a0565e` | `src/TokenMinter.sol` | Reviewed file and commit citation still needed. |
| `linkTokenPair(address,uint32,bytes32)` | `0x2b2b90e1` | `src/roles/TokenController.sol` | Reviewed file and commit citation still needed. |
| `localTokenMessenger()` | `0x770fc1f0` | `src/TokenMinter.sol` | Reviewed file and commit citation still needed. |
| `mint(uint32,bytes32,address,address,uint256,uint256)` | `0x8dfcfa90` | `src/v2/TokenMinterV2.sol` | Reviewed file and commit citation still needed. |
| `mint(uint32,bytes32,address,uint256)` | `0xd54de06f` | `src/TokenMinter.sol` | Reviewed file and commit citation still needed. |
| `owner()` | `0x8da5cb5b` | `src/roles/Ownable.sol` | Reviewed file and commit citation still needed. |
| `pause()` | `0x8456cb59` | `src/roles/Pausable.sol` | Reviewed file and commit citation still needed. |
| `paused()` | `0x5c975abb` | `src/roles/Pausable.sol` | Reviewed file and commit citation still needed. |
| `pauser()` | `0x9fd0506d` | `src/roles/Pausable.sol` | Reviewed file and commit citation still needed. |
| `pendingOwner()` | `0xe30c3978` | `src/roles/Ownable2Step.sol` | Reviewed file and commit citation still needed. |
| `remoteTokensToLocalTokens(bytes32)` | `0xeed3b9da` | `src/roles/TokenController.sol` | Reviewed file and commit citation still needed. |
| `removeLocalTokenMessenger()` | `0xcec74c03` | `src/TokenMinter.sol` | Reviewed file and commit citation still needed. |
| `rescueERC20(address,address,uint256)` | `0xb2118a8d` | `src/roles/Rescuable.sol` | Reviewed file and commit citation still needed. |
| `rescuer()` | `0x38a63183` | `src/roles/Rescuable.sol` | Reviewed file and commit citation still needed. |
| `setMaxBurnAmountPerMessage(address,uint256)` | `0x7235ea0c` | `src/roles/TokenController.sol` | Reviewed file and commit citation still needed. |
| `setTokenController(address)` | `0xe102baab` | `src/TokenMinter.sol` | Reviewed file and commit citation still needed. |
| `tokenController()` | `0xeddd9d82` | `src/roles/TokenController.sol` | Reviewed file and commit citation still needed. |
| `transferOwnership(address)` | `0xf2fde38b` | `src/roles/Ownable2Step.sol` | Reviewed file and commit citation still needed. |
| `unlinkTokenPair(address,uint32,bytes32)` | `0x11b35fa4` | `src/roles/TokenController.sol` | Reviewed file and commit citation still needed. |
| `unpause()` | `0x3f4ba83a` | `src/roles/Pausable.sol` | Reviewed file and commit citation still needed. |
| `updatePauser(address)` | `0x554bab3c` | `src/roles/Pausable.sol` | Reviewed file and commit citation still needed. |
| `updateRescuer(address)` | `0x2ab60045` | `src/roles/Rescuable.sol` | Reviewed file and commit citation still needed. |

## AddressUtilsExternal (listed as MessageV2)

`0xec546b6B005471ECf012e5aF77FBeC07e0FD8f78`

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `addressToBytes32(address)` | `0x82c947b7` | `src/messages/v2/AddressUtilsExternal.sol` | Reviewed file and commit citation still needed. |
| `bytes32ToAddress(bytes32)` | `0x5ced058e` | `src/messages/v2/AddressUtilsExternal.sol` | Reviewed file and commit citation still needed. |

## TokenMessengerV2 eip1967Implementation

`0x555e272506c06e7e559d57418563742afe363ec8`

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `acceptOwnership()` | `0x79ba5097` | `src/roles/Ownable2Step.sol` | Reviewed file and commit citation still needed. |
| `addLocalMinter(address)` | `0x8197beb9` | `src/v2/BaseTokenMessenger.sol` | Reviewed file and commit citation still needed. |
| `addRemoteTokenMessenger(uint32,bytes32)` | `0xda87e448` | `src/v2/BaseTokenMessenger.sol` | Reviewed file and commit citation still needed. |
| `denylist(address)` | `0x3371bfff` | `src/roles/v2/Denylistable.sol` | Reviewed file and commit citation still needed. |
| `denylister()` | `0xbcc76c60` | `src/roles/v2/Denylistable.sol` | Reviewed file and commit citation still needed. |
| `depositForBurn(uint256,uint32,bytes32,address,bytes32,uint256,uint32)` | `0x8e0250ee` | `src/v2/TokenMessengerV2.sol` | Reviewed file and commit citation still needed. |
| `depositForBurnWithHook(uint256,uint32,bytes32,address,bytes32,uint256,uint32,bytes)` | `0x779b432d` | `src/v2/TokenMessengerV2.sol` | Reviewed file and commit citation still needed. |
| `feeRecipient()` | `0x46904840` | `src/v2/BaseTokenMessenger.sol` | Reviewed file and commit citation still needed. |
| `handleReceiveFinalizedMessage(uint32,bytes32,uint32,bytes)` | `0x11cffb67` | `src/v2/TokenMessengerV2.sol` | Reviewed file and commit citation still needed. |
| `handleReceiveUnfinalizedMessage(uint32,bytes32,uint32,bytes)` | `0x7c92f219` | `src/v2/TokenMessengerV2.sol` | Reviewed file and commit citation still needed. |
| `initialize(address,address,address,address,address,uint32[],bytes32[])` | `0x8fb2ea65` | `src/v2/TokenMessengerV2.sol` | Reviewed file and commit citation still needed. |
| `initializedVersion()` | `0x08828eb7` | `src/v2/BaseTokenMessenger.sol` | Reviewed file and commit citation still needed. |
| `isDenylisted(address)` | `0xe877a526` | `src/roles/v2/Denylistable.sol` | Reviewed file and commit citation still needed. |
| `localMessageTransmitter()` | `0x2c121921` | `src/v2/BaseTokenMessenger.sol` | Reviewed file and commit citation still needed. |
| `localMinter()` | `0xcb75c11c` | `src/v2/BaseTokenMessenger.sol` | Reviewed file and commit citation still needed. |
| `messageBodyVersion()` | `0x9cdbb181` | `src/v2/BaseTokenMessenger.sol` | Reviewed file and commit citation still needed. |
| `owner()` | `0x8da5cb5b` | `src/roles/Ownable.sol` | Reviewed file and commit citation still needed. |
| `pendingOwner()` | `0xe30c3978` | `src/roles/Ownable2Step.sol` | Reviewed file and commit citation still needed. |
| `remoteTokenMessengers(uint32)` | `0x82a5e665` | `src/v2/BaseTokenMessenger.sol` | Reviewed file and commit citation still needed. |
| `removeLocalMinter()` | `0x91f17888` | `src/v2/BaseTokenMessenger.sol` | Reviewed file and commit citation still needed. |
| `removeRemoteTokenMessenger(uint32)` | `0xf79fd08e` | `src/v2/BaseTokenMessenger.sol` | Reviewed file and commit citation still needed. |
| `rescueERC20(address,address,uint256)` | `0xb2118a8d` | `src/roles/Rescuable.sol` | Reviewed file and commit citation still needed. |
| `rescuer()` | `0x38a63183` | `src/roles/Rescuable.sol` | Reviewed file and commit citation still needed. |
| `setFeeRecipient(address)` | `0xe74b981b` | `src/v2/BaseTokenMessenger.sol` | Reviewed file and commit citation still needed. |
| `transferOwnership(address)` | `0xf2fde38b` | `src/roles/Ownable2Step.sol` | Reviewed file and commit citation still needed. |
| `unDenylist(address)` | `0x9cab0c1c` | `src/roles/v2/Denylistable.sol` | Reviewed file and commit citation still needed. |
| `updateDenylister(address)` | `0xa946de04` | `src/roles/v2/Denylistable.sol` | Reviewed file and commit citation still needed. |
| `updateRescuer(address)` | `0x2ab60045` | `src/roles/Rescuable.sol` | Reviewed file and commit citation still needed. |

## TokenMessengerWithFees eip1967Implementation

`0x5fb936acceadbe82e1474cbda0a44cf5a600210f`

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `acceptOwnership()` | `0x79ba5097` | `node_modules/@openzeppelin/contracts-upgradeable/access/Ownable2StepUpgradeable.sol` | Reviewed file and commit citation still needed. |
| `depositForBurnWithFees(uint256,uint32,bytes32,address,bytes32,(((string,bytes32,uint256)[],uint256,address,uint256,bytes),address))` | `0x4d66c132` | `src/contracts/TokenMessengerWithFees.sol` | Reviewed file and commit citation still needed. |
| `depositForBurnWithFees(uint256,uint32,bytes32,address,bytes32,(bytes,address))` | `0x9669ab88` | `src/contracts/TokenMessengerWithFees.sol` | Reviewed file and commit citation still needed. |
| `depositForBurnWithHookAndFees(uint256,uint32,bytes32,address,bytes32,bytes,(((string,bytes32,uint256)[],uint256,address,uint256,bytes),address))` | `0x02ae5acf` | `src/contracts/TokenMessengerWithFees.sol` | Reviewed file and commit citation still needed. |
| `depositForBurnWithHookAndFees(uint256,uint32,bytes32,address,bytes32,bytes,(bytes,address))` | `0xc62fa55e` | `src/contracts/TokenMessengerWithFees.sol` | Reviewed file and commit citation still needed. |
| `feeManager()` | `0xd0fb0203` | `src/contracts/TokenMessengerWithFees.sol` | Reviewed file and commit citation still needed. |
| `getFee(((string,bytes32,uint256)[],uint256,address,uint256,bytes))` | `0xa8e9e78d` | `src/contracts/TokenMessengerWithFees.sol` | Reviewed file and commit citation still needed. |
| `getFee(bytes)` | `0x8204ecdd` | `src/contracts/TokenMessengerWithFees.sol` | Reviewed file and commit citation still needed. |
| `initialize(address)` | `0xc4d66de8` | `src/contracts/TokenMessengerWithFees.sol` | Reviewed file and commit citation still needed. |
| `owner()` | `0x8da5cb5b` | `node_modules/@openzeppelin/contracts-upgradeable/access/OwnableUpgradeable.sol` | Reviewed file and commit citation still needed. |
| `pendingOwner()` | `0xe30c3978` | `node_modules/@openzeppelin/contracts-upgradeable/access/Ownable2StepUpgradeable.sol` | Reviewed file and commit citation still needed. |
| `proxiableUUID()` | `0x52d1902d` | `node_modules/@openzeppelin/contracts/proxy/utils/UUPSUpgradeable.sol` | OpenZeppelin v5.6 Audit, PDF page 6, Scope. Same normalized defining source at `68e4095c1de9`. [Evidence](./openzeppelin-library-scope.json). |
| `renounceOwnership()` | `0x715018a6` | `src/contracts/TokenMessengerWithFees.sol` | Reviewed file and commit citation still needed. |
| `tokenMessenger()` | `0x46117830` | `src/contracts/TokenMessengerWithFees.sol` | Reviewed file and commit citation still needed. |
| `transferOwnership(address)` | `0xf2fde38b` | `node_modules/@openzeppelin/contracts-upgradeable/access/Ownable2StepUpgradeable.sol` | Reviewed file and commit citation still needed. |
| `UPGRADE_INTERFACE_VERSION()` | `0xad3cb1cc` | `node_modules/@openzeppelin/contracts/proxy/utils/UUPSUpgradeable.sol` | OpenZeppelin v5.6 Audit, PDF page 6, Scope. Same normalized defining source at `68e4095c1de9`. [Evidence](./openzeppelin-library-scope.json). |
| `upgradeToAndCall(address,bytes)` | `0x4f1ef286` | `node_modules/@openzeppelin/contracts/proxy/utils/UUPSUpgradeable.sol` | OpenZeppelin v5.6 Audit, PDF page 6, Scope. Same normalized defining source at `68e4095c1de9`. [Evidence](./openzeppelin-library-scope.json). |

## MessageTransmitterV2 eip1967Implementation

`0xa30c41865729c248067704d4db9f38385cbe1186`

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `acceptOwnership()` | `0x79ba5097` | `src/roles/Ownable2Step.sol` | Reviewed file and commit citation still needed. |
| `attesterManager()` | `0x9b0d94b7` | `src/roles/Attestable.sol` | Reviewed file and commit citation still needed. |
| `disableAttester(address)` | `0x2d025080` | `src/roles/Attestable.sol` | Reviewed file and commit citation still needed. |
| `enableAttester(address)` | `0xfae36879` | `src/roles/Attestable.sol` | Reviewed file and commit citation still needed. |
| `getEnabledAttester(uint256)` | `0xbeb673d8` | `src/roles/Attestable.sol` | Reviewed file and commit citation still needed. |
| `getNumEnabledAttesters()` | `0x51079a53` | `src/roles/Attestable.sol` | Reviewed file and commit citation still needed. |
| `initialize(address,address,address,address,address[],uint256,uint256)` | `0x5f747e7d` | `src/v2/MessageTransmitterV2.sol` | Reviewed file and commit citation still needed. |
| `initializedVersion()` | `0x08828eb7` | `src/v2/BaseMessageTransmitter.sol` | Reviewed file and commit citation still needed. |
| `isEnabledAttester(address)` | `0x7af82f60` | `src/roles/Attestable.sol` | Reviewed file and commit citation still needed. |
| `localDomain()` | `0x8d3638f4` | `src/v2/BaseMessageTransmitter.sol` | Reviewed file and commit citation still needed. |
| `maxMessageBodySize()` | `0xaf47b9bb` | `src/v2/BaseMessageTransmitter.sol` | Reviewed file and commit citation still needed. |
| `NONCE_USED()` | `0x7de25ae4` | `src/v2/BaseMessageTransmitter.sol` | Reviewed file and commit citation still needed. |
| `owner()` | `0x8da5cb5b` | `src/roles/Ownable.sol` | Reviewed file and commit citation still needed. |
| `pause()` | `0x8456cb59` | `src/roles/Pausable.sol` | Reviewed file and commit citation still needed. |
| `paused()` | `0x5c975abb` | `src/roles/Pausable.sol` | Reviewed file and commit citation still needed. |
| `pauser()` | `0x9fd0506d` | `src/roles/Pausable.sol` | Reviewed file and commit citation still needed. |
| `pendingOwner()` | `0xe30c3978` | `src/roles/Ownable2Step.sol` | Reviewed file and commit citation still needed. |
| `receiveMessage(bytes,bytes)` | `0x57ecfd28` | `src/v2/MessageTransmitterV2.sol` | Reviewed file and commit citation still needed. |
| `rescueERC20(address,address,uint256)` | `0xb2118a8d` | `src/roles/Rescuable.sol` | Reviewed file and commit citation still needed. |
| `rescuer()` | `0x38a63183` | `src/roles/Rescuable.sol` | Reviewed file and commit citation still needed. |
| `sendMessage(uint32,bytes32,bytes32,uint32,bytes)` | `0x14b157ab` | `src/v2/MessageTransmitterV2.sol` | Reviewed file and commit citation still needed. |
| `setMaxMessageBodySize(uint256)` | `0x92492c68` | `src/v2/BaseMessageTransmitter.sol` | Reviewed file and commit citation still needed. |
| `setSignatureThreshold(uint256)` | `0xbbde5374` | `src/roles/Attestable.sol` | Reviewed file and commit citation still needed. |
| `signatureThreshold()` | `0xa82f2e26` | `src/roles/Attestable.sol` | Reviewed file and commit citation still needed. |
| `transferOwnership(address)` | `0xf2fde38b` | `src/roles/Ownable2Step.sol` | Reviewed file and commit citation still needed. |
| `unpause()` | `0x3f4ba83a` | `src/roles/Pausable.sol` | Reviewed file and commit citation still needed. |
| `updateAttesterManager(address)` | `0xde7769d4` | `src/roles/Attestable.sol` | Reviewed file and commit citation still needed. |
| `updatePauser(address)` | `0x554bab3c` | `src/roles/Pausable.sol` | Reviewed file and commit citation still needed. |
| `updateRescuer(address)` | `0x2ab60045` | `src/roles/Rescuable.sol` | Reviewed file and commit citation still needed. |
| `usedNonces(bytes32)` | `0xfeb61724` | `src/v2/BaseMessageTransmitter.sol` | Reviewed file and commit citation still needed. |
| `version()` | `0x54fd4d50` | `src/v2/BaseMessageTransmitter.sol` | Reviewed file and commit citation still needed. |

## FeeManager

`0x88e0fee76fe71f467009dfddcfa759ddc6b1a575`

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `fallback` | `fallback` | `node_modules/@openzeppelin/contracts/proxy/Proxy.sol` | OpenZeppelin v5.6 Audit, PDF page 6, Scope. Same normalized defining source at `68e4095c1de9`. [Evidence](./openzeppelin-library-scope.json). |

## FeeManager implementation

`0x3efbd12c6be0f0603f144b86097922230af89157`

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `DEFAULT_ADMIN_ROLE()` | `0xa217fddf` | `node_modules/@openzeppelin/contracts-upgradeable/access/AccessControlUpgradeable.sol` | Reviewed file and commit citation still needed. |
| `UPGRADE_INTERFACE_VERSION()` | `0xad3cb1cc` | `node_modules/@openzeppelin/contracts/proxy/utils/UUPSUpgradeable.sol` | OpenZeppelin v5.6 Audit, PDF page 6, Scope. Same normalized defining source at `68e4095c1de9`. [Evidence](./openzeppelin-library-scope.json). |
| `acceptOwnership()` | `0x79ba5097` | `node_modules/@openzeppelin/contracts-upgradeable/access/Ownable2StepUpgradeable.sol` | Reviewed file and commit citation still needed. |
| `collectFeesWithQuote(bytes32,(string,string[],bool)[],(((string,bytes32,uint256)[],uint256,address,uint256,bytes),address))` | `0xb5c137fb` | `src/contracts/FeeManager.sol` | Reviewed file and commit citation still needed. |
| `collectFeesWithQuote(bytes32,(string,string[],bool)[],(bytes,address))` | `0x3a41c08a` | `src/contracts/FeeManager.sol` | Reviewed file and commit citation still needed. |
| `decodeQuote(bytes)` | `0xcb4affc1` | `src/contracts/FeeManager.sol` | Reviewed file and commit citation still needed. |
| `feeCollectionAddress()` | `0x377c50d4` | `src/access/WithFeeCollectionAddress.sol` | Reviewed file and commit citation still needed. |
| `feeTaker()` | `0x749f1044` | `src/contracts/FeeManager.sol` | Reviewed file and commit citation still needed. |
| `getQuoteItem(((string,bytes32,uint256)[],uint256,address,uint256,bytes),string)` | `0x039b4205` | `src/contracts/FeeManager.sol` | Reviewed file and commit citation still needed. |
| `getQuoteItem(bytes,string)` | `0x1781d81a` | `src/contracts/FeeManager.sol` | Reviewed file and commit citation still needed. |
| `getQuoteTotal(((string,bytes32,uint256)[],uint256,address,uint256,bytes))` | `0xff0b4948` | `src/contracts/FeeManager.sol` | Reviewed file and commit citation still needed. |
| `getQuoteTotal(bytes)` | `0x5c4c70d9` | `src/contracts/FeeManager.sol` | Reviewed file and commit citation still needed. |
| `getRoleAdmin(bytes32)` | `0x248a9ca3` | `node_modules/@openzeppelin/contracts-upgradeable/access/AccessControlUpgradeable.sol` | Reviewed file and commit citation still needed. |
| `grantRole(bytes32,address)` | `0x2f2ff15d` | `src/contracts/FeeManager.sol` | Reviewed file and commit citation still needed. |
| `hasRole(bytes32,address)` | `0x91d14854` | `node_modules/@openzeppelin/contracts-upgradeable/access/AccessControlUpgradeable.sol` | Reviewed file and commit citation still needed. |
| `initialize(address)` | `0xc4d66de8` | `src/contracts/FeeManager.sol` | Reviewed file and commit citation still needed. |
| `isDenylisted(address)` | `0xe877a526` | `src/contracts/FeeManager.sol` | Reviewed file and commit citation still needed. |
| `isTrustedQuoteSigner(address)` | `0x873dcffd` | `src/access/WithTrustedQuoteSigners.sol` | Reviewed file and commit citation still needed. |
| `owner()` | `0x8da5cb5b` | `node_modules/@openzeppelin/contracts-upgradeable/access/OwnableUpgradeable.sol` | Reviewed file and commit citation still needed. |
| `pause()` | `0x8456cb59` | `src/contracts/FeeManager.sol` | Reviewed file and commit citation still needed. |
| `paused()` | `0x5c975abb` | `node_modules/@openzeppelin/contracts-upgradeable/utils/PausableUpgradeable.sol` | Reviewed file and commit citation still needed. |
| `pendingOwner()` | `0xe30c3978` | `node_modules/@openzeppelin/contracts-upgradeable/access/Ownable2StepUpgradeable.sol` | Reviewed file and commit citation still needed. |
| `proxiableUUID()` | `0x52d1902d` | `node_modules/@openzeppelin/contracts/proxy/utils/UUPSUpgradeable.sol` | OpenZeppelin v5.6 Audit, PDF page 6, Scope. Same normalized defining source at `68e4095c1de9`. [Evidence](./openzeppelin-library-scope.json). |
| `renounceOwnership()` | `0x715018a6` | `src/contracts/FeeManager.sol` | Reviewed file and commit citation still needed. |
| `renounceRole(bytes32,address)` | `0x36568abe` | `src/contracts/FeeManager.sol` | Reviewed file and commit citation still needed. |
| `revokeRole(bytes32,address)` | `0xd547741f` | `src/contracts/FeeManager.sol` | Reviewed file and commit citation still needed. |
| `setFeeCollectionAddress(address)` | `0xb8cc76fb` | `src/access/WithFeeCollectionAddress.sol` | Reviewed file and commit citation still needed. |
| `setTrustedQuoteSigner(address,bool)` | `0x50cbb666` | `src/access/WithTrustedQuoteSigners.sol` | Reviewed file and commit citation still needed. |
| `sumFees(((string,bytes32,uint256)[],uint256,address,uint256,bytes),string[])` | `0x8bec544e` | `src/contracts/FeeManager.sol` | Reviewed file and commit citation still needed. |
| `sumFees(bytes,string[])` | `0x4210feac` | `src/contracts/FeeManager.sol` | Reviewed file and commit citation still needed. |
| `supportsInterface(bytes4)` | `0x01ffc9a7` | `node_modules/@openzeppelin/contracts-upgradeable/access/AccessControlUpgradeable.sol` | Reviewed file and commit citation still needed. |
| `transferOwnership(address)` | `0xf2fde38b` | `node_modules/@openzeppelin/contracts-upgradeable/access/Ownable2StepUpgradeable.sol` | Reviewed file and commit citation still needed. |
| `unpause()` | `0x3f4ba83a` | `src/contracts/FeeManager.sol` | Reviewed file and commit citation still needed. |
| `upgradeToAndCall(address,bytes)` | `0x4f1ef286` | `node_modules/@openzeppelin/contracts/proxy/utils/UUPSUpgradeable.sol` | OpenZeppelin v5.6 Audit, PDF page 6, Scope. Same normalized defining source at `68e4095c1de9`. [Evidence](./openzeppelin-library-scope.json). |
| `usdcBlacklist()` | `0xf832618a` | `src/contracts/FeeManager.sol` | Reviewed file and commit citation still needed. |
