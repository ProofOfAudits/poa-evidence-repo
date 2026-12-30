# Liquity V2 Governance evidence

The draft covers seven Ethereum contract roots and 804 verified UserProxy instances at block 26,392,435. The production evaluator classified all 157 callable entries in the draft.

| Status | Entries |
| --- | ---: |
| Audited, same code | 97 |
| Audited earlier version, code changed | 28 |
| Audit found, code not confirmed | 0 |
| No report found yet | 32 |

The 28 changed entries are inherited from `src/BribeInitiative.sol` by Sentinel and Votium. ChainSecurity's voting review names the file on physical page 5. Its final reviewed revision and the Coinspect revision each differ from the deployed file by eight normalized statements. The evidence search produced no qualifying audit scope for the 15 Merkl, 12 Sentinel and five Votium entries defined in their respective initiative files. The ChainSecurity report excludes files outside its list on physical page 6.

The registration replay records 12 registrations, seven unregister events and five active initiatives. Historical callable and audit-scope coverage is still open. Both providers returned the same bytecode for the historical address checks at Ethereum block 26,392,435.

- `0x00000c771f6176268d5a9846e0956c3ef58597a1` returned empty code at registration block 22,675,585 on both providers. At the pin its 23-byte EIP-7702 designation points to Sourcify-verified `SemiModularAccount7702` at `0x69007702764179f14f51cdce752f4f775d74e139`. Account routing is distinct from the Liquity initiative source inventory. [Sourcify verification](https://sourcify.dev/server/v2/contract/1/0x69007702764179f14f51cdce752f4f775d74e139)
- `0x16897a8a7713d0f709a914d9d05edf6b598d24b6` is identified by Etherscan as a similar match to verified `UniV4MerklRewards` at `0xb42448852a1bfc99d66ed53c65e2b49cf954f615`. Both runtimes are 3,357 bytes. They differ only at byte offsets 536 and 1,695, each a 32-byte occurrence of compiler-declared immutable ID 706. The comparison includes the identical compiler metadata. All 15 ABI signatures and their defining source file were matched to the existing draft evidence and to Liquity's public GitHub source. The seven-report search found no qualifying scope for that file. The [historical callable receipt](supplements/historical-merkl-callables.json) records 15 additional **No report found yet** classifications. Those rows still need generated catalog integration and a production evaluator run, so the evaluated totals above remain 157. [Etherscan review](https://etherscan.io/address/0x16897a8a7713d0f709a914d9d05edf6b598d24b6#code) · [Verified comparison deployment](https://sourcify.dev/server/v2/contract/1/0xb42448852a1bfc99d66ed53c65e2b49cf954f615)
- `0xa7e5d44349e3342cd6f323de3e6c33b249c9df38` returned empty code at registration block 22,795,963 and at the pin.
- The official Liquity registry names the three historical deployments with 33 Quest, 19 Ekubo and 16 Balancer ABI entries. The [scope receipt](supplements/historical-initiative-scope.json) records the address reconciliation and checks against the ChainSecurity and Coinspect revisions. Quest's GitHub dependency file `src/BribeInitiative.sol` matches both reviewed revisions byte for byte. Its deployed dependency still needs to be proven, and the three adapter files need their own function-to-report mappings. The Gnosis Safe proxy route is also pending. The 157 evaluated entries above cover the current Governance draft.

[ChainSecurity report](https://www.chainsecurity.com/reports/Liquity/ChainSecurity_Liquity_LiquityV2Governance_Audit.pdf) · [ChainSecurity scope receipt](supplements/candidates/chainsecurity-liquity-v2-governance.json) · [Audit search record](supplements/full-version-liquityv2-governance-audit-search.v1.json)
