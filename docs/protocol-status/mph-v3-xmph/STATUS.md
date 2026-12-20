# 88mph V3 xMPH staking token

The Ethereum xMPH staking token has three catalog contracts at block 26,392,435: the xMPH proxy, its implementation, and the shared DefaultProxyAdmin named in the official deployment registry. Two Ethereum providers agree on their runtimes, the proxy's EIP-1967 implementation and administrator slots, and the underlying MPH token address. The xMPH registry and proxy files refer to the same proxy address. The MPH token has a separate explorer entry.

The three addresses expose 45 callable entries. Thirteen functions are defined by the deployed xMPH.sol. Trail of Bits records its baseline revision 76cd9d1f on pages 5 and 8 and lists xMPH.sol on page 9. PeckShield states its baseline revision 93bbd88 on page 4 and names xMPH on page 17. The deployed file differs from both reviewed files after normalization.

Trail of Bits records a narrow xMPH remediation review at d0c47909 on pages 45–46. PeckShield labels 24b9fcb as post-fix on page 5. The xMPH file at each follow-up revision likewise differs from the deployed file.

The report bindings cover the named xMPH file. The proxy, administrator, and inherited library files use their own defining sources and audit evidence.

[Official xMPH registry](https://github.com/88mphapp/88mph-contracts/blob/f4886f318d07e46e0f947d93354413711be1921c/deployments/mainnet/xMPH.json) · [Registered implementation](https://github.com/88mphapp/88mph-contracts/blob/f4886f318d07e46e0f947d93354413711be1921c/deployments/mainnet/xMPH_Implementation.json) · [Registered administrator](https://github.com/88mphapp/88mph-contracts/blob/f4886f318d07e46e0f947d93354413711be1921c/deployments/mainnet/DefaultProxyAdmin.json) · [Trail of Bits report](https://raw.githubusercontent.com/trailofbits/publications/cea8fdcf4e28d7ded3571137157fe7e6afaf6e70/reviews/88mph.pdf) · [PeckShield report](https://raw.githubusercontent.com/peckshield/publications/27204bfd8057a3f37a4c6d7593039e37288327dd/audit_reports/PeckShield-Audit-Report-88mphv3-v1.0.pdf)
