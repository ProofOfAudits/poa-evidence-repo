# Callable audit scope for Seaport v1.6

Ethereum mainnet at block **26,392,435**. Each row records the defining file where it was resolved, the report citation where it was established, and the deployed-source comparison.

These observations are the evidence for the draft scope. The published four-status catalog and its verification gates are tracked in [STATUS.md](./STATUS.md).

**67 listed callable entries**, including 18 with a defining-file report citation. Full callable definitions remain open for SeaportNavigator.

## Seaport

`0x0000000000000068F116a894984e2DB1123eB395`

The callable list comes from the registry ABI. Defining-file assignment remains open.

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `__activateTstore()` | `0x7423eb3c` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `cancel((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256)[])` | `0xfd9f1e10` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `fulfillAdvancedOrder(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint120,uint120,bytes,bytes),(uint256,uint8,uint256,uint256,bytes32[])[],bytes32,address)` | `0xe7acab24` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `fulfillAvailableAdvancedOrders(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint120,uint120,bytes,bytes)[],(uint256,uint8,uint256,uint256,bytes32[])[],(uint256,uint256)[][],(uint256,uint256)[][],bytes32,address,uint256)` | `0x87201b41` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `fulfillAvailableOrders(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),bytes)[],(uint256,uint256)[][],(uint256,uint256)[][],bytes32,uint256)` | `0xed98a574` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `fulfillBasicOrder_efficient_6GL6yc((address,uint256,uint256,address,address,address,uint256,uint256,uint8,uint256,uint256,bytes32,uint256,bytes32,bytes32,uint256,(uint256,address)[],bytes))` | `0x00000000` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `fulfillBasicOrder((address,uint256,uint256,address,address,address,uint256,uint256,uint8,uint256,uint256,bytes32,uint256,bytes32,bytes32,uint256,(uint256,address)[],bytes))` | `0xfb0f3ee1` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `fulfillOrder(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),bytes),bytes32)` | `0xb3a34c4c` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `getContractOffererNonce(address)` | `0xa900866b` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `getCounter(address)` | `0xf07ec373` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `getOrderHash((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256))` | `0x79df72bd` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `getOrderStatus(bytes32)` | `0x46423aa7` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `incrementCounter()` | `0x5b34b966` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `information()` | `0xf47b7740` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `matchAdvancedOrders(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint120,uint120,bytes,bytes)[],(uint256,uint8,uint256,uint256,bytes32[])[],((uint256,uint256)[],(uint256,uint256)[])[],address)` | `0xf2d12b12` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `matchOrders(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),bytes)[],((uint256,uint256)[],(uint256,uint256)[])[])` | `0xa8174404` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `name()` | `0x06fdde03` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `receive` | `receive` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `validate(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),bytes)[])` | `0x88147732` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |

## ConduitController

`0x00000000F9490004C11Cef243f5400493c00Ad63`

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `acceptOwnership(address)` | `0x51710e45` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). Defining file differs from the fuzz-tested commit. |
| `cancelOwnershipTransfer(address)` | `0x7b37e561` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). Defining file differs from the fuzz-tested commit. |
| `createConduit(bytes32,address)` | `0x794593bc` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). Defining file differs from the fuzz-tested commit. |
| `getChannel(address,uint256)` | `0x027cc764` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). Defining file differs from the fuzz-tested commit. |
| `getChannels(address)` | `0x8b9e028b` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). Defining file differs from the fuzz-tested commit. |
| `getChannelStatus(address,address)` | `0x33bc8572` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). Defining file differs from the fuzz-tested commit. |
| `getConduit(bytes32)` | `0x6e9bfd9f` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). Defining file differs from the fuzz-tested commit. |
| `getConduitCodeHashes()` | `0x0a96ad39` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). Defining file differs from the fuzz-tested commit. |
| `getKey(address)` | `0x93790f44` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). Defining file differs from the fuzz-tested commit. |
| `getPotentialOwner(address)` | `0x906c87cc` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). Defining file differs from the fuzz-tested commit. |
| `getTotalChannels(address)` | `0x4e3f9580` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). Defining file differs from the fuzz-tested commit. |
| `ownerOf(address)` | `0x14afd79e` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). Defining file differs from the fuzz-tested commit. |
| `transferOwnership(address,address)` | `0x6d435421` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). Defining file differs from the fuzz-tested commit. |
| `updateChannel(address,address,bool)` | `0x13ad9cab` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). Defining file differs from the fuzz-tested commit. |

## SeaportValidator

`0x00e5F120f500006757E984F1DED400fc00370000`

The callable list comes from the registry ABI. Defining-file assignment remains open.

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `checkInterface(address,bytes4)` | `0x61af055d` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `CONTRACT_OFFERER_INTERFACE_ID()` | `0x73d8ab30` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `ERC1155_INTERFACE_ID()` | `0x2ca069a5` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `ERC20_INTERFACE_ID()` | `0x0234cb0b` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `ERC721_INTERFACE_ID()` | `0x59f4a907` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `getApprovalAddress(bytes32,address)` | `0x772fc56c` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `getMerkleProof(uint256[],uint256)` | `0x4710042e` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `getMerkleRoot(uint256[])` | `0x83f4127a` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `isPaymentToken(uint8)` | `0xb0517ff2` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `isValidConduit(bytes32,address)` | `0x3d1c8a23` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `isValidOrder(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),bytes),address)` | `0x157b7e17` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `isValidOrderWithConfiguration((address,address,uint256,bool,bool,uint256,uint256),((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),bytes))` | `0xcfec3dff` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `isValidZone((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256))` | `0xb0cedcb4` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `sortMerkleTokens(uint256[])` | `0x2f5d94d7` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `validateConsiderationItem((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint256,address)` | `0x50b613bf` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `validateConsiderationItemParameters((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint256,address)` | `0x272b2ec1` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `validateConsiderationItems((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),address)` | `0x6bb89fc3` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `validateContractOfferer(address)` | `0x0f27ba8c` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `validateOfferItem((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint256,address)` | `0x20c35eca` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `validateOfferItemApprovalAndBalance((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint256,address)` | `0x666eff38` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `validateOfferItemParameters((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint256,address)` | `0x26fa0f89` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `validateOfferItems((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),address)` | `0x198380d0` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `validateOrderStatus((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),address)` | `0x7e747741` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `validateOrderWithZone((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),(bytes32,address,address,(uint8,address,uint256,uint256)[],(uint8,address,uint256,uint256,address)[],bytes,bytes32[],uint256,uint256,bytes32))` | `0x86250b33` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `validateSignature(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),bytes),address)` | `0x3b33d7e6` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `validateSignatureWithCounter(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),bytes),uint256,address)` | `0x377d77ac` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `validateStrictLogic((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),address,uint256,bool)` | `0xde6fe090` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `validateTime((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint256,uint256)` | `0x50f9cb63` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `verifyMerkleProof(bytes32,bytes32[],uint256)` | `0x26affb00` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |
| `ZONE_INTERFACE_ID()` | `0x638430f0` | Defining source not yet assigned. | Reviewed file and commit citation still needed. |

## SeaportNavigator

`0x0000f00000627D293Ab4Dfb40082001724dB006F`

ABI and defining source are unavailable from the checked registries.

## Conduit (runtime shared by 48 instances)

`0x5bc94f0d1b9d9580155b21b8703fd10b2c33225d`

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `execute((uint8,address,address,address,uint256,uint256)[])` | `0x4ce34aa2` | `contracts/conduit/Conduit.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). Defining file differs from the fuzz-tested commit. |
| `executeBatch1155((address,address,address,uint256[],uint256[])[])` | `0x8df25d92` | `contracts/conduit/Conduit.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). Defining file differs from the fuzz-tested commit. |
| `executeWithBatch1155((uint8,address,address,address,uint256,uint256)[],(address,address,address,uint256[],uint256[])[])` | `0x899e104c` | `contracts/conduit/Conduit.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). Defining file differs from the fuzz-tested commit. |
| `updateChannel(address,bool)` | `0xc4e8fcb5` | `contracts/conduit/Conduit.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). Defining file differs from the fuzz-tested commit. |
