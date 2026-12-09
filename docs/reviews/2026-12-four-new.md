# Independent review: alchemixv2, superfluid, arbitrum-bridge, base-bridge

Release 469dcaee, main da6140c4. In progress.

- Reports: 39/39 downloaded; 38 sha256 match; Code4rena Alchemix HTML page is re-rendered (hash differs, expected).
- Every recorded reviewedSha256 and deployedSha256 in codeMatch re-derived and matched.

## Findings so far (raw data in four-new-data/)

- Arbitrum: ToB 2024-10 (diff review 6b42a38f..acb2fd27) credits 8 files whose code did not change in that range (only forge-fmt reformatting / import removal): Bridge.sol, DoubleLogicUUPSUpgradeable.sol, RollupProxy.sol, OneStepProofEntry.sol, OneStepProver0.sol, OneStepProverMemory.sol, OneStepProverMath.sol, OneStepProverHostIo.sol.
- Superfluid: OZ v5.4 is a diff audit vs v5.3; EIP712.sol changed only in a comment, so the credit fails the same diff rule.
- Base: ms200 (Cantina 200ms blocks) contracts commit is 26902ae0 per Base audits README; deployed AggregateVerifier.sol is byte-identical to base/contracts@26902ae0 (under-credit).
- On-chain: 32/32 sampled runtime hashes match at block 26,392,435 (drpc); 43/43 EIP-1967 implementation slots match.
