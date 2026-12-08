# Callable audit scope for UniswapX V2

Ethereum mainnet at block **26,392,435**. Each row records the defining file where it was resolved, the report citation where it was established, and the deployed-source comparison.

These observations are the evidence for the draft scope. The published four-status catalog and its verification gates are tracked in [STATUS.md](./STATUS.md).

**25 listed callable entries**, including 8 with a defining-file report citation.

## V2DutchOrderReactor

`0x00000011F84B9aa48e5f8aA8B9897600006289Be`

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `execute((bytes,bytes))` | `0x3f62192e` | `src/reactors/BaseReactor.sol` | [Cantina, PDF p. 6](https://github.com/Uniswap/UniswapX/blob/eb7ce077036258b9510b42ad37aa920cf3aaf308/audit/v2/spearbit.pdf). Defining file differs from the reviewed commit. |
| `executeBatch((bytes,bytes)[])` | `0x0d7a16c3` | `src/reactors/BaseReactor.sol` | [Cantina, PDF p. 6](https://github.com/Uniswap/UniswapX/blob/eb7ce077036258b9510b42ad37aa920cf3aaf308/audit/v2/spearbit.pdf). Defining file differs from the reviewed commit. |
| `executeBatchWithCallback((bytes,bytes)[],bytes)` | `0x13fb72c7` | `src/reactors/BaseReactor.sol` | [Cantina, PDF p. 6](https://github.com/Uniswap/UniswapX/blob/eb7ce077036258b9510b42ad37aa920cf3aaf308/audit/v2/spearbit.pdf). Defining file differs from the reviewed commit. |
| `executeWithCallback((bytes,bytes),bytes)` | `0x0d335884` | `src/reactors/BaseReactor.sol` | [Cantina, PDF p. 6](https://github.com/Uniswap/UniswapX/blob/eb7ce077036258b9510b42ad37aa920cf3aaf308/audit/v2/spearbit.pdf). Defining file differs from the reviewed commit. |
| `feeController()` | `0x6999b377` | `src/base/ProtocolFees.sol` | [Cantina, PDF p. 5](https://github.com/Uniswap/UniswapX/blob/eb7ce077036258b9510b42ad37aa920cf3aaf308/audit/v2/spearbit.pdf). Defining file differs from the reviewed commit. |
| `owner()` | `0x8da5cb5b` | `lib/solmate/src/auth/Owned.sol` | The checked Solmate report predates this defining file. [Scope search](./solmate-scope-search.json). |
| `permit2()` | `0x12261ee7` | `src/reactors/BaseReactor.sol` | [Cantina, PDF p. 6](https://github.com/Uniswap/UniswapX/blob/eb7ce077036258b9510b42ad37aa920cf3aaf308/audit/v2/spearbit.pdf). Defining file differs from the reviewed commit. |
| `receive` | `receive` | `src/reactors/BaseReactor.sol` | [Cantina, PDF p. 6](https://github.com/Uniswap/UniswapX/blob/eb7ce077036258b9510b42ad37aa920cf3aaf308/audit/v2/spearbit.pdf). Defining file differs from the reviewed commit. |
| `setProtocolFeeController(address)` | `0x2d771389` | `src/base/ProtocolFees.sol` | [Cantina, PDF p. 5](https://github.com/Uniswap/UniswapX/blob/eb7ce077036258b9510b42ad37aa920cf3aaf308/audit/v2/spearbit.pdf). Defining file differs from the reviewed commit. |
| `transferOwnership(address)` | `0xf2fde38b` | `lib/solmate/src/auth/Owned.sol` | The checked Solmate report predates this defining file. [Scope search](./solmate-scope-search.json). |

## Permit2 (shared dependency)

`0x000000000022D473030F116dDEE9F6B43aC78BA3`

The callable list comes from the registry ABI. Defining-file assignment remains open.

| Callable signature | Selector | Defining file | Audit scope and code comparison |
| --- | --- | --- | --- |
| `allowance(address,address,address)` | `0x927da105` | Defining source not yet assigned. | Shared external dependency. Separate Permit2 evidence required. |
| `approve(address,address,uint160,uint48)` | `0x87517c45` | Defining source not yet assigned. | Shared external dependency. Separate Permit2 evidence required. |
| `DOMAIN_SEPARATOR()` | `0x3644e515` | Defining source not yet assigned. | Shared external dependency. Separate Permit2 evidence required. |
| `invalidateNonces(address,address,uint48)` | `0x65d9723c` | Defining source not yet assigned. | Shared external dependency. Separate Permit2 evidence required. |
| `invalidateUnorderedNonces(uint256,uint256)` | `0x3ff9dcb1` | Defining source not yet assigned. | Shared external dependency. Separate Permit2 evidence required. |
| `lockdown((address,address)[])` | `0xcc53287f` | Defining source not yet assigned. | Shared external dependency. Separate Permit2 evidence required. |
| `nonceBitmap(address,uint256)` | `0x4fe02b44` | Defining source not yet assigned. | Shared external dependency. Separate Permit2 evidence required. |
| `permit(address,((address,uint160,uint48,uint48),address,uint256),bytes)` | `0x2b67b570` | Defining source not yet assigned. | Shared external dependency. Separate Permit2 evidence required. |
| `permit(address,((address,uint160,uint48,uint48)[],address,uint256),bytes)` | `0x2a2d80d1` | Defining source not yet assigned. | Shared external dependency. Separate Permit2 evidence required. |
| `permitTransferFrom(((address,uint256),uint256,uint256),(address,uint256),address,bytes)` | `0x30f28b7a` | Defining source not yet assigned. | Shared external dependency. Separate Permit2 evidence required. |
| `permitTransferFrom(((address,uint256)[],uint256,uint256),(address,uint256)[],address,bytes)` | `0xedd9444b` | Defining source not yet assigned. | Shared external dependency. Separate Permit2 evidence required. |
| `permitWitnessTransferFrom(((address,uint256),uint256,uint256),(address,uint256),address,bytes32,string,bytes)` | `0x137c29fe` | Defining source not yet assigned. | Shared external dependency. Separate Permit2 evidence required. |
| `permitWitnessTransferFrom(((address,uint256)[],uint256,uint256),(address,uint256)[],address,bytes32,string,bytes)` | `0xfe8ec1a7` | Defining source not yet assigned. | Shared external dependency. Separate Permit2 evidence required. |
| `transferFrom((address,address,uint160,address)[])` | `0x0d58b1db` | Defining source not yet assigned. | Shared external dependency. Separate Permit2 evidence required. |
| `transferFrom(address,address,uint160,address)` | `0x36c78516` | Defining source not yet assigned. | Shared external dependency. Separate Permit2 evidence required. |
