# Circle CCTP V2

Slot #76. Ethereum mainnet only. Pinned block 26,392,435.

## State (2026-12-09)

- Catalog build: `data/catalog/circle-cctp-v2-53299c1e1b1f21a9.json`, config `scripts/catalog-sources/circle-cctp-v2.json`.
  10 contracts, 155 callables. Sourcify `exact_match` for all 10; runtime and every route read agree on drpc and mevblocker
  (`data/catalog/pinned-state-circle-cctp-v2-2026-12-09.json`, 37 reads).
- Statuses, as computed by the website's `explorerSummaries()`:

| Status | Callables |
| --- | ---: |
| Audited, same code | 105 |
| Audited earlier version, code changed | 0 |
| Audit found, code not confirmed | 0 |
| No report found yet | 50 |
| Not checked | 0 |

- `npm run manifest`, `npm run check` and `npm run verify` pass. Site check (`explorerSummaries()`, vitest, one run) shows `not-checked: 0`.
- **Open:** FeeTaker (see below). It has no verified source, so it is not in the build.

## Official deployment list

Circle developer docs, [CCTP contract addresses](https://developers.circle.com/cctp/references/contract-addresses), Mainnet
contract addresses, Ethereum domain 0 (page read 2026-12-08 and re-read 2026-12-09, sha256 of the 2026-12-08 snapshot
`7f036b0f5175352354d5e95d09bc81572bd1cbb11ada9a0217b989f2cd9c8b34`). Cross-checked with
circlefin/evm-cctp-contracts at `a92a2b4e7e6ef99bf0b05dca71780f5ec190e729` (see `official-source-reconciliation.json`).

| Listed / reached | Address | In build as | Source |
| --- | --- | --- | --- |
| TokenMessengerV2 (listed) | `0x28b5a0e9C621a5BadaA536219b3a228C8168cf5d` | `cctp-token-messenger-v2` (AdminUpgradableProxy) | Sourcify exact_match |
| implementation | `0x555e272506c06e7e559d57418563742afe363ec8` | `cctp-token-messenger-v2-implementation` | Sourcify exact_match |
| TokenMessengerWithFees (listed) | `0x71f54F818671cD0D7ea140Da213e5C8b5C92a408` | `cctp-token-messenger-with-fees` (ERC1967Proxy) | Sourcify exact_match |
| implementation | `0x5fb936acceadbe82e1474cbda0a44cf5a600210f` | `cctp-token-messenger-with-fees-implementation` | Sourcify exact_match |
| MessageTransmitterV2 (listed) | `0x81D40F21F12A8F0E3252Bccb954D722d4c464B64` | `cctp-message-transmitter-v2` (AdminUpgradableProxy) | Sourcify exact_match |
| implementation | `0xa30c41865729c248067704d4db9f38385cbe1186` | `cctp-message-transmitter-v2-implementation` | Sourcify exact_match |
| TokenMinterV2 (listed) | `0xfd78EE919681417d192449715b2594ab58f5D002` | `cctp-token-minter-v2` | Sourcify exact_match |
| MessageV2 (listed) | `0xec546b6B005471ECf012e5aF77FBeC07e0FD8f78` | `cctp-message-v2` (runs AddressUtilsExternal) | Sourcify exact_match |
| FeeManager proxy (TokenMessengerWithFees.feeManager()) | `0x88e0fee76fe71f467009dfddcfa759ddc6b1a575` | `cctp-fee-manager` | Sourcify exact_match |
| FeeManager implementation | `0x3efbd12c6be0f0603f144b86097922230af89157` | `cctp-fee-manager-implementation` | Sourcify exact_match |
| FeeTaker proxy (FeeManager.feeTaker()) | `0xf992efcb5fa2ed7cb48310d9dd8cb4ce5fb7ddc9` | **not included (open)** | Sourcify 404; Blockscout partial verification (ERC1967Proxy) only |
| FeeTaker implementation | `0xca4c8d4ec3e5f3eeb5083a8533030e8a12c38de7` | **not included (open)** | Sourcify 404; Blockscout no source; Etherscan unverified |
| USDC (minter local token, FeeManager.usdcBlacklist()) | `0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48` | not included | separate Circle product, external call |
| FeeManager.feeCollectionAddress() | `0x171546b665904adb7647429939614b5d6a254a6e` | not included | no code (account) |
| Proxy admins of TokenMessengerV2 / MessageTransmitterV2 | `0xa820a620…bc49`, `0xb7569e9e…2258` | not included | no code (accounts) |

The `notIncluded` list of the config carries the same items and reasons; the catalog shows them in its limitations.

## FeeTaker (open)

Re-checked read-only on 2026-12-09: `https://sourcify.dev/server/v2/contract/1/<address>` answers 404 for both addresses;
Blockscout (`eth.blockscout.com/api/v2/smart-contracts/<address>`) reports the proxy as partially verified ERC1967Proxy and
holds no source for the implementation. circlefin/fee-orchestrator-contracts (release-2026-10-19T222918, `aaffb067`)
publishes only `src/interfaces/IFeeTaker.sol`. Without verified source the FeeTaker callables cannot be inventoried or
given a status. Closing this needs Circle (or anyone with the source) to verify the implementation; we made no submission.

## Audit reports used

| Report | sha256 | Scope quote | Reviewed commit |
| --- | --- | --- | --- |
| ChainSecurity, Code Assessment of the CCTP V2 Smart Contracts, March 24, 2025 ([pdf](https://www.chainsecurity.com/reports/Circle/ChainSecurity_Circle_CCTPV2_Audit.pdf)) | `6fe58bd8970eafc17d3ccd21a098372de250a42714ff8fcbf33fdc84f2164b56` | PDF page 5, Scope file list (`v2/TokenMessengerV2.sol`, `proxy/AdminUpgradableProxy.sol`, `roles/Ownable.sol (only diff with previously audited commit)`, …) | `7d703109a2cfcb3f76375fef5f1a97f03c447b94` ("2 20 Jan 2025 … Final Version", page 5; e.g. CS-EVM-CCTP2-011 "Code corrected: Version 2", page 18) |
| OtterSec, EVM CCTP Public Security Assessment, December 19, 2024 ([pdf](https://6778953.fs1.hubspotusercontent-na1.net/hubfs/6778953/PDFs/public_evm_cctp_audit_final%20(2).pdf)) | `6213097e86951acff8d1f4213bbf8002b5dd62674994b250a133dbb963b71c0e` | PDF page 3: "This audit was performed against 5ee9bbd up to 7d70310." (repository circlefin/evm-cctp-contracts-private, program cctp-v2) | `7d703109a2cf…` (public in circlefin/evm-cctp-contracts) |
| OpenZeppelin Contracts v5.6 Audit ([pdf](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits/2026-02-v5.6.pdf)) | `15249a5439c42a2e4805d742bbc462a61ddfe579c6dbf18abb4f543505f8e80b` | PDF page 6: `Proxy.sol`, `UUPSUpgradeable.sol` under contracts/proxy | `68e4095c1de9853ae264852178c4466a3046323e` (v5.6.0-rc.1) |

Every Circle CCTP defining file was fetched at `7d703109a2cf` and is byte-identical to the deployed Sourcify file
(TokenMessengerV2.sol and BaseTokenMessenger.sol differ from the later 2.3 "Min Fee Feature" commit `2f9a2ba9` of the April 2025
ChainSecurity report, so the deployed TokenMessengerV2 is version 2.2 / 7d70310). The two OpenZeppelin 5.x files are byte-identical
to `68e4095`. No file needed a `source-differs` ruling.

Reviewer points:
- Seven files carry ChainSecurity's qualifier "(only diff with previously audited commit)" (roles/Attestable, Ownable,
  Ownable2Step, Pausable, Rescuable, TokenController and TokenMinter.sol: 53 callables). They are credited as "Audited, same code"
  because the file is named in scope and the deployed file equals the reviewed commit; the binding note states the qualifier.
- `src/messages/v2/AddressUtilsExternal.sol` (2 callables) is not in ChainSecurity's file list; its credit is OtterSec's
  repository-level scope (basis `scope-folder`).

## No report found yet (50 callables, `full-version-circle-cctp-v2-audit-search.v1.json`)

- Circle Fee Orchestrator files (33): `src/contracts/FeeManager.sol`, `src/access/WithFeeCollectionAddress.sol`,
  `src/access/WithTrustedQuoteSigners.sol`, `src/contracts/TokenMessengerWithFees.sol`. They match circlefin/fee-orchestrator-contracts
  release-2026-10-19T222918 byte for byte, but no public report names them (repo has no audits folder; Circle docs, ChainSecurity,
  OtterSec and Halborn Circle reports and a web search checked).
- OpenZeppelin Contracts Upgradeable files (13): AccessControlUpgradeable, Ownable2StepUpgradeable, OwnableUpgradeable,
  PausableUpgradeable. The OZ 5.0-5.6 release audits list only the non-upgradeable package files.
- OpenZeppelin 3.x `lib/openzeppelin-contracts/contracts/proxy/Proxy.sol` (4: fallback and receive of the two AdminUpgradableProxy
  proxies). OpenZeppelin published no 3.x release audit, and the CCTP reports exclude third-party libraries.

## Earlier receipts in this folder

`pinned-deployments.json`, `pinned-contract-routes.json`, `official-source-reconciliation.json`, `openzeppelin-library-scope.json`,
`messagev2-address-identity.json`, `pinned-dependencies.json`, `source-rebuilds.json` (draft-stage evidence, unchanged).
[CALLABLE-AUDIT-SCOPE.md](./CALLABLE-AUDIT-SCOPE.md) now lists every callable with its final status.
