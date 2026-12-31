# Ember vaults on Ethereum

The [official vault API](https://vaults.api.prod.ember.so/api/v2/vaults) is the Ethereum address registry used by the [DefiLlama adapter](https://github.com/DefiLlama/DefiLlama-Adapters/blob/master/projects/ember-protocol/index.js). It lists 38 Ethereum vault addresses in the recorded response. At block 26,392,435, the [runtime receipt](runtime-screen.json) records code at 37 addresses and empty code at one.

Two providers agreed on the [implementation slot at all 37 deployed vault addresses](proxy-routes.json). All five distinct delegate targets match verified source bundles. Thirty vault proxy shells matched their own verified bundles, and seven match a verified sibling byte for byte. The proxy fallback and verified delegation ABIs account for **2,974 address and callable pairs**, including 2,937 delegated selectors.

The [GitHub and report receipts](report-source-comparisons.json) identify Ember’s Solidity repository and record five implementation comparisons with a pinned tree. One primary implementation file matches and four differ. The three audit originals in the linked Ember Vaults audit archive concern Move deployments. An applicable Ethereum report with a reviewed version is still required before assigning audit statuses.
