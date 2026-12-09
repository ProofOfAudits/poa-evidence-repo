# UniswapX V2

Slot #78. Ethereum mainnet only. Verification block 26,392,435.

- Official starting registry: https://github.com/Uniswap/UniswapX#deployment-addresses
- Review in progress. Catalog publication requires a complete address and function inventory, pinned source, audit evidence, all four gates, and zero unchecked rows.

## Pinned deployment inventory

Official registry: https://github.com/Uniswap/UniswapX/blob/eb7ce077036258b9510b42ad37aa920cf3aaf308/README.md#ethereum-mainnet

- The Ethereum registry associates the V2 Dutch Order Reactor with tag v2.0.0, commit `33fa564cfaa6d58f6e3fcf7e7988cb5fc1c61de7`. Its explorer ABI lists nine functions. Permit2 is tracked as a shared external dependency. The V3 reactor, V1.1 exclusive reactor and V1.1 quoter are separately versioned entries in that registry.
- The V2 Cantina report identifies reviewed commit `abd7a0b080148fc42ef7c86536d14de714eec4c7` (page 4 of the PDF). Page 5 includes “Context: V2DutchOrderReactor.sol#L126-L129”. Page 6 includes “Context: BaseReactor.sol#L102-L103, ResolvedOrderLib.sol#L18-L20, V2DutchOrderReactor.sol#L76”.
- The tag is 14 commits ahead of the reviewed commit. The comparison lists changes to both V2DutchOrderReactor.sol and BaseReactor.sol. The reactor rebuild matches executable bytes. Its defining protocol files and reactor root match the v2.0.0 tag exactly and differ in raw content from the initial reviewed commit. Normalized comparison, any follow-up scope, and the inherited Solmate Owned source still need review.
- Report SHA-256: `cce45eeb112984b42b1268104a9d143dda17700ac7d99dc5f40997658a2df2c4`.
- Report: https://github.com/Uniswap/UniswapX/blob/eb7ce077036258b9510b42ad37aa920cf3aaf308/audit/v2/spearbit.pdf

The two RPC providers returned identical runtime for every address in this table. [The receipt](./pinned-deployments.json) records SHA-256 of the decoded runtime, route reads, and signatures obtained where the explorer provided an ABI. ABI counts are for each listed address and can include overlapping or delegated surfaces. They are not catalog totals.

| Contract or observed route | Address | Runtime bytes | Explorer ABI functions |
| --- | --- | ---: | ---: |
| V2DutchOrderReactor | `0x00000011F84B9aa48e5f8aA8B9897600006289Be` | 13220 | 9 |
| Permit2 (shared dependency) | `0x000000000022D473030F116dDEE9F6B43aC78BA3` | 9152 | 15 |

The function catalog and active release are unchanged. No four-status classification or independent sign-off is claimed for this draft.

## Audit scope for publication

The [audit scope map](./audit-scope.json) tracks the V2 reactor’s 10 callable entries, including receive. The report names the files defining eight of these entries. Their normalized deployed code differs from the initial reviewed commit. The other two entries inherit the Solmate Owned module and require separate evidence. Permit2 remains a shared external dependency with its own scope.

[Callable audit scope by contract, signature and selector](./CALLABLE-AUDIT-SCOPE.md).

[Solmate scope search](./solmate-scope-search.json) verifies that the deployed Owned.sol exactly matches the V2 submodule file. The Fixed Point Solutions report covers src/auth/ at commit 938b2d6. Owned.sol was added on May 14, 2022 at c8f454a, after that reviewed commit and the December 2021 report. The two inherited callables receive no scope credit from that report.

## Generated catalog checkpoint

The isolated Ethereum V2 reactor build contains 10 callable entries, including receive. Five pinned reads agreed on two providers. The source supplement records two prior-version defining files for eight callables and an audit search for the two Solmate callables. The production status export and independent review are pending.

## Independent review

The reviewer approved all 10 reactor rows and independently reproduced the pinned runtime and Permit2 route. Cantina PDF page 4 explicitly identifies the [reviewed revision](./reviewed-commit-role.json). The PDF’s Fixed in references link to PRs 247 and 243. They describe project remediation, and the report gives neither merge commit an audit review statement. PR 247’s merge commit a5d7abf0d9f55fc5cfde02703becbf9303d863e6 matches both deployed defining files exactly. PR 243’s merge commit ad671bf66ba327c9f97c68cbf27fc9eb38567950 matches BaseReactor. The eight callables retain earlier-version credit based on the reviewed pin. The two Owned callables retain the no-report finding based on the checked sources and Solmate history.

## Release verification

The production exporter returned eight earlier-version and two no-report entries, with zero unchecked. The full export preserved all 50,656 earlier callable rows exactly. All four status checkers passed for this reactor. The [release receipt](./release-checks.json) contains the per-gate and export checks.
