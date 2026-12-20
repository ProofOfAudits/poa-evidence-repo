# 88mph · MPH rewards token

This draft adds the standalone MPH rewards token to the release catalog used by the Functions Explorer. Incident history informed protocol selection. The public status uses the standard per-function audit rules.

## Ethereum deployment

The [88mph mainnet registry at the revised report's source revision](https://github.com/88mphapp/88mph-contracts/blob/2fc696b2573c0c06b2613cb9abd09f87c2509041/deploy-configs/networks/mainnet.json) has one MPH token address, 0x8888801af4d980682e47f1a9036e589479e835c5. It is the sole token in this entry. Vaults, pools, NFTs, minters and other protocol components are outside the token boundary. The project registry, catalog source and two archived RPC observations agree at Ethereum block 26,392,435. The build contains the complete 20-entry callable interface of this contract.

## Audit scope

| Defining file | Functions | Evidence status |
| --- | --- | --- |
| MPHToken.sol | 6 | Audited, same code |
| ERC20.sol | 8 | Audited earlier version, code changed |
| Ownable.sol | 4 | Audited earlier version, code changed |
| ERC20Burnable.sol | 2 | Audited earlier version, code changed |

Quantstamp identifies 467bfcd as the audit base on page 2 and 2fc696b as the revised report source on page 9. The deployed MPHToken.sol and the source at both commits match the checksum printed on page 8. Page 2 excludes the fractionals and zaps directories. PeckShield identifies dd87a8a as its reviewed revision on page 5 and names MPHToken.sol on page 11. The token file at that revision matches the deployed source byte for byte. Level K reviewed the v2.0 library at dac5bcc. Pages 20, 24 and 25 name the defining ownership and token files. Those three files differ in normalized statements from the deployed OpenZeppelin 2.5.1 sources. The binding records the review and deployment file hashes individually. The four statuses come from the explorer's own evaluation of these bindings.

[Quantstamp report](https://files.safe.de.fi/safe/files/audit/pdf/88_mph.pdf) · [PeckShield report](https://raw.githubusercontent.com/peckshield/publications/8443917301ac29a93202866d8038da8d97ded089/audit_reports/peckshield-audit-report-88mph-v1.0.pdf) · [Level K report](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/master/audits/2018-10.pdf) · [Scope supplement](../../../data/supplements/full-version-mph-token.v1.json)

## Release status

Production activation awaits the full catalog comparison and an independent review. The related incident research remains in draft PR #57. The catalog entry here is scoped to the token and its callable inheritance.
