# Protocols 91–95

This draft adds five Ethereum protocol builds on top of StakeWise in PR #51. The current catalog contains 95 builds and 100,052 callable entries. The [function inventory](functions.csv) records the deployed address, selector, defining source and report evidence for every new entry.

| Deployment scope | Same code | Earlier version | Code not confirmed | No report found yet | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| CAP governance token and proxy | 1 | 4 | 16 | 0 | 21 |
| 1inch Limit Order Protocol v2 | 1 | 32 | 0 | 0 | 33 |
| Axelar Gas Service and proxy | 0 | 22 | 5 | 7 | 34 |
| ENS .eth Base Registrar | 0 | 15 | 0 | 12 | 27 |
| Optimism L1 Standard Bridge and proxy | 0 | 30 | 0 | 3 | 33 |
| **Total** | **2** | **103** | **21** | **22** | **148** |

Both dRPC and MEV Blocker agreed on 34 pinned reads at Ethereum block 26,392,435, including code and implementation slots. The eight source bundles use Solidity and registry-matched runtimes. The scopes cover the listed deployments. The remaining contracts of each protocol require their own evidence. Audit statuses describe the defining files at cited revisions. Whole-build audit coverage remains unproven.

## Candidate screening

The December 17 [DefiLlama API snapshot](https://api.llama.fi/protocols) contained 1,546 entries with positive Ethereum TVL. CAP ranked 93 at $118.0 million, 1inch Swap ranked 398 at $1.7 million, Axelar ranked 101 at $97.9 million and Optimism Bridge ranked 49 at $426.6 million. The API lists ENS without positive Ethereum TVL. TVL is a protocol-level discovery signal and does not measure the selected contracts.

Chainlink CCIP ranked 26 at $1.18 billion and was deferred because the Ethereum router still needs a public report citing its reviewed revision. For 1inch, the standalone v2 registry address passed verification. The v6 aggregation router exposes a caller-selected delegatecall target. For CAP, the governance token has direct file evidence. The cUSD runtime links VaultLogic, MinterLogic and FractionalReserveLogic and remains outside this batch.

## Audit evidence

- CAP uses Octane's assessment of Token.sol. The defining token source matches 0b67013. OpenZeppelin's 5.0 report supplies separately scoped base-library evidence. Four entries have changed definitions. Sixteen inherit upgradeable-package files whose scope remains unconfirmed.
- 1inch uses the Chainsulting scope table and tested revision 9d11830. Seven Git file fingerprints match the printed MD5 values. The recorded comparison uses that review revision. The two excluded hexadecimal prefixes in the role fixture are MD5 values.
- Axelar uses the original Chaintroopers revision 02dfea2. The report identifies 5614e20 as the retest. NCC's Amplifier Gateway and dependency scope gives indirect evidence for SDK Ownable. The file matches at 9dae93a, and exact file scope remains unconfirmed. The Gas Service proxy and InterchainGasEstimation remain in the search receipt.
- ENS uses ConsenSys Diligence's ethregistrar revision e52abfc. The two registrar contract bodies were compared separately within the flattened deployed file. The report lists the root repository separately, and the inherited ownership and ERC-721 entries have no qualifying file evidence in this deployment.
- Optimism uses OpenZeppelin's Bedrock and Periphery review at 93d3bd4. The L1StandardBridge, StandardBridge and legacy L1ChugSplashProxy files have changed. The Trust and Cantina reports were checked for the remaining base files. See the search receipt for the unconfirmed coverage search.

## Verification

Both repository checks passed. The Part 2 export and all four status checkers passed for the five new builds with zero unavailable and zero unchecked entries. The prior 90 catalog index rows and release file hashes match the previous commit except for the shared index and catalog manifest. Independent semantic review verified reports, revisions, source comparisons and the reported gaps. No paid discovery calls were made.

Replay the website checks using the base draft's registrations and the [checker patch](checker-registration.patch) and [commit roles](commit-roles.json) in this folder. Select the five protocol IDs in the Part 2 export. Historical all-protocol website checks and integration remain open.
