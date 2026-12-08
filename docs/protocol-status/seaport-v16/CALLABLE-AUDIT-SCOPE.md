# Callable audit scope for Seaport v1.6

Ethereum mainnet at block **26,392,435**. Each row records the defining file where it was resolved, the report citation where it was established, and the deployed-source comparison.

These observations are the evidence for the draft scope. The published four-status catalog and its verification gates are tracked in [STATUS.md](./STATUS.md).

**101 listed callable entries**, including 18 with a defining-file PDF citation and 19 with a pinned contest-scope comparison. The nine deployed Navigator and Validator helpers contribute 23 entries.

## Seaport

`0x0000000000000068F116a894984e2DB1123eB395`

Compiler AST definitions are mapped below. The Sourcify runtime equals the pinned Ethereum runtime.

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `__activateTstore()` | `0x7423eb3c` | `src/lib/ReentrancyGuard.sol` | Named in the [Code4rena v1.2 contest scope](./seaport-v12-audit-scope-comparison.json). The defining file differs from the reviewed source. |
| `cancel((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256)[])` | `0xfd9f1e10` | `src/lib/Consideration.sol` | Named in the [Code4rena v1.2 contest scope](./seaport-v12-audit-scope-comparison.json). The defining file differs from the reviewed source. |
| `fulfillAdvancedOrder(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint120,uint120,bytes,bytes),(uint256,uint8,uint256,uint256,bytes32[])[],bytes32,address)` | `0xe7acab24` | `src/lib/Consideration.sol` | Named in the [Code4rena v1.2 contest scope](./seaport-v12-audit-scope-comparison.json). The defining file differs from the reviewed source. |
| `fulfillAvailableAdvancedOrders(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint120,uint120,bytes,bytes)[],(uint256,uint8,uint256,uint256,bytes32[])[],(uint256,uint256)[][],(uint256,uint256)[][],bytes32,address,uint256)` | `0x87201b41` | `src/lib/Consideration.sol` | Named in the [Code4rena v1.2 contest scope](./seaport-v12-audit-scope-comparison.json). The defining file differs from the reviewed source. |
| `fulfillAvailableOrders(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),bytes)[],(uint256,uint256)[][],(uint256,uint256)[][],bytes32,uint256)` | `0xed98a574` | `src/lib/Consideration.sol` | Named in the [Code4rena v1.2 contest scope](./seaport-v12-audit-scope-comparison.json). The defining file differs from the reviewed source. |
| `fulfillBasicOrder_efficient_6GL6yc((address,uint256,uint256,address,address,address,uint256,uint256,uint8,uint256,uint256,bytes32,uint256,bytes32,bytes32,uint256,(uint256,address)[],bytes))` | `0x00000000` | `src/lib/Consideration.sol` | Named in the [Code4rena v1.2 contest scope](./seaport-v12-audit-scope-comparison.json). The defining file differs from the reviewed source. |
| `fulfillBasicOrder((address,uint256,uint256,address,address,address,uint256,uint256,uint8,uint256,uint256,bytes32,uint256,bytes32,bytes32,uint256,(uint256,address)[],bytes))` | `0xfb0f3ee1` | `src/lib/Consideration.sol` | Named in the [Code4rena v1.2 contest scope](./seaport-v12-audit-scope-comparison.json). The defining file differs from the reviewed source. |
| `fulfillOrder(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),bytes),bytes32)` | `0xb3a34c4c` | `src/lib/Consideration.sol` | Named in the [Code4rena v1.2 contest scope](./seaport-v12-audit-scope-comparison.json). The defining file differs from the reviewed source. |
| `getContractOffererNonce(address)` | `0xa900866b` | `src/lib/Consideration.sol` | Named in the [Code4rena v1.2 contest scope](./seaport-v12-audit-scope-comparison.json). The defining file differs from the reviewed source. |
| `getCounter(address)` | `0xf07ec373` | `src/lib/Consideration.sol` | Named in the [Code4rena v1.2 contest scope](./seaport-v12-audit-scope-comparison.json). The defining file differs from the reviewed source. |
| `getOrderHash((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256))` | `0x79df72bd` | `src/lib/Consideration.sol` | Named in the [Code4rena v1.2 contest scope](./seaport-v12-audit-scope-comparison.json). The defining file differs from the reviewed source. |
| `getOrderStatus(bytes32)` | `0x46423aa7` | `src/lib/Consideration.sol` | Named in the [Code4rena v1.2 contest scope](./seaport-v12-audit-scope-comparison.json). The defining file differs from the reviewed source. |
| `incrementCounter()` | `0x5b34b966` | `src/lib/Consideration.sol` | Named in the [Code4rena v1.2 contest scope](./seaport-v12-audit-scope-comparison.json). The defining file differs from the reviewed source. |
| `information()` | `0xf47b7740` | `src/lib/Consideration.sol` | Named in the [Code4rena v1.2 contest scope](./seaport-v12-audit-scope-comparison.json). The defining file differs from the reviewed source. |
| `matchAdvancedOrders(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint120,uint120,bytes,bytes)[],(uint256,uint8,uint256,uint256,bytes32[])[],((uint256,uint256)[],(uint256,uint256)[])[],address)` | `0xf2d12b12` | `src/lib/Consideration.sol` | Named in the [Code4rena v1.2 contest scope](./seaport-v12-audit-scope-comparison.json). The defining file differs from the reviewed source. |
| `matchOrders(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),bytes)[],((uint256,uint256)[],(uint256,uint256)[])[])` | `0xa8174404` | `src/lib/Consideration.sol` | Named in the [Code4rena v1.2 contest scope](./seaport-v12-audit-scope-comparison.json). The defining file differs from the reviewed source. |
| `name()` | `0x06fdde03` | `src/lib/Consideration.sol` | Named in the [Code4rena v1.2 contest scope](./seaport-v12-audit-scope-comparison.json). The defining file differs from the reviewed source. |
| `receive` | `receive` | `src/lib/Consideration.sol` | Named in the [Code4rena v1.2 contest scope](./seaport-v12-audit-scope-comparison.json). The defining file differs from the reviewed source. |
| `validate(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),bytes)[])` | `0x88147732` | `src/lib/Consideration.sol` | Named in the [Code4rena v1.2 contest scope](./seaport-v12-audit-scope-comparison.json). The defining file differs from the reviewed source. |

## ConduitController

`0x00000000F9490004C11Cef243f5400493c00Ad63`

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `acceptOwnership(address)` | `0x51710e45` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). The defining file differs from the fuzz-tested commit. Its normalized statements match the [Code4rena v1.2 contest file](./seaport-v12-audit-scope-comparison.json), which was scoped with a v1.2 channel assumption. |
| `cancelOwnershipTransfer(address)` | `0x7b37e561` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). The defining file differs from the fuzz-tested commit. Its normalized statements match the [Code4rena v1.2 contest file](./seaport-v12-audit-scope-comparison.json), which was scoped with a v1.2 channel assumption. |
| `createConduit(bytes32,address)` | `0x794593bc` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). The defining file differs from the fuzz-tested commit. Its normalized statements match the [Code4rena v1.2 contest file](./seaport-v12-audit-scope-comparison.json), which was scoped with a v1.2 channel assumption. |
| `getChannel(address,uint256)` | `0x027cc764` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). The defining file differs from the fuzz-tested commit. Its normalized statements match the [Code4rena v1.2 contest file](./seaport-v12-audit-scope-comparison.json), which was scoped with a v1.2 channel assumption. |
| `getChannels(address)` | `0x8b9e028b` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). The defining file differs from the fuzz-tested commit. Its normalized statements match the [Code4rena v1.2 contest file](./seaport-v12-audit-scope-comparison.json), which was scoped with a v1.2 channel assumption. |
| `getChannelStatus(address,address)` | `0x33bc8572` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). The defining file differs from the fuzz-tested commit. Its normalized statements match the [Code4rena v1.2 contest file](./seaport-v12-audit-scope-comparison.json), which was scoped with a v1.2 channel assumption. |
| `getConduit(bytes32)` | `0x6e9bfd9f` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). The defining file differs from the fuzz-tested commit. Its normalized statements match the [Code4rena v1.2 contest file](./seaport-v12-audit-scope-comparison.json), which was scoped with a v1.2 channel assumption. |
| `getConduitCodeHashes()` | `0x0a96ad39` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). The defining file differs from the fuzz-tested commit. Its normalized statements match the [Code4rena v1.2 contest file](./seaport-v12-audit-scope-comparison.json), which was scoped with a v1.2 channel assumption. |
| `getKey(address)` | `0x93790f44` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). The defining file differs from the fuzz-tested commit. Its normalized statements match the [Code4rena v1.2 contest file](./seaport-v12-audit-scope-comparison.json), which was scoped with a v1.2 channel assumption. |
| `getPotentialOwner(address)` | `0x906c87cc` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). The defining file differs from the fuzz-tested commit. Its normalized statements match the [Code4rena v1.2 contest file](./seaport-v12-audit-scope-comparison.json), which was scoped with a v1.2 channel assumption. |
| `getTotalChannels(address)` | `0x4e3f9580` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). The defining file differs from the fuzz-tested commit. Its normalized statements match the [Code4rena v1.2 contest file](./seaport-v12-audit-scope-comparison.json), which was scoped with a v1.2 channel assumption. |
| `ownerOf(address)` | `0x14afd79e` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). The defining file differs from the fuzz-tested commit. Its normalized statements match the [Code4rena v1.2 contest file](./seaport-v12-audit-scope-comparison.json), which was scoped with a v1.2 channel assumption. |
| `transferOwnership(address,address)` | `0x6d435421` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). The defining file differs from the fuzz-tested commit. Its normalized statements match the [Code4rena v1.2 contest file](./seaport-v12-audit-scope-comparison.json), which was scoped with a v1.2 channel assumption. |
| `updateChannel(address,address,bool)` | `0x13ad9cab` | `contracts/conduit/ConduitController.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). The defining file differs from the fuzz-tested commit. Its normalized statements match the [Code4rena v1.2 contest file](./seaport-v12-audit-scope-comparison.json), which was scoped with a v1.2 channel assumption. |

## SeaportValidator

`0x00e5F120f500006757E984F1DED400fc00370000`

Compiler AST definitions are mapped below. The Sourcify runtime equals the pinned Ethereum runtime.

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `checkInterface(address,bytes4)` | `0x61af055d` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `CONTRACT_OFFERER_INTERFACE_ID()` | `0x73d8ab30` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `ERC1155_INTERFACE_ID()` | `0x2ca069a5` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `ERC20_INTERFACE_ID()` | `0x0234cb0b` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `ERC721_INTERFACE_ID()` | `0x59f4a907` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `getApprovalAddress(bytes32,address)` | `0x772fc56c` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `getMerkleProof(uint256[],uint256)` | `0x4710042e` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `getMerkleRoot(uint256[])` | `0x83f4127a` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `isPaymentToken(uint8)` | `0xb0517ff2` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `isValidConduit(bytes32,address)` | `0x3d1c8a23` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `isValidOrder(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),bytes),address)` | `0x157b7e17` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `isValidOrderWithConfiguration((address,address,uint256,bool,bool,uint256,uint256),((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),bytes))` | `0xcfec3dff` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `isValidZone((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256))` | `0xb0cedcb4` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `sortMerkleTokens(uint256[])` | `0x2f5d94d7` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `validateConsiderationItem((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint256,address)` | `0x50b613bf` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `validateConsiderationItemParameters((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint256,address)` | `0x272b2ec1` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `validateConsiderationItems((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),address)` | `0x6bb89fc3` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `validateContractOfferer(address)` | `0x0f27ba8c` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `validateOfferItem((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint256,address)` | `0x20c35eca` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `validateOfferItemApprovalAndBalance((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint256,address)` | `0x666eff38` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `validateOfferItemParameters((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint256,address)` | `0x26fa0f89` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `validateOfferItems((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),address)` | `0x198380d0` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `validateOrderStatus((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),address)` | `0x7e747741` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `validateOrderWithZone((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),(bytes32,address,address,(uint8,address,uint256,uint256)[],(uint8,address,uint256,uint256,address)[],bytes,bytes32[],uint256,uint256,bytes32))` | `0x86250b33` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `validateSignature(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),bytes),address)` | `0x3b33d7e6` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `validateSignatureWithCounter(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),bytes),uint256,address)` | `0x377d77ac` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `validateStrictLogic((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),address,uint256,bool)` | `0xde6fe090` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `validateTime((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint256,uint256)` | `0x50f9cb63` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `verifyMerkleProof(bytes32,bytes32[],uint256)` | `0x26affb00` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |
| `ZONE_INTERFACE_ID()` | `0x638430f0` | `contracts/helpers/order-validator/SeaportValidator.sol` | Reviewed file and commit citation still needed. |

## SeaportNavigator

`0x0000f00000627D293Ab4Dfb40082001724dB006F`

The official historical source rebuilt to the exact creation bytecode and matched the pinned runtime outside the compiler-reported immutable fields.

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `criteriaHelper()` | `0x8ead90e9` | `contracts/helpers/navigator/SeaportNavigator.sol` | Reviewed file and commit citation still needed. |
| `criteriaProof(uint256[],uint256)` | `0x0547a94f` | `contracts/helpers/navigator/SeaportNavigator.sol` | Reviewed file and commit citation still needed. |
| `criteriaRoot(uint256[])` | `0xd439baa8` | `contracts/helpers/navigator/SeaportNavigator.sol` | Reviewed file and commit citation still needed. |
| `executionsHelper()` | `0x3ced3f7a` | `contracts/helpers/navigator/SeaportNavigator.sol` | Reviewed file and commit citation still needed. |
| `fulfillmentsHelper()` | `0x24618571` | `contracts/helpers/navigator/SeaportNavigator.sol` | Reviewed file and commit citation still needed. |
| `helpers(uint256)` | `0x8e7d36dc` | `contracts/helpers/navigator/SeaportNavigator.sol` | Reviewed file and commit citation still needed. |
| `orderDetailsHelper()` | `0x46a0ec20` | `contracts/helpers/navigator/SeaportNavigator.sol` | Reviewed file and commit citation still needed. |
| `prepare((address,address,((address,address,(uint8,address,uint256,uint256,uint256,uint256[])[],(uint8,address,uint256,uint256,uint256,address,uint256[])[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint120,uint120,bytes,bytes)[],address,address,uint256,uint256,bytes32,uint256,(uint8,uint8,uint8),(uint256,uint8,uint256,uint256,bytes32[])[],bool))` | `0x7dc86c20` | `contracts/helpers/navigator/SeaportNavigator.sol` | Reviewed file and commit citation still needed. |
| `requestValidator()` | `0x5cf6b6d0` | `contracts/helpers/navigator/SeaportNavigator.sol` | Reviewed file and commit citation still needed. |
| `suggestedActionHelper()` | `0x1fc01662` | `contracts/helpers/navigator/SeaportNavigator.sol` | Reviewed file and commit citation still needed. |
| `validatorHelper()` | `0x055b49cd` | `contracts/helpers/navigator/SeaportNavigator.sol` | Reviewed file and commit citation still needed. |

## Conduit (runtime shared by 48 instances)

`0x5bc94f0d1b9d9580155b21b8703fd10b2c33225d`

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `execute((uint8,address,address,address,uint256,uint256)[])` | `0x4ce34aa2` | `contracts/conduit/Conduit.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). Defining file differs from the fuzz-tested commit. |
| `executeBatch1155((address,address,address,uint256[],uint256[])[])` | `0x8df25d92` | `contracts/conduit/Conduit.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). Defining file differs from the fuzz-tested commit. |
| `executeWithBatch1155((uint8,address,address,address,uint256,uint256)[],(address,address,address,uint256[],uint256[])[])` | `0x899e104c` | `contracts/conduit/Conduit.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). Defining file differs from the fuzz-tested commit. |
| `updateChannel(address,bool)` | `0xc4e8fcb5` | `contracts/conduit/Conduit.sol` | [Trail of Bits, PDF p. 11](https://github.com/trailofbits/publications/blob/master/reviews/SeaportProtocol.pdf). Defining file differs from the fuzz-tested commit. |

## RequestValidator

`0x1bad6f35eeeb7a3ffc7f03df380408fa1b59b8a8`

Dependency of Navigator. The pinned runtime matched the historical source rebuild outside compiler-reported immutable fields.

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `prepare(((address,address,((address,address,(uint8,address,uint256,uint256,uint256,uint256[])[],(uint8,address,uint256,uint256,uint256,address,uint256[])[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint120,uint120,bytes,bytes)[],address,address,uint256,uint256,bytes32,uint256,(uint8,uint8,uint8),(uint256,uint8,uint256,uint256,bytes32[])[],bool),(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint120,uint120,bytes,bytes)[],(uint256,uint8,uint256,uint256,bytes32[])[],string,bytes,(uint16[],uint16[])[],(address,bytes32,(uint8,address,uint256,uint256)[],(uint8,address,uint256,uint256,address)[],bool,bytes32,uint8)[],(uint256,uint256)[][],(uint256,uint256)[][],((uint256,uint256)[],(uint256,uint256)[])[],(uint256,uint8,uint8)[],(uint256,uint8,uint8)[],((uint8,address,uint256,uint256,address),address,bytes32)[],((uint8,address,uint256,uint256,address),address,bytes32)[],((uint8,address,uint256,uint256,address),address,bytes32)[],((uint8,address,uint256,uint256,address),address,bytes32)[],uint256)))` | `0xc4c5439b` | `contracts/helpers/navigator/lib/RequestValidator.sol` | Reviewed file and commit citation still needed. |

## CriteriaHelper

`0x446abb944515eaacefdd510d0dc9010c26cd6510`

Dependency of Navigator. The pinned runtime matched the historical source rebuild outside compiler-reported immutable fields.

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `prepare(((address,address,((address,address,(uint8,address,uint256,uint256,uint256,uint256[])[],(uint8,address,uint256,uint256,uint256,address,uint256[])[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint120,uint120,bytes,bytes)[],address,address,uint256,uint256,bytes32,uint256,(uint8,uint8,uint8),(uint256,uint8,uint256,uint256,bytes32[])[],bool),(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint120,uint120,bytes,bytes)[],(uint256,uint8,uint256,uint256,bytes32[])[],string,bytes,(uint16[],uint16[])[],(address,bytes32,(uint8,address,uint256,uint256)[],(uint8,address,uint256,uint256,address)[],bool,bytes32,uint8)[],(uint256,uint256)[][],(uint256,uint256)[][],((uint256,uint256)[],(uint256,uint256)[])[],(uint256,uint8,uint8)[],(uint256,uint8,uint8)[],((uint8,address,uint256,uint256,address),address,bytes32)[],((uint8,address,uint256,uint256,address),address,bytes32)[],((uint8,address,uint256,uint256,address),address,bytes32)[],((uint8,address,uint256,uint256,address),address,bytes32)[],uint256)))` | `0xc4c5439b` | `contracts/helpers/navigator/lib/CriteriaHelper.sol` | Reviewed file and commit citation still needed. |

## ValidatorHelper

`0x9a32df76d08982156cb26435e1e92be929b665ab`

Dependency of Navigator. The pinned runtime matched the historical source rebuild outside compiler-reported immutable fields.

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `prepare(((address,address,((address,address,(uint8,address,uint256,uint256,uint256,uint256[])[],(uint8,address,uint256,uint256,uint256,address,uint256[])[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint120,uint120,bytes,bytes)[],address,address,uint256,uint256,bytes32,uint256,(uint8,uint8,uint8),(uint256,uint8,uint256,uint256,bytes32[])[],bool),(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint120,uint120,bytes,bytes)[],(uint256,uint8,uint256,uint256,bytes32[])[],string,bytes,(uint16[],uint16[])[],(address,bytes32,(uint8,address,uint256,uint256)[],(uint8,address,uint256,uint256,address)[],bool,bytes32,uint8)[],(uint256,uint256)[][],(uint256,uint256)[][],((uint256,uint256)[],(uint256,uint256)[])[],(uint256,uint8,uint8)[],(uint256,uint8,uint8)[],((uint8,address,uint256,uint256,address),address,bytes32)[],((uint8,address,uint256,uint256,address),address,bytes32)[],((uint8,address,uint256,uint256,address),address,bytes32)[],((uint8,address,uint256,uint256,address),address,bytes32)[],uint256)))` | `0xc4c5439b` | `contracts/helpers/navigator/lib/ValidatorHelper.sol` | Reviewed file and commit citation still needed. |

## OrderDetailsHelper

`0xa096754b92d7c3e7bc9e288d57fa5d579a50c217`

Dependency of Navigator. The pinned runtime matched the historical source rebuild outside compiler-reported immutable fields.

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `prepare(((address,address,((address,address,(uint8,address,uint256,uint256,uint256,uint256[])[],(uint8,address,uint256,uint256,uint256,address,uint256[])[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint120,uint120,bytes,bytes)[],address,address,uint256,uint256,bytes32,uint256,(uint8,uint8,uint8),(uint256,uint8,uint256,uint256,bytes32[])[],bool),(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint120,uint120,bytes,bytes)[],(uint256,uint8,uint256,uint256,bytes32[])[],string,bytes,(uint16[],uint16[])[],(address,bytes32,(uint8,address,uint256,uint256)[],(uint8,address,uint256,uint256,address)[],bool,bytes32,uint8)[],(uint256,uint256)[][],(uint256,uint256)[][],((uint256,uint256)[],(uint256,uint256)[])[],(uint256,uint8,uint8)[],(uint256,uint8,uint8)[],((uint8,address,uint256,uint256,address),address,bytes32)[],((uint8,address,uint256,uint256,address),address,bytes32)[],((uint8,address,uint256,uint256,address),address,bytes32)[],((uint8,address,uint256,uint256,address),address,bytes32)[],uint256)))` | `0xc4c5439b` | `contracts/helpers/navigator/lib/OrderDetailsHelper.sol` | Reviewed file and commit citation still needed. |

## FulfillmentsHelper

`0x78c3d751740ab5d91c6b7b6e7e14c75e36330fc6`

Dependency of Navigator. The pinned runtime matched the historical source rebuild outside compiler-reported immutable fields.

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `prepare(((address,address,((address,address,(uint8,address,uint256,uint256,uint256,uint256[])[],(uint8,address,uint256,uint256,uint256,address,uint256[])[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint120,uint120,bytes,bytes)[],address,address,uint256,uint256,bytes32,uint256,(uint8,uint8,uint8),(uint256,uint8,uint256,uint256,bytes32[])[],bool),(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint120,uint120,bytes,bytes)[],(uint256,uint8,uint256,uint256,bytes32[])[],string,bytes,(uint16[],uint16[])[],(address,bytes32,(uint8,address,uint256,uint256)[],(uint8,address,uint256,uint256,address)[],bool,bytes32,uint8)[],(uint256,uint256)[][],(uint256,uint256)[][],((uint256,uint256)[],(uint256,uint256)[])[],(uint256,uint8,uint8)[],(uint256,uint8,uint8)[],((uint8,address,uint256,uint256,address),address,bytes32)[],((uint8,address,uint256,uint256,address),address,bytes32)[],((uint8,address,uint256,uint256,address),address,bytes32)[],((uint8,address,uint256,uint256,address),address,bytes32)[],uint256)))` | `0xc4c5439b` | `contracts/helpers/navigator/lib/FulfillmentsHelper.sol` | Reviewed file and commit citation still needed. |

## SuggestedActionHelper

`0xde93a7354b29cb2c00e00caffd63ee28f472d22e`

Dependency of Navigator. The pinned runtime matched the historical source rebuild outside compiler-reported immutable fields.

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `prepare(((address,address,((address,address,(uint8,address,uint256,uint256,uint256,uint256[])[],(uint8,address,uint256,uint256,uint256,address,uint256[])[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint120,uint120,bytes,bytes)[],address,address,uint256,uint256,bytes32,uint256,(uint8,uint8,uint8),(uint256,uint8,uint256,uint256,bytes32[])[],bool),(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint120,uint120,bytes,bytes)[],(uint256,uint8,uint256,uint256,bytes32[])[],string,bytes,(uint16[],uint16[])[],(address,bytes32,(uint8,address,uint256,uint256)[],(uint8,address,uint256,uint256,address)[],bool,bytes32,uint8)[],(uint256,uint256)[][],(uint256,uint256)[][],((uint256,uint256)[],(uint256,uint256)[])[],(uint256,uint8,uint8)[],(uint256,uint8,uint8)[],((uint8,address,uint256,uint256,address),address,bytes32)[],((uint8,address,uint256,uint256,address),address,bytes32)[],((uint8,address,uint256,uint256,address),address,bytes32)[],((uint8,address,uint256,uint256,address),address,bytes32)[],uint256)))` | `0xc4c5439b` | `contracts/helpers/navigator/lib/SuggestedActionHelper.sol` | Reviewed file and commit citation still needed. |

## ExecutionsHelper

`0x31646e76b107877912e85f0b931dfd833952c774`

Dependency of Navigator. The pinned runtime matched the historical source rebuild outside compiler-reported immutable fields.

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `prepare(((address,address,((address,address,(uint8,address,uint256,uint256,uint256,uint256[])[],(uint8,address,uint256,uint256,uint256,address,uint256[])[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint120,uint120,bytes,bytes)[],address,address,uint256,uint256,bytes32,uint256,(uint8,uint8,uint8),(uint256,uint8,uint256,uint256,bytes32[])[],bool),(((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint120,uint120,bytes,bytes)[],(uint256,uint8,uint256,uint256,bytes32[])[],string,bytes,(uint16[],uint16[])[],(address,bytes32,(uint8,address,uint256,uint256)[],(uint8,address,uint256,uint256,address)[],bool,bytes32,uint8)[],(uint256,uint256)[][],(uint256,uint256)[][],((uint256,uint256)[],(uint256,uint256)[])[],(uint256,uint8,uint8)[],(uint256,uint8,uint8)[],((uint8,address,uint256,uint256,address),address,bytes32)[],((uint8,address,uint256,uint256,address),address,bytes32)[],((uint8,address,uint256,uint256,address),address,bytes32)[],((uint8,address,uint256,uint256,address),address,bytes32)[],uint256)))` | `0xc4c5439b` | `contracts/helpers/navigator/lib/ExecutionsHelper.sol` | Reviewed file and commit citation still needed. |

## ReadOnlyOrderValidator

`0x5345fc1b72e68c88e14132374dd104cbf103e1a9`

Dependency of Validator. The pinned runtime matched the historical source rebuild outside compiler-reported immutable fields.

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `canValidate(address,((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),bytes)[])` | `0x75090638` | `contracts/helpers/order-validator/lib/ReadOnlyOrderValidator.sol` | Reviewed file and commit citation still needed. |

## SeaportValidatorHelper

`0xb9e372e572a152d905ade5c19bea45ad640460aa`

Dependency of Validator. The pinned runtime matched the historical source rebuild outside compiler-reported immutable fields.

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `ERC1155_INTERFACE_ID()` | `0x2ca069a5` | `contracts/helpers/order-validator/lib/SeaportValidatorHelper.sol` | Reviewed file and commit citation still needed. |
| `ERC20_INTERFACE_ID()` | `0x0234cb0b` | `contracts/helpers/order-validator/lib/SeaportValidatorHelper.sol` | Reviewed file and commit citation still needed. |
| `ERC721_INTERFACE_ID()` | `0x59f4a907` | `contracts/helpers/order-validator/lib/SeaportValidatorHelper.sol` | Reviewed file and commit citation still needed. |
| `checkInterface(address,bytes4)` | `0x61af055d` | `contracts/helpers/order-validator/lib/SeaportValidatorHelper.sol` | Reviewed file and commit citation still needed. |
| `creatorFeeEngine()` | `0xf11deea6` | `contracts/helpers/order-validator/lib/SeaportValidatorHelper.sol` | Reviewed file and commit citation still needed. |
| `getCreatorFeeInfo(address,uint256,uint256,uint256)` | `0x10941e95` | `contracts/helpers/order-validator/lib/SeaportValidatorHelper.sol` | Reviewed file and commit citation still needed. |
| `getMerkleProof(uint256[],uint256)` | `0x4710042e` | `contracts/helpers/order-validator/lib/SeaportValidatorHelper.sol` | Reviewed file and commit citation still needed. |
| `getMerkleRoot(uint256[])` | `0x83f4127a` | `contracts/helpers/order-validator/lib/SeaportValidatorHelper.sol` | Reviewed file and commit citation still needed. |
| `isPaymentToken(uint8)` | `0xb0517ff2` | `contracts/helpers/order-validator/lib/SeaportValidatorHelper.sol` | Reviewed file and commit citation still needed. |
| `sortMerkleTokens(uint256[])` | `0x2f5d94d7` | `contracts/helpers/order-validator/lib/SeaportValidatorHelper.sol` | Reviewed file and commit citation still needed. |
| `validateConsiderationItem((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint256,address)` | `0x50b613bf` | `contracts/helpers/order-validator/lib/SeaportValidatorHelper.sol` | Reviewed file and commit citation still needed. |
| `validateConsiderationItemParameters((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),uint256,address)` | `0x272b2ec1` | `contracts/helpers/order-validator/lib/SeaportValidatorHelper.sol` | Reviewed file and commit citation still needed. |
| `validateConsiderationItems((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),address)` | `0x6bb89fc3` | `contracts/helpers/order-validator/lib/SeaportValidatorHelper.sol` | Reviewed file and commit citation still needed. |
| `validateStrictLogic((address,address,(uint8,address,uint256,uint256,uint256)[],(uint8,address,uint256,uint256,uint256,address)[],uint8,uint256,uint256,bytes32,uint256,bytes32,uint256),address,uint256,bool)` | `0xde6fe090` | `contracts/helpers/order-validator/lib/SeaportValidatorHelper.sol` | Reviewed file and commit citation still needed. |
| `verifyMerkleProof(bytes32,bytes32[],uint256)` | `0x26affb00` | `contracts/helpers/order-validator/lib/SeaportValidatorHelper.sol` | Reviewed file and commit citation still needed. |
