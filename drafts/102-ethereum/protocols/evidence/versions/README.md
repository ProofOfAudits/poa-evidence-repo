# Ethereum versions and audit scope

[Latest Ethereum checks](../history/README.md) · [All 345 queue records](../history/status.csv)


[Progress in incident order](progress.csv) preserves the previous 171 and 174 groups. Twenty-one of the 171 now have a related report. The 195 records with a lead include later versions, contests and other networks. Another 150 have no linked build or review in this inventory. Every row remains open for full historical coverage.

## Usual USD0 · row 284

The [upstream status](../../../../../docs/protocol-status/usual-usd0/STATUS.md) covers 62 catalog entries at block 26,667,429. The [919 callable entries](usual-functions.csv) retain code addresses, storage addresses, runtimes and declaring lines. [File references](usual-reports.csv) preserve the original distinctions between Cantina, Hexens and the OpenZeppelin library review. None establishes same-code coverage. The [previous 416 entries](usual-functions-26666231.csv) and [corresponding scope](usual-reports-26666231.csv) remain available for block 26,666,231. The expanded build still omits external feeds and treasury wrappers and does not establish the version active on the incident date. This addition is separate from the local rebuild counts below.

## Start with an audit

[Reports](reports.csv) lists 44 distinct PDFs and two independent Markdown reviews from pinned repository commits. PDF locators count pages from one. Markdown locators refer to line numbers. Repeated rows associate the same document with multiple incident dates. The reviewer column includes contest organizers and individual reviewers. Daniel Luca and Mudit Gupta each reviewed Indexed Finance independently.

[Scope lists](scope-lists.csv) records 27 Socket and 72 Goldfinch file references across four reports. The appendix includes SHA-1 fingerprints for 27 Socket files and SHA-256 fingerprints for 39 Goldfinch files. Attempts to match these to the historical repository URLs did not produce verified downloads. Preserve them as printed values. The CrocSwap assessments are related leads for Ambient. The Hyperbridge report is dated after the April 2026 incident.

 [File paths](paths.csv) records 342 references and 311 resolved files, including separate Sherlock contest copies where upstream revisions could not be retrieved. The 296 distinct resolved file hashes include duplicate content across releases. A repository inventory may include code outside the review. [Printed checksums](checksums.csv) preserve the algorithms used by the authors. MD5 is historical metadata only.

[Deployment links](deployments.csv) contain 37 distinct Ethereum addresses cited in six reports across UWU, Pike, Furucombo and Team Finance. The date block is an earlier comparison point. The catalog block is 26,392,435. A runtime of 0x means no code at that block. The same UWU addresses appear under both incident dates. For Pike, block 19,764,400 precedes 30 April 2024. None of the 17 Ethereum addresses in that later report had code there. No other network's addresses were imported.

- PeckShield lists 12 UWU contract links and two post-fix links. Its repository scope is explicitly limited to FallbackOracle.sol. Do not extend that file statement to the 14 linked deployments.
- Chainsulting's Team Finance checksum differs from the source in the report repository. The printed file fingerprints for Team Finance and Furucombo did not match the compiler metadata sources checked here.
- The TransitSwap review cites BSC deployments. The Guardian reports cover Synthetix V3. These are product leads only.
- The DODO V3 adapter addresses beginning 0x200d86 and 0x2933c0 have compiler target files identical to files in Sherlock contest material. Neither address had code at the 2021 comparison block.

## Inspect the code

[Rebuilds](rebuilds.csv) covers 24 report-linked addresses and the two DODO addresses. Together they expose 463 ABI entries. The compiler versions identify the official solc-js builds. Their SHA-256 digests were checked against the Solidity compiler manifest. Four outputs matched directly. The remaining 22 matched after applying the listed Sourcify replacements for immutable values, library call protection or metadata. A metadata replacement can hide differences in the inputs. It does not establish byte-identical source. No address was credited with incident coverage based on a rebuild.

To reproduce a comparison, retrieve the chain 1 record at https://sourcify.dev/server/v2/contract/1/ADDRESS?fields=all using the registry address. Check the Keccak-256 of runtimeBytecode.onchainBytecode against the [registry](registry.csv). Compile stdJsonInput with the supplied source content and settings, requesting evm.deployedBytecode.object for the named target. GenericLogic required requesting only that target output. Compare with recompiledBytecode, then substitute the values from transformationValues at the byte offsets in transformations. Compare SHA-256 of the resulting bytes with both columns in rebuilds. The two tables use different digest algorithms.

[Compiler sources](sources.csv) records files in metadata for those 26 builds. Join on fileSha256 to [definitions](definitions.csv), which also includes resolved report code. The 4,214 source definitions use @solidity-parser/parser 0.20.2 with one-based line ranges. Internal methods and declarations may appear here. For the direct callable surface join the registry interface key to [functions](functions.csv). This includes inherited ABI entries and receive or fallback entries where present. A proxy ABI does not describe every routed function. [Content links](content-links.csv) compares compiler metadata file hashes across the registry to report and contest sources. Dependencies can be identical across unrelated projects.

## Check the historical evidence

[Adapter code](adapter-code.csv) narrows the earlier [comparison set](../comparisons.csv) to 1,216 rows with bytecode at either block. A reference in a third-party adapter does not establish project ownership. [Implementation snapshots](implementations.csv) use the earlier family or observation queue key. They include 346 proxy addresses. Repeated rows can refer to the same target. Interface links require a matching Ethereum runtime hash from Sourcify. Empty keys mean no verified direct interface was attached.

[Changes](changes.csv) records both sides of 30 implementation changes across the 17 Vesper proxies with differing endpoints. For each unequal interval we queried the midpoint EIP-1967 implementation slot and followed unequal subintervals to adjacent blocks. The Ethereum responses from eth.drpc.org and mainnet.gateway.tenderly.co agreed on the slot and target runtime observations. Equal endpoints can conceal intervening upgrades or reversions. The [event sample](events.csv) contains only Blockscout Upgraded logs corroborated by end-of-block slot and code reads. Explorer rate limits prevented a complete log history.

Run `python3 verify.py` here to check the saved relationships, interface digests, adjacent blocks and rebuild comparisons. This offline check does not repeat network calls or compilation. These tables are evidence for review and make no release or function-level audit assignments.
