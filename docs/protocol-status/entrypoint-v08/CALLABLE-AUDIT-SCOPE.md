# Callable audit scope for ERC-4337 EntryPoint v0.8

Ethereum mainnet at block **26,392,435**. Each row records the defining file where it was resolved, the report citation where it was established, and the deployed-source comparison.

These observations are the evidence for the draft scope. The published four-status catalog and its verification gates are tracked in [STATUS.md](./STATUS.md).

**59 listed callable entries**, including 25 with a defining-file report citation.

## Simple7702Account

`0x4Cd241E8d1510e30b2076397afc7508Ae59C66c9`

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `entryPoint()` | `0xb0d691fe` | `contracts/accounts/Simple7702Account.sol` | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `execute(address,uint256,bytes)` | `0xb61d27f6` | `contracts/core/BaseAccount.sol` | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `executeBatch((address,uint256,bytes)[])` | `0x34fcd5be` | `contracts/core/BaseAccount.sol` | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `fallback` | `fallback` | `contracts/accounts/Simple7702Account.sol` | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `getNonce()` | `0xd087d288` | `contracts/core/BaseAccount.sol` | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `isValidSignature(bytes32,bytes)` | `0x1626ba7e` | `contracts/accounts/Simple7702Account.sol` | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `onERC1155BatchReceived(address,address,uint256[],uint256[],bytes)` | `0xbc197c81` | `@openzeppelin/contracts/token/ERC1155/utils/ERC1155Holder.sol` | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `onERC1155Received(address,address,uint256,uint256,bytes)` | `0xf23a6e61` | `@openzeppelin/contracts/token/ERC1155/utils/ERC1155Holder.sol` | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `onERC721Received(address,address,uint256,bytes)` | `0x150b7a02` | `@openzeppelin/contracts/token/ERC721/utils/ERC721Holder.sol` | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `receive` | `receive` | `contracts/accounts/Simple7702Account.sol` | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `supportsInterface(bytes4)` | `0x01ffc9a7` | `contracts/accounts/Simple7702Account.sol` | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `validateUserOp((address,uint256,bytes,bytes,bytes32,uint256,bytes32,bytes,bytes),bytes32,uint256)` | `0x19822f7c` | `contracts/core/BaseAccount.sol` | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |

## SimpleAccountFactory

`0x13E9ed32155810FDbd067D4522C492D6f68E5944`

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `accountImplementation()` | `0x11464fbe` | `contracts/accounts/SimpleAccountFactory.sol` | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `createAccount(address,uint256)` | `0x5fbfb9cf` | `contracts/accounts/SimpleAccountFactory.sol` | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `getAddress(address,uint256)` | `0x8cb84e18` | `contracts/accounts/SimpleAccountFactory.sol` | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `senderCreator()` | `0x09ccb880` | `contracts/accounts/SimpleAccountFactory.sol` | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |

## EntryPoint

`0x4337084D9E255Ff0702461CF8895CE9E3b5Ff108`

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `addStake(uint32)` | `0x0396cb60` | `contracts/core/StakeManager.sol` | [Spearbit, PDF p. 10](https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf). Defining file matches the follow-up review commit. |
| `balanceOf(address)` | `0x70a08231` | `contracts/core/StakeManager.sol` | [Spearbit, PDF p. 10](https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf). Defining file matches the follow-up review commit. |
| `delegateAndRevert(address,bytes)` | `0x850aaf62` | `contracts/core/EntryPoint.sol` | [Spearbit, PDF p. 7](https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf). Defining file matches the follow-up review commit. |
| `depositTo(address)` | `0xb760faf9` | `contracts/core/StakeManager.sol` | [Spearbit, PDF p. 10](https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf). Defining file matches the follow-up review commit. |
| `eip712Domain()` | `0x84b0196e` | `@openzeppelin/contracts/utils/cryptography/EIP712.sol` | [OpenZeppelin v5.0, PDF p. 7](https://github.com/OpenZeppelin/openzeppelin-contracts/blob/acd4ff74de833399287ed6b31b4debf6b2b35527/audits/2023-10-v5.0.pdf). Defining file differs from the reviewed commit. |
| `getDepositInfo(address)` | `0x5287ce12` | `contracts/core/StakeManager.sol` | [Spearbit, PDF p. 10](https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf). Defining file matches the follow-up review commit. |
| `getDomainSeparatorV4()` | `0x13c65a6e` | `contracts/core/EntryPoint.sol` | [Spearbit, PDF p. 7](https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf). Defining file matches the follow-up review commit. |
| `getNonce(address,uint192)` | `0x35567e1a` | `contracts/core/NonceManager.sol` | [Spearbit, PDF p. 18](https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf). Defining file matches the follow-up review commit. |
| `getPackedUserOpTypeHash()` | `0x154e58dc` | `contracts/core/EntryPoint.sol` | [Spearbit, PDF p. 7](https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf). Defining file matches the follow-up review commit. |
| `getSenderAddress(bytes)` | `0x9b249f69` | `contracts/core/EntryPoint.sol` | [Spearbit, PDF p. 7](https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf). Defining file matches the follow-up review commit. |
| `getUserOpHash((address,uint256,bytes,bytes,bytes32,uint256,bytes32,bytes,bytes))` | `0x22cdde4c` | `contracts/core/EntryPoint.sol` | [Spearbit, PDF p. 7](https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf). Defining file matches the follow-up review commit. |
| `handleAggregatedOps(((address,uint256,bytes,bytes,bytes32,uint256,bytes32,bytes,bytes)[],address,bytes)[],address)` | `0xdbed18e0` | `contracts/core/EntryPoint.sol` | [Spearbit, PDF p. 7](https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf). Defining file matches the follow-up review commit. |
| `handleOps((address,uint256,bytes,bytes,bytes32,uint256,bytes32,bytes,bytes)[],address)` | `0x765e827f` | `contracts/core/EntryPoint.sol` | [Spearbit, PDF p. 7](https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf). Defining file matches the follow-up review commit. |
| `incrementNonce(uint192)` | `0x0bd28e3b` | `contracts/core/NonceManager.sol` | [Spearbit, PDF p. 18](https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf). Defining file matches the follow-up review commit. |
| `innerHandleOp(bytes,((address,uint256,uint256,uint256,uint256,uint256,uint256,address,uint256,uint256),bytes32,uint256,uint256,uint256),bytes)` | `0x0042dc53` | `contracts/core/EntryPoint.sol` | [Spearbit, PDF p. 7](https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf). Defining file matches the follow-up review commit. |
| `nonceSequenceNumber(address,uint192)` | `0x1b2e01b8` | `contracts/core/NonceManager.sol` | [Spearbit, PDF p. 18](https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf). Defining file matches the follow-up review commit. |
| `receive` | `receive` | `contracts/core/StakeManager.sol` | [Spearbit, PDF p. 10](https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf). Defining file matches the follow-up review commit. |
| `senderCreator()` | `0x09ccb880` | `contracts/core/EntryPoint.sol` | [Spearbit, PDF p. 7](https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf). Defining file matches the follow-up review commit. |
| `supportsInterface(bytes4)` | `0x01ffc9a7` | `contracts/core/EntryPoint.sol` | [Spearbit, PDF p. 7](https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf). Defining file matches the follow-up review commit. |
| `unlockStake()` | `0xbb9fe6bf` | `contracts/core/StakeManager.sol` | [Spearbit, PDF p. 10](https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf). Defining file matches the follow-up review commit. |
| `withdrawStake(address)` | `0xc23a5cea` | `contracts/core/StakeManager.sol` | [Spearbit, PDF p. 10](https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf). Defining file matches the follow-up review commit. |
| `withdrawTo(address,uint256)` | `0x205c2878` | `contracts/core/StakeManager.sol` | [Spearbit, PDF p. 10](https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf). Defining file matches the follow-up review commit. |

## EntryPoint senderCreator

`0x449ed7c3e6fee6a97311d4b55475df59c44add33`

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `createSender(bytes)` | `0x570e1a36` | `contracts/core/SenderCreator.sol` | [Spearbit, PDF p. 22](https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf). Defining file matches the follow-up review commit. |
| `entryPoint()` | `0xb0d691fe` | `contracts/core/SenderCreator.sol` | [Spearbit, PDF p. 22](https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf). Defining file matches the follow-up review commit. |
| `initEip7702Sender(address,bytes)` | `0xc09ad0d9` | `contracts/core/SenderCreator.sol` | [Spearbit, PDF p. 22](https://github.com/eth-infinitism/account-abstraction/blob/1c6b669d0eea734e09a87e095ba15e076151718a/audits/SpearBit%20Account%20Abstraction%20Security%20Review%20-%20Mar%202025.pdf). Defining file matches the follow-up review commit. |

## SimpleAccount implementation

`0x28426d752372d68d34340bd94390950dce3c9ec3`

The callable list comes from the registry ABI. Defining-file assignment remains open.

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `addDeposit()` | `0x4a58db19` | Defining source not yet assigned. | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `entryPoint()` | `0xb0d691fe` | Defining source not yet assigned. | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `execute(address,uint256,bytes)` | `0xb61d27f6` | Defining source not yet assigned. | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `executeBatch((address,uint256,bytes)[])` | `0x34fcd5be` | Defining source not yet assigned. | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `getDeposit()` | `0xc399ec88` | Defining source not yet assigned. | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `getNonce()` | `0xd087d288` | Defining source not yet assigned. | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `initialize(address)` | `0xc4d66de8` | Defining source not yet assigned. | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `onERC1155BatchReceived(address,address,uint256[],uint256[],bytes)` | `0xbc197c81` | Defining source not yet assigned. | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `onERC1155Received(address,address,uint256,uint256,bytes)` | `0xf23a6e61` | Defining source not yet assigned. | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `onERC721Received(address,address,uint256,bytes)` | `0x150b7a02` | Defining source not yet assigned. | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `owner()` | `0x8da5cb5b` | Defining source not yet assigned. | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `proxiableUUID()` | `0x52d1902d` | Defining source not yet assigned. | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `receive` | `receive` | Defining source not yet assigned. | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `supportsInterface(bytes4)` | `0x01ffc9a7` | Defining source not yet assigned. | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `UPGRADE_INTERFACE_VERSION()` | `0xad3cb1cc` | Defining source not yet assigned. | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `upgradeToAndCall(address,bytes)` | `0x4f1ef286` | Defining source not yet assigned. | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `validateUserOp((address,uint256,bytes,bytes,bytes32,uint256,bytes32,bytes,bytes),bytes32,uint256)` | `0x19822f7c` | Defining source not yet assigned. | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
| `withdrawDepositTo(address,uint256)` | `0x4d44560d` | Defining source not yet assigned. | Outside the EntryPoint and SenderCreator scope. Separate account or factory evidence required. |
