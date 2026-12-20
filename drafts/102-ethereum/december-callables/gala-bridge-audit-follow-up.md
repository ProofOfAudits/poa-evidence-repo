# Gala Bridge public audit follow-up

At Ethereum block 26,672,394, Tenderly and Blast agreed on the bridge runtime, proxy implementation, and implementation runtime. Both runtimes match Sourcify and remain byte-for-byte unchanged from the prior catalog observation. The targets are `contracts/GalaBridge.sol:GalaBridge` at `0x9f452b7cc24e6e6fa690fe77cf5dd2ba3dbf1ed9` and `contracts/Bridge.sol:Bridge` at `0x137d4247fe6dda542ded9e1eb617726a90f2d975`. [Paired source and status receipt](bridge-live-source-recheck.json)

## Public report scope

- AnChain.AI’s *Smart Contract Scope*, PDF page 5, lists the single audited source file `GalaV2.sol`. Page 3 identifies the engagement as an audit of the GalaV2 token contract. [AnChain.AI report](https://static.gala.games/audit/Anchain_Audit_GALAV2.pdf)
- CertiK’s *Audit Scope*, PDF page 6, lists one audited file, `projects/GALA-v2/contracts/GalaV2.sol`. The file belongs to the separate token assessment. [CertiK report](https://static.gala.games/audit/Certik%20Audit%20Report%20-%20GALA%20v2.pdf)
- Both exact Etherscan addresses display “No Contract Security Audit Submitted.” The review also checked public Gala announcements, CertiK’s Gala Games audit index, GitHub searches for both addresses and the defining source filenames, and DeFiLlama’s bridge listing. No public report naming a reviewed revision for either bridge contract was located. [Proxy explorer](https://etherscan.io/address/0x9f452b7cc24e6e6fa690fe77cf5dd2ba3dbf1ed9#code) · [Implementation explorer](https://etherscan.io/address/0x137d4247fe6dda542ded9e1eb617726a90f2d975#code) · [DeFiLlama bridge record](https://defillama.com/protocol/gala-bridge)

All four local audit-status checkers passed, with 39 functions in “No report found yet” and zero unchecked. The local release-manifest check passed. The public reviewed-commit requirement for a Gala Bridge catalog release is still open.
