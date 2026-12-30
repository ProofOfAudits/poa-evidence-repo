# Liquity V2 Governance evidence

The draft covers seven Ethereum contract roots and 804 verified UserProxy instances at block 26,392,435. The production evaluator classified all 157 callable entries in the draft.

| Status | Entries |
| --- | ---: |
| Audited, same code | 97 |
| Audited earlier version, code changed | 28 |
| Audit found, code not confirmed | 0 |
| No report found yet | 32 |

The 28 changed entries are inherited from `src/BribeInitiative.sol` by Sentinel and Votium. ChainSecurity's voting review names the file on physical page 5. Its final reviewed revision and the Coinspect revision each differ from the deployed file by eight normalized statements. The evidence search produced no qualifying audit scope for the 15 Merkl, 12 Sentinel and five Votium entries defined in their respective initiative files. The ChainSecurity report excludes files outside its list on physical page 6.

The registration replay records 12 registrations, seven unregister events and five active initiatives. Historical initiative coverage is still open. At the pin, `0x00000c771f6176268d5a9846e0956c3ef58597a1` and `0x16897a8a7713d0f709a914d9d05edf6b598d24b6` had code, and the verification registries checked did not supply their source. The separately investigated `0xa7e5d44349e3342cd6f323de3e6c33b249c9df38` returned empty code at the pin.

[ChainSecurity report](https://www.chainsecurity.com/reports/Liquity/ChainSecurity_Liquity_LiquityV2Governance_Audit.pdf) · [ChainSecurity scope receipt](supplements/candidates/chainsecurity-liquity-v2-governance.json) · [Audit search record](supplements/full-version-liquityv2-governance-audit-search.v1.json)
