# Panoptic V2 and Gala Bridge callable inventories

At Ethereum block 26,670,972, the draft verifier checked 31 Panoptic source-backed code entries and two Gala source-backed code entries. All 639 indexed callables tie to compiler-defined source nodes. The four audit-status checks passed with zero failures and zero unchecked catalog functions.

| Protocol | Same code | Earlier version | Code not confirmed | No report found | Checked callables |
| --- | ---: | ---: | ---: | ---: | ---: |
| Panoptic V2 | 12 | 470 | 0 | 118 | 600 |
| Gala Bridge | 0 | 0 | 0 | 39 | 39 |

- [Panoptic callables](panoptic-v2-callables.json) and [Gala callables](gala-bridge-callables.json) record signatures, selectors, defining files, audit statuses and verified source registry references.
- [Panoptic market routes](verified-market-routes.json) associates 576 market and collateral-tracker deployments with their implementation callables, including 501 canonical clones and 75 clones with immutable arguments. It records 14 metadata stores without contract ABI callables. One observed metadata payload differs from the deployment recipe.
- The two reserved risk-engine proxies are represented by one source-backed proxy class. Both match the class outside compiler-declared immutable ranges and route to the same stub at the observation block. [Paired proxy comparison](reserved-proxy-proof.json)
- [The supplementary V4 compiler rebuild](v4-rebuild-proof.json) records 20 selectors for SemiFungiblePositionManagerV4. The executable runtime matches, and the compiler metadata and creation inputs differ. The public competition scope names this file. Its supplementary ABI remains outside the checked catalog.
- [Audit checker results](audit-checkpoint.json) record the four completed checks and remaining release gaps. [Obsidian partial scope](obsidian-partial-scope.json) records the quoted boundaries for files whose catalog status comes from independently checked Nethermind scope.

This draft describes the post-incident Ethereum observation block. Gala’s public reviewed bridge revision and both protocols’ incident-time audit-to-deployment attribution remain open.
