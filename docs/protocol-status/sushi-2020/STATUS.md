# Original SushiSwap Ethereum farming contracts

This entry covers the three Ethereum deployments listed together in table 3.1 of the September 3, 2020 PeckShield report. MasterChef is at `0xc2edad668740f1aa35e4d8f227fb8e17dca888cd`, the SUSHI token is at `0x6b3595068778dd592e39a122f4f5a5cf09c90fe2` and Timelock is at `0x9a8541ddf3a932a9a922b607e9cf7301f1d47bd1`. Two Ethereum providers agreed on the runtime for each address at block 26,392,435. Sourcify records a match for MasterChef and SUSHI and an exact match for Timelock.

[PeckShield report and deployment table](https://raw.githubusercontent.com/peckshield/publications/92c6bdb0a088664b52658beb7d303420c75423a8/audit_reports/PeckShield-Audit-Report-SushiSwap-v1.0.pdf#page=36) · [Pinned Ethereum reads](../../../data/catalog/pinned-state-sushi-2020-2026-12-19.json)

## Audit scope

PeckShield names Git revision `180bc9b642bba79c1ee4a63f71a3a0d36e64aa63` on page 6 and lists `MasterChef.sol` on page 13. The deployed flattened source contains a defining MasterChef contract whose statements match the reviewed file. The Explorer gives its 23 callable entries **Audited, same code** and links the existing PeckShield firm.

The remaining 43 callable rows have **No report found yet** for their defining code. The Timelock section discusses the deployed administration configuration. SushiToken appears in the report’s GovernorAlpha analysis. Sushi lists a separate Quantstamp review and the original repository returned HTTP 404, leaving its reviewed revision and exact code scope unresolved.

[Official Sushi project announcement](https://sushichef.medium.com/the-sushiswap-project-dd6eb80c6ba2) · [Quantstamp review link published by Sushi](https://github.com/quantstamp/sushiswap-security-review)
