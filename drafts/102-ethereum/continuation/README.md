# Ethereum incident continuation

These are independent **draft builds**. They do not alter the active release or reserve additional protocol numbers. All paths below refer to this batch. Start with the [345 incident rows](remaining.csv), in the original order with #1, #3 and #4 omitted. One project can have several products, deployments or incidents.

## What the checks establish

* [Chain comparisons](chain.csv) cover 230 distinct Ethereum address values, including a null Migrator entry, across 183 incident records. [Block pairs](blocks.csv) identify the last block strictly before the UTC date and its successor. Both eth.drpc.org and mainnet.gateway.tenderly.co agreed on the block hashes, parent links, timestamps and historical code. They also agreed on the runtime at catalog block 26,392,435. A value of 0x means no code at that block. The UTC boundary can precede a same-day upgrade. Equal runtime does not prove equal storage, proxy targets or market configuration.
* Eight incident rows have related product builds. One more has report-listed addresses under review. Another 133 have directory token checks only, and 41 have project registry or explorer leads. The remaining 162 lack a supported deployment in this pass. Explorer search matches are provisional, especially where names repeat. A token, deployer label or related product does not establish the incident contract.
* The [14 isolated products](catalog/index.json) contain 39 addresses and [1,196 callable entries](callables.csv). Their [source configurations](catalog-sources/index.json) and two-provider captures include the EIP-1967 implementation and beacon checks. The catalog verifier ran with the expected protocol ID list set to this batch. It checked 2,317 source nodes and 42 file references. Of the callable entries, 32 have a direct defining node with an explicit file reference. These are candidate references, not audit scores.
* [Runtime rebuilds](runtime.csv) used the checksum-pinned Solidity compilers separately from the catalog AST pass. Eight runtimes matched bytes directly. Three required linked library or immutable values only. The other 28 required metadata substitutions. The table lists all substitution ranges and values. After substitution every byte matched the runtime from both providers. Do not describe a metadata substitution as a byte-identical unmodified build.
* [Report references](report-addresses.csv) identify each product, document, firm and PDF page. For MPH the page identifies the file and the project registry supplies the address. [Revision comparisons](revision-comparisons.json) separate whole-file hashes from normalized named-contract comparisons, which exclude inherited code outside that body. [ySwaps comparisons](yswaps.csv) cover every matching scope filename in both compilations across three report revisions. Empty revision hashes mean that path was unavailable. [Appendix matches](appendix-matches.csv) include a Comp.sol match in a Rari report, which conveys no Compound incident coverage.

## Product boundaries

| Queue | What was checked | Remaining limits |
|---|---|---|
| 21 | Harvest token, six vaults and six strategies listed by PeckShield on page 43 | The September 2020 deployment snapshot predates the October incident. Seven named bodies match revision 037d6e3 after normalization. The six strategy names were absent as standalone files there. No inference about the incident vaults |
| 38 | Yearn TokenizedStrategy, SSB, Joint and ySwaps | The V3 address had no code at the date boundary. The SSB body matches the initial revision and differs from the last revision. Joint uses the separate LPHedgingLib at 0x33a0d1f7498b5dab6ef42f332d0fcd1b0a3ad2a9. Its runtime was checked at the catalog block but its callable surface is excluded. The ProviderUsdc proxy remains outside the build |
| 39 | PeckShield’s Ethereum UXLINK token listing | No inference about cross-chain or signing infrastructure |
| 46 | MixBytes yETH bootstrap addresses | Vyper sources and modules are outside the Solidity builds. Bootstrap scope is separate from the pool and staking assessment |
| 90 | SushiToken, MasterChef and Timelock | The 2020 farming review does not establish RouteProcessor coverage. The Migrator field is the zero address and is excluded |
| 219 | Four SYFI addresses in the Crypticocean report | None had code immediately before the incident date. Post-incident only |
| 225 | Four v3.1 Gondi deployment references on page 24 | They appear in a later v3.2 assessment. Their inclusion in the text does not establish scope |
| 268 | Unicrypt locker, presale, vesting and UNCX contracts | Distinguish these four products. The locker file differs from the page 9 SHA-256. The presale report labels 32-digit checksums inconsistently. No cryptographic scope claim follows |
| 335 | MPH token at the [reviewed mainnet registry](https://github.com/88mphapp/88mph-contracts/blob/2fc696b2573c0c06b2613cb9abd09f87c2509041/deploy-configs/networks/mainnet.json) | The file SHA-256 matches Quantstamp page 8, revision 2fc696b and the deployment source. This does not cover the separate NFT contract |

The MixBytes ySwaps deployment sources match nine listed paths at the final revision a1b210e. TradeFactory.sol matches all three revisions. MultiCallOptimizedSwapper.sol matches only the last. Other imports and differently packaged files remain separate. The initial assessment and remediation review have distinct roles.

## Yearn Ether · queue 46

The Vyper checks are separate from the 14 Solidity builds. Block 23,907,761 precedes the start of November 30, 2025 UTC. Results describe that snapshot, not the exact transaction state.

* [MixBytes](../report-scopes.csv) lists seven bootstrap files and three revisions on PDF page 7. Deployment addresses span pages 7–8. [Compiled comparisons](yeth.csv) used Vyper 0.3.7. The registry sources reproduce all seven runtime byte strings with the documented constructor values. The last reviewed revision 0dd2b19 reproduces six creation and runtime byte strings. Token.vy does not match at any of the three revisions. Bootstrap.vy matches only the last revision. CurveLP.vy matches the second and last. The other four match all three. File byte comparisons remain distinct from compiler output comparisons.
* The [token record](yeth-token.json) includes the [SetMinter event at block 22,903,907](https://etherscan.io/tx/0xda8b87d09909037254ccebba6ecd31ff99e8cdda282f44457f698bfc67eb6435#eventlog) and both providers' minters(address) results. The [pool and staking reads](yeth-routing.json) tie the pool to the same token. The pool returned 0x583019ff0f430721ada9cfb4fac8f06ca104d0b4 for staking. The older Bootstrap constructor instead references 0x8e5cbc6f470d064063341acef7c45172a3eef766. The two addresses resolve to distinct runtime hashes.
* [ChainSecurity page 5](https://chainsecurity.com/reports/Yearn/ChainSecurity_Yearn_YearnYETH_Audit.pdf#page=5) names Pool.vy and Staking.vy. The [source comparison](yeth-core.csv) includes both staking deployments and the pool. The registry build used Vyper 0.3.10 for the pool and 0.3.7 for staking. All three report revisions specify 0.3.7. All three registry sources reproduce creation and runtime bytecode with the recorded arguments. None of the three report revisions reproduced either byte string for any of these three deployments. Keep exact coverage unresolved.

For Vyper, comparisons used fresh compiler processes with PYTHONHASHSEED=0, default settings and source pragmas. The runtime comparison appends only the constructor words assigned to the declared immutable addresses. The creation comparison includes the constructor arguments recorded by Sourcify. These compilation checks do not establish a full economic or incident assessment.

## Release status

The isolated addresses do not overlap the 103 builds on this branch or the candidate builds checked in PRs #46, #47, #55, #56 and #58. Before integration, reconcile complete project registries, historical implementations and incident attribution, confirm review roles and exclusions, rerun the four website status checks and full export comparison, and obtain independent review. No production scope has been granted. The earlier release blockers in the [parent review](../STATUS.md) still apply.

Run `python3 drafts/102-ethereum/continuation/verify.py` from the repository root to check the saved manifest, queue, runtime links, report references and callable inventory offline. This does not recompile contracts or repeat network reads.
