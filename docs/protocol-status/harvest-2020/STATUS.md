# Harvest Finance on Ethereum

This entry covers 13 early Harvest Finance Ethereum deployments from the PeckShield report’s deployment inventory. The selected contracts include the FARM reward token, six vaults and six Curve strategies. Two Ethereum providers agreed on the runtimes at block 26,392,435. The 501 callable rows use the verified deployment-source interfaces.

[Deployment inventory](https://raw.githubusercontent.com/harvest-finance/harvest/14420a4444c6aaa7bf0d2303a5888feb812a0521/audits/PeckShield-Harvest.pdf#page=43) · [Pinned Ethereum reads](../../../data/catalog/pinned-state-harvest-2020-2026-12-19.json)

## Exact audit scope

PeckShield’s October 1 report names revision `037d6e382d84f42904c1e4c681c5b8021cb0927a` on page 6 and identifies the Vault and RewardToken defining contracts. Those comparisons support 134 same-code rows.

CertiK’s November 15 assessment links revision `ffd95f02d19ddf878360059e4fa8a4cebb792c2a` on page 3. Its scope table on pages 5 and 6 lists the precise source paths. Those comparisons support 271 same-code rows and identify 110 rows in deployed defining contracts whose statements differ from the reviewed code. The retrieved PDF is an issuer-authored copy hosted by CryptoCompare.

Haechi Audit’s September 29 report identifies revision `4f2812dc0765d402dc5e9685a015bd8b73b3d92b` on page 5. The report directly discusses `RewardToken.addMinter` and `Vault.setVaultFractionToInvest`. The catalog binds the seven rows for those functions to these exact report citations and adds Haechi Audit to the firm directory.

The Explorer displays 271 rows as **Audited, same code**, 110 as **Audited earlier version, code changed**, and 120 as **No report found yet**. The individually reported firm counts overlap on the same defining sources.

[PeckShield report](https://raw.githubusercontent.com/harvest-finance/harvest/14420a4444c6aaa7bf0d2303a5888feb812a0521/audits/PeckShield-Harvest.pdf) · [Haechi Audit report](https://raw.githubusercontent.com/harvest-finance/harvest/14420a4444c6aaa7bf0d2303a5888feb812a0521/audits/Haechi-Harvest.pdf) · [CertiK report](https://resources.cryptocompare.com/asset-management/252/1701358122350.pdf)
