# Part 2 (2026-11-28): library code and the library's own audits

Written by `build_library_audits.py` (do not edit by hand). Rule: a library file is credited only when an audit from the
library's own `audits/` folder names it in a scope statement (quoted, page checked) and the deployed file equals the file at the
commit that statement gives (fvlib.compare identical or imports-only; for a diff review, the file's code must also have changed in
the diff, not only its comments, pragma or imports). A transpiled upgradeable copy needs an audit that states a commit of the
upgradeable repository.

Export: `prospective-export.json`. Library-path functions: 582; no-report: 582 (anvil 201, tori-finance 128, treehouse-teth 114, strata-usde 94, origin-arm 45). Library files (protocol, source path, deployed content): 81.

Credited: 12 files, 64 functions; 5 report records, 12 bindings (`library-pr58.v1.json`).

## Audits read

| key | firm | title | document | sha256 | status | scope statements (commit) |
|---|---|---|---|---|---|---|
| oz-2017-03 | New Alchemy | OpenZeppelin Audit (March 2017) | [audits/2017-03.md](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits/2017-03.md) | `9264c9e8a304` | ok (held) | Scope 9c5975a |
| oz-2018-10 | LevelK | Open Zeppelin v2.0 Security Audit | [audits/2018-10.pdf](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits/2018-10.pdf) | `77fd9b78c458` | ok (held) | Introduction dac5bcc |
| oz-checkpoints-2022-10 | OpenZeppelin | OpenZeppelin Checkpoints Library Audit | [audits/2022-10-Checkpoints.pdf](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits/2022-10-Checkpoints.pdf) | `c9ebd5ae8c56` | ok (held) | Scope 14f98db |
| oz-erc4626-2022-10 | OpenZeppelin | OpenZeppelin ERC4626 Tokenized Vault Audit | [audits/2022-10-ERC4626.pdf](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits/2022-10-ERC4626.pdf) | `f8091632a78c` | ok (held) | Scope 14f98db |
| oz-v4-9 | OpenZeppelin | Contracts 4.9 Release Audit | [audits/2023-05-v4.9.pdf](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits/2023-05-v4.9.pdf) | `4f8b69776d17` | ok (held) | Scope (access subfolder) fa112be; Scope (other contracts) ca82221; Scope (merge commit) 7f5e910; Scope (additional) 91df66c; Scope (4.8 to 4.9 changes) 91df66c (diff from v4.8.0) |
| oz-v5-0 | OpenZeppelin | Contracts 5.0 Release Audit | [audits/2023-10-v5.0.pdf](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits/2023-10-v5.0.pdf) | `681c82a54735` | ok (held) | Scope Phase 1 99a4cfc; Scope Phase 1 (5.0 to 4.9 changes) 99a4cfc (diff from v4.9.0); Scope Phase 2 8fff875; Scope Phase 3 b027c35; Scope Phase 3 (5.0 to 4.9 changes) b027c35 (diff from v4.9.0); Scope Phase 4 b5a3e69; Scope Phase 4 (5.0 to 4.9 changes) b5a3e69 (diff from v4.9.0); Scope Phase 5 adbb8c9; Scope Phase 5 (5.0 to 4.9 changes) adbb8c9 (diff from v4.9.0) |
| oz-v5-1 | OpenZeppelin | OpenZeppelin Contracts Release v5.1 Audit | [audits/2024-10-v5.1.pdf](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits/2024-10-v5.1.pdf) | `b616df34851b` | ok (held) | Scope Phase 1 (changes since 5.0.0) aba9ff6 (diff from v5.0.0); Scope Phase 2 aba9ff6 |
| oz-v5-2 | OpenZeppelin | OpenZeppelin Contracts Release v5.2 Audit | [audits/2024-12-v5.2.pdf](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits/2024-12-v5.2.pdf) | `556788997d9f` | ok (held) | Scope 98d28f9 |
| oz-v5-3 | OpenZeppelin | OpenZeppelin Contracts Release v5.3 Diff Audit | [audits/2025-04-v5.3.pdf](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits/2025-04-v5.3.pdf) | `5a90a4fcb799` | ok (held) | Scope (diff against acd4ff7) d4b2e98 (diff from acd4ff7) |
| oz-v5-4 | OpenZeppelin | OpenZeppelin Contracts Release v5.4 Diff Audit | [audits/2025-07-v5.4.pdf](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits/2025-07-v5.4.pdf) | `7bd915d77258` | ok (held) | Scope (compared with e4f7021) f6fea85 (diff from e4f7021) |
| oz-v5-5 | OpenZeppelin | OpenZeppelin Contracts v5.5 Diff Audit | [audits/2025-10-v5.5.pdf](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits/2025-10-v5.5.pdf) | `f7d4c9682b86` | ok (held) | Scope (diff from c64a1ed) f5edfc0 (diff from c64a1ed) |
| oz-rlp-2025-11 | OpenZeppelin | OIF Broadcaster Audit | [audits/2025-11-RLP.pdf](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits/2025-11-RLP.pdf) | `cea2a766bc91` | ok (held) | Scope (second scope) d9f966f |
| oz-v5-6 | OpenZeppelin | OpenZeppelin Contracts v5.6 Audit | [audits/2026-02-v5.6.pdf](https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/49b5ab9509722e9f60e2ca27d36db73c104b431d/audits/2026-02-v5.6.pdf) | `15249a5439c4` | ok (held) | Scope (diff from v5.4.0 c64a1ed) 68e4095 (diff from c64a1ed) |
| solmate-v6 | Fixed Point Solutions | solmate Smart Contract Library Assessment | [audits/v6-Fixed-Point-Solutions.pdf](https://raw.githubusercontent.com/transmissions11/solmate/89365b880c4f3c786bdd453d4b8e8fe410344a69/audits/v6-Fixed-Point-Solutions.pdf) | `09dc7af96b19` | ok (held) | 1. Scope (folders) 938b2d6; 1. Scope (ERC721.sol stand-alone) 0216f06; 1. Scope (MultiRolesAuthority.sol stand-alone) 83607e0; 1. Scope (ERC1155.sol stand-alone) 5d1533c |

## Libraries and their published audits

- OpenZeppelin/openzeppelin-contracts @ `49b5ab950972`: `audits/` holds 2017-03.md, 2018-10.pdf, 2022-10-Checkpoints.pdf, 2022-10-ERC4626.pdf, 2023-05-v4.9.pdf, 2023-10-v5.0.pdf, 2024-10-v5.1.pdf, 2024-12-v5.2.pdf, 2025-04-v5.3.pdf, 2025-07-v5.4.pdf, 2025-10-v5.5.pdf, 2025-11-RLP.pdf, 2026-02-v5.6.pdf.
- OpenZeppelin/openzeppelin-contracts-upgradeable @ `887363692f33`: `audits/` holds 2017-03.md, 2018-10.pdf, 2022-10-Checkpoints.pdf, 2022-10-ERC4626.pdf, 2023-05-v4.9.pdf, 2023-10-v5.0.pdf, 2024-10-v5.1.pdf, 2024-12-v5.2.pdf, 2025-04-v5.3.pdf, 2025-07-v5.4.pdf, 2025-10-v5.5.pdf, 2025-11-RLP.pdf, 2026-02-v5.6.pdf. Same files (equal blob ids) as OpenZeppelin/openzeppelin-contracts `audits/`.
- transmissions11/solmate @ `89365b880c4f`: `audits/` holds v6-Fixed-Point-Solutions.pdf.
- Vectorized/solady @ `ca783f241435`: `audits/` holds ackee-blockchain-solady-report.pdf, cantina-solady-report.pdf, cantina-spearbit-coinbase-solady-report.pdf, shung-solady-erc721-audit.pdf, xuwinnie-solady-cbrt-proof.pdf. Not read for credits: no no-report file comes from solady.
- smartcontractkit/chainlink @ `c10b4f254223`: no `audits/` folder, no published audit in the repository.
- PaulRBerg/prb-math @ `3fbfb3e399b2`: no `audits/` folder, no published audit in the repository.
- foundry-rs/forge-std @ `15b2df92a05d`: no `audits/` folder, no published audit in the repository.

## Every library file

Release match: release tags whose file has the same git blob (exact) or the same code by fvlib.compare (normalized).

### anvil `@openzeppelin/contracts-upgradeable/access/Ownable2StepUpgradeable.sol`

- functions: 3; contracts: anvil-letterofcredit-singleton-6c22be; deployed sha256 `6c12fae191c6`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/access/Ownable2StepUpgradeable.sol`
- release match: exact v5.0.0 to v5.0.2; normalized v5.1.0 to v5.7.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### anvil `@openzeppelin/contracts-upgradeable/access/OwnableUpgradeable.sol`

- functions: 2; contracts: anvil-letterofcredit-singleton-6c22be; deployed sha256 `9247b9ad7939`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/access/OwnableUpgradeable.sol`
- release match: exact v5.0.0 to v5.4.0; normalized v5.5.0 to v5.7.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### anvil `@openzeppelin/contracts-upgradeable/governance/GovernorUpgradeable.sol`

- functions: 50; contracts: anvil-anvilgovernordelegate-fe1118, anvil-anvilgovernordelegator-implementation-123641; deployed sha256 `562f263ab4fc`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/governance/GovernorUpgradeable.sol`
- release match: exact v5.0.0 to v5.0.2; normalized none
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### anvil `@openzeppelin/contracts-upgradeable/governance/extensions/GovernorCountingSimpleUpgradeable.sol`

- functions: 6; contracts: anvil-anvilgovernordelegate-fe1118, anvil-anvilgovernordelegator-implementation-123641; deployed sha256 `931c4e799cb7`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/governance/extensions/GovernorCountingSimpleUpgradeable.sol`
- release match: exact v5.0.0 to v5.0.2; normalized none
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### anvil `@openzeppelin/contracts-upgradeable/governance/extensions/GovernorSettingsUpgradeable.sol`

- functions: 6; contracts: anvil-anvilgovernordelegate-fe1118, anvil-anvilgovernordelegator-implementation-123641; deployed sha256 `ebbf33d35dde`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/governance/extensions/GovernorSettingsUpgradeable.sol`
- release match: exact v5.0.0 to v5.3.0; normalized v5.4.0 to v5.7.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### anvil `@openzeppelin/contracts-upgradeable/governance/extensions/GovernorStorageUpgradeable.sol`

- functions: 12; contracts: anvil-anvilgovernordelegate-fe1118, anvil-anvilgovernordelegator-implementation-123641; deployed sha256 `240b1b7fadbe`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/governance/extensions/GovernorStorageUpgradeable.sol`
- release match: exact v5.0.0 to v5.0.2; normalized none
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### anvil `@openzeppelin/contracts-upgradeable/governance/extensions/GovernorTimelockControlUpgradeable.sol`

- functions: 2; contracts: anvil-anvilgovernordelegate-fe1118, anvil-anvilgovernordelegator-implementation-123641; deployed sha256 `7a28d94580c3`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/governance/extensions/GovernorTimelockControlUpgradeable.sol`
- release match: exact v5.0.0 to v5.0.2; normalized v5.1.0 to v5.4.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### anvil `@openzeppelin/contracts-upgradeable/governance/extensions/GovernorVotesQuorumFractionUpgradeable.sol`

- functions: 8; contracts: anvil-anvilgovernordelegate-fe1118, anvil-anvilgovernordelegator-implementation-123641; deployed sha256 `41af72239fdd`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/governance/extensions/GovernorVotesQuorumFractionUpgradeable.sol`
- release match: exact v5.0.0 to v5.2.0; normalized none
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### anvil `@openzeppelin/contracts-upgradeable/governance/extensions/GovernorVotesUpgradeable.sol`

- functions: 6; contracts: anvil-anvilgovernordelegate-fe1118, anvil-anvilgovernordelegator-implementation-123641; deployed sha256 `6c68e1ac7cdf`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/governance/extensions/GovernorVotesUpgradeable.sol`
- release match: exact v5.0.0 to v5.0.2; normalized v5.1.0 to v5.6.1
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### anvil `@openzeppelin/contracts-upgradeable/utils/NoncesUpgradeable.sol`

- functions: 2; contracts: anvil-anvilgovernordelegate-fe1118, anvil-anvilgovernordelegator-implementation-123641; deployed sha256 `d63abfbf20ca`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/utils/NoncesUpgradeable.sol`
- release match: exact v5.0.0 to v5.4.0; normalized v5.5.0 to v5.7.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### anvil `@openzeppelin/contracts-upgradeable/utils/cryptography/EIP712Upgradeable.sol`

- functions: 3; contracts: anvil-anvilgovernordelegate-fe1118, anvil-anvilgovernordelegator-implementation-123641, anvil-letterofcredit-singleton-6c22be; deployed sha256 `15f71bb751c9`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/utils/cryptography/EIP712Upgradeable.sol`
- release match: exact v5.0.0 to v5.0.2; normalized v5.1.0 to v5.5.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### anvil `@openzeppelin/contracts/access/AccessControl.sol`

- functions: 12; contracts: anvil-anviltimelock-4eeb7c, anvil-timebasedcollateralpool-singleton-cc437a; deployed sha256 `1086a1ad3788`
- library: OpenZeppelin/openzeppelin-contracts `contracts/access/AccessControl.sol`
- release match: exact v5.0.0 to v5.2.0; normalized v5.3.0 to v5.7.0
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 3, p. 7); 22 normalized statements differ at b027c35
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: names it (Scope (compared with e4f7021), p. 5); same code at f6fea85, but its code is unchanged in the diff from e4f7021 (comments, pragma or imports at most), so the diff did not review it
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: names it (Scope (diff from v5.4.0 c64a1ed), p. 5); same code at 68e4095, but its code is unchanged in the diff from c64a1ed (comments, pragma or imports at most), so the diff did not review it
- result: not credited: no audit names this file at a commit where its code is the same

### anvil `@openzeppelin/contracts/access/Ownable.sol`

- functions: 12; contracts: anvil-collateralvault-5d2725, anvil-letterofcredit-proxy-admin-12225b, anvil-pythpriceoracle-c6f340, anvil-timebasedcollateralpool-beacon-1f00d6, anvil-uniswapliquidator-716321; deployed sha256 `38578bd71c0a`
- library: OpenZeppelin/openzeppelin-contracts `contracts/access/Ownable.sol`
- release match: exact v5.0.0 to v5.7.0; normalized none
  - oz-2017-03: names it (Scope, p. 1); 44 normalized statements differ at 9c5975a
  - oz-2018-10: names it (Introduction, p. 2); 45 normalized statements differ at dac5bcc
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 3, p. 7); 3 normalized statements differ at b027c35
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: its scope does not name this file
- result: not credited: no audit names this file at a commit where its code is the same

### anvil `@openzeppelin/contracts/access/Ownable2Step.sol`

- functions: 9; contracts: anvil-collateralvault-5d2725, anvil-pythpriceoracle-c6f340, anvil-uniswapliquidator-716321; deployed sha256 `90f1f1cdd07c`
- library: OpenZeppelin/openzeppelin-contracts `contracts/access/Ownable2Step.sol`
- release match: exact v5.0.0 to v5.0.2; normalized v5.1.0 to v5.7.0
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 3, p. 7); same code at b027c35 (identical): credited
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: its scope does not name this file
- result: credited by oz-v5-0

### anvil `@openzeppelin/contracts/governance/TimelockController.sol`

- functions: 20; contracts: anvil-anviltimelock-4eeb7c; deployed sha256 `89a4cf0e404a`
- library: OpenZeppelin/openzeppelin-contracts `contracts/governance/TimelockController.sol`
- release match: exact v5.0.0 to v5.2.0; normalized none
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: names it (Scope (other contracts), p. 5); 141 normalized statements differ at ca82221
  - oz-v5-0: names it (Scope Phase 5, p. 9); same code at adbb8c9 (identical): credited
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: names it (Scope (diff from v5.4.0 c64a1ed), p. 5); 10 normalized statements differ at 68e4095
- result: credited by oz-v5-0

### anvil `@openzeppelin/contracts/governance/utils/Votes.sol`

- functions: 8; contracts: anvil-anvil-aeeaa5; deployed sha256 `a51b07bbb6cb`
- library: OpenZeppelin/openzeppelin-contracts `contracts/governance/utils/Votes.sol`
- release match: exact v5.0.0 to v5.0.2; normalized none
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: names it (Scope (other contracts), p. 5); 126 normalized statements differ at ca82221
  - oz-v5-0: names it (Scope Phase 5, p. 9); 39 normalized statements differ at adbb8c9
  - oz-v5-1: names it (Scope Phase 1 (changes since 5.0.0), p. 5); 2 normalized statements differ at aba9ff6
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: names it (Scope (diff from v5.4.0 c64a1ed), p. 6); 21 normalized statements differ at 68e4095
- result: not credited: no audit names this file at a commit where its code is the same

### anvil `@openzeppelin/contracts/proxy/Proxy.sol`

- functions: 2; contracts: anvil-anvilgovernordelegator-00e83d, anvil-letterofcredit-proxy-14db9a; deployed sha256 `5f5081378d4b`
- library: OpenZeppelin/openzeppelin-contracts `contracts/proxy/Proxy.sol`
- release match: exact v5.0.0 to v5.4.0; normalized none
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 2, p. 7); 3 normalized statements differ at 8fff875
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: names it (Scope (diff from v5.4.0 c64a1ed), p. 6); 6 normalized statements differ at 68e4095
- result: not credited: no audit names this file at a commit where its code is the same

### anvil `@openzeppelin/contracts/proxy/beacon/UpgradeableBeacon.sol`

- functions: 2; contracts: anvil-timebasedcollateralpool-beacon-1f00d6; deployed sha256 `26dda9d5bb96`
- library: OpenZeppelin/openzeppelin-contracts `contracts/proxy/beacon/UpgradeableBeacon.sol`
- release match: exact v5.0.0 to v5.7.0; normalized none
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 2, p. 7); 2 normalized statements differ at 8fff875
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: its scope does not name this file
- result: not credited: no audit names this file at a commit where its code is the same

### anvil `@openzeppelin/contracts/proxy/transparent/ProxyAdmin.sol`

- functions: 2; contracts: anvil-letterofcredit-proxy-admin-12225b; deployed sha256 `29419f1bd5a3`
- library: OpenZeppelin/openzeppelin-contracts `contracts/proxy/transparent/ProxyAdmin.sol`
- release match: exact v5.0.0 to v5.0.2; normalized v5.1.0 to v5.7.0
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 2, p. 7); 2 normalized statements differ at 8fff875
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: its scope does not name this file
- result: not credited: no audit names this file at a commit where its code is the same

### anvil `@openzeppelin/contracts/token/ERC1155/utils/ERC1155Holder.sol`

- functions: 2; contracts: anvil-anviltimelock-4eeb7c; deployed sha256 `b121da3ff007`
- library: OpenZeppelin/openzeppelin-contracts `contracts/token/ERC1155/utils/ERC1155Holder.sol`
- release match: exact v5.0.0 to v5.0.2; normalized v5.1.0 to v5.7.0
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 1, p. 6); 12 normalized statements differ at 99a4cfc
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: names it (Scope (compared with e4f7021), p. 6); same code at f6fea85, but its code is unchanged in the diff from e4f7021 (comments, pragma or imports at most), so the diff did not review it
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: names it (Scope (diff from v5.4.0 c64a1ed), p. 7); same code at 68e4095, but its code is unchanged in the diff from c64a1ed (comments, pragma or imports at most), so the diff did not review it
- result: not credited: no audit names this file at a commit where its code is the same

### anvil `@openzeppelin/contracts/token/ERC20/ERC20.sol`

- functions: 9; contracts: anvil-anvil-aeeaa5; deployed sha256 `2d874da1c147`
- library: OpenZeppelin/openzeppelin-contracts `contracts/token/ERC20/ERC20.sol`
- release match: exact v5.0.0 to v5.0.2; normalized v5.1.0
  - oz-2017-03: names it (Scope, p. 1); 137 normalized statements differ at 9c5975a
  - oz-2018-10: names it (Introduction, p. 2); 168 normalized statements differ at dac5bcc
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 1, p. 6); 112 normalized statements differ at 99a4cfc
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: names it (Scope (compared with e4f7021), p. 6); 2 normalized statements differ at f6fea85
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: names it (Scope (diff from v5.4.0 c64a1ed), p. 6); 2 normalized statements differ at 68e4095
- result: not credited: no audit names this file at a commit where its code is the same

### anvil `@openzeppelin/contracts/token/ERC20/extensions/ERC20Votes.sol`

- functions: 2; contracts: anvil-anvil-aeeaa5; deployed sha256 `697a396ebd26`
- library: OpenZeppelin/openzeppelin-contracts `contracts/token/ERC20/extensions/ERC20Votes.sol`
- release match: exact v5.0.0 to v5.0.2; normalized v5.1.0 to v5.7.0
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: names it (Scope (other contracts), p. 5); 160 normalized statements differ at ca82221
  - oz-v5-0: names it (Scope Phase 1, p. 6); 24 normalized statements differ at 99a4cfc
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: names it (Scope (diff from v5.4.0 c64a1ed), p. 6); same code at 68e4095, but its code is unchanged in the diff from c64a1ed (comments, pragma or imports at most), so the diff did not review it
- result: not credited: no audit names this file at a commit where its code is the same

### anvil `@openzeppelin/contracts/token/ERC721/utils/ERC721Holder.sol`

- functions: 1; contracts: anvil-anviltimelock-4eeb7c; deployed sha256 `fa1e231eedfd`
- library: OpenZeppelin/openzeppelin-contracts `contracts/token/ERC721/utils/ERC721Holder.sol`
- release match: exact v5.0.0 to v5.4.0; normalized v5.5.0 to v5.7.0
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: names it (Introduction, p. 2); 8 normalized statements differ at dac5bcc
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 3, p. 8); same code at b027c35 (identical): credited
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: names it (Scope (diff from v5.4.0 c64a1ed), p. 6); same code at 68e4095, but its code is unchanged in the diff from c64a1ed (comments, pragma or imports at most), so the diff did not review it
- result: credited by oz-v5-0

### anvil `@openzeppelin/contracts/utils/Nonces.sol`

- functions: 1; contracts: anvil-anvil-aeeaa5; deployed sha256 `9b4cbb85d1f5`
- library: OpenZeppelin/openzeppelin-contracts `contracts/utils/Nonces.sol`
- release match: exact v5.0.0 to v5.6.1; normalized v5.7.0
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: its scope does not name this file
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: its scope does not name this file
- result: not credited: no audit names this file at a commit where its code is the same

### anvil `@openzeppelin/contracts/utils/cryptography/EIP712.sol`

- functions: 2; contracts: anvil-anvil-aeeaa5, anvil-collateralvault-5d2725; deployed sha256 `27dac0732a01`
- library: OpenZeppelin/openzeppelin-contracts `contracts/utils/cryptography/EIP712.sol`
- release match: exact v5.0.0 to v5.0.2; normalized v5.1.0 to v5.6.1
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: names it (Scope (additional), p. 6); 32 normalized statements differ at 91df66c
  - oz-v5-0: names it (Scope Phase 2, p. 7); 4 normalized statements differ at 8fff875
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: names it (Scope (compared with e4f7021), p. 6); same code at f6fea85, but its code is unchanged in the diff from e4f7021 (comments, pragma or imports at most), so the diff did not review it
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: names it (Scope (diff from v5.4.0 c64a1ed), p. 7); same code at 68e4095, but its code is unchanged in the diff from c64a1ed (comments, pragma or imports at most), so the diff did not review it
- result: not credited: no audit names this file at a commit where its code is the same

### anvil `node_modules/@openzeppelin/contracts-upgradeable/access/Ownable2StepUpgradeable.sol`

- functions: 6; contracts: anvil-passthroughliquidator-singleton-412470, anvil-permit2passthroughliquidator-singleton-a2eac2; deployed sha256 `6c12fae191c6`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/access/Ownable2StepUpgradeable.sol`
- release match: exact v5.0.0 to v5.0.2; normalized v5.1.0 to v5.7.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### anvil `node_modules/@openzeppelin/contracts-upgradeable/access/OwnableUpgradeable.sol`

- functions: 4; contracts: anvil-passthroughliquidator-singleton-412470, anvil-permit2passthroughliquidator-singleton-a2eac2; deployed sha256 `9247b9ad7939`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/access/OwnableUpgradeable.sol`
- release match: exact v5.0.0 to v5.4.0; normalized v5.5.0 to v5.7.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### anvil `node_modules/@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol`

- functions: 6; contracts: anvil-passthroughliquidator-singleton-412470, anvil-permit2passthroughliquidator-singleton-a2eac2; deployed sha256 `da01ed1f405a`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/proxy/utils/UUPSUpgradeable.sol`
- release match: exact v5.0.0 to v5.0.2; normalized v5.1.0 to v5.4.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### anvil `project/lib/openzeppelin-contracts/contracts/proxy/Proxy.sol`

- functions: 1; contracts: anvil-permit2passthroughliquidator-proxy-27b0dd; deployed sha256 `fa8aae37b293`
- library: OpenZeppelin/openzeppelin-contracts `contracts/proxy/Proxy.sol`
- release match: exact v5.5.0 to v5.7.0; normalized none
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 2, p. 7); 9 normalized statements differ at 8fff875
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: names it (Scope (diff from v5.4.0 c64a1ed), p. 6); same code at 68e4095 (identical): credited
- result: credited by oz-v5-6

### origin-arm `dependencies/@openzeppelin-contracts-upgradeable-5.0.2-5.0.2/contracts/token/ERC20/ERC20Upgradeable.sol`

- functions: 45; contracts: origin-arm-etherfi-arm-implementation-6db596, origin-arm-lido-arm-implementation-850da2, origin-arm-susde-arm-ethena-implementation-ebb2b6, origin-arm-usdc-arm-implementation-ef40f3, origin-arm-weth-arm-implementation-e0dba0; deployed sha256 `a671661c93ff`
- library: OpenZeppelin/openzeppelin-contracts `contracts/token/ERC20/ERC20Upgradeable.sol`
- release match: exact none; normalized none
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: its scope does not name this file
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: its scope does not name this file
- result: not credited: no audit names this file at a commit where its code is the same

### strata-usde `@openzeppelin/contracts-upgradeable/access/Ownable2StepUpgradeable.sol`

- functions: 30; contracts: strata-usde-accounting-implementation-5a8d34, strata-usde-aprpairfeed-implementation-74188a, strata-usde-erc20cooldown-implementation-73dfde, strata-usde-jrusde-implementation-e91869, strata-usde-srusde-implementation-e89405, strata-usde-stratacdo-implementation-b3d4f2, strata-usde-susdestrategy-implementation-2b9796, strata-usde-tranchedepositor-implementation-6e5a69, strata-usde-twostepconfigmanager-implementation-0a0e72, strata-usde-unstakecooldown-implementation-d2843c; deployed sha256 `e65937e8c36a`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/access/Ownable2StepUpgradeable.sol`
- release match: exact v5.1.0 to v5.4.0; normalized v5.0.0 to v5.7.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### strata-usde `@openzeppelin/contracts-upgradeable/access/OwnableUpgradeable.sol`

- functions: 20; contracts: strata-usde-accounting-implementation-5a8d34, strata-usde-aprpairfeed-implementation-74188a, strata-usde-erc20cooldown-implementation-73dfde, strata-usde-jrusde-implementation-e91869, strata-usde-srusde-implementation-e89405, strata-usde-stratacdo-implementation-b3d4f2, strata-usde-susdestrategy-implementation-2b9796, strata-usde-tranchedepositor-implementation-6e5a69, strata-usde-twostepconfigmanager-implementation-0a0e72, strata-usde-unstakecooldown-implementation-d2843c; deployed sha256 `9247b9ad7939`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/access/OwnableUpgradeable.sol`
- release match: exact v5.0.0 to v5.4.0; normalized v5.5.0 to v5.7.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### strata-usde `@openzeppelin/contracts-upgradeable/token/ERC20/ERC20Upgradeable.sol`

- functions: 16; contracts: strata-usde-jrusde-implementation-e91869, strata-usde-srusde-implementation-e89405; deployed sha256 `88081920a6d7`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/token/ERC20/ERC20Upgradeable.sol`
- release match: exact v5.3.0; normalized v5.2.0 to v5.7.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### strata-usde `@openzeppelin/contracts-upgradeable/token/ERC20/extensions/ERC20PermitUpgradeable.sol`

- functions: 6; contracts: strata-usde-jrusde-implementation-e91869, strata-usde-srusde-implementation-e89405; deployed sha256 `c538cb63958c`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/token/ERC20/extensions/ERC20PermitUpgradeable.sol`
- release match: exact v5.1.0 to v5.3.0; normalized v5.0.0 to v5.4.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### strata-usde `@openzeppelin/contracts-upgradeable/token/ERC20/extensions/ERC4626Upgradeable.sol`

- functions: 10; contracts: strata-usde-jrusde-implementation-e91869, strata-usde-srusde-implementation-e89405; deployed sha256 `09601d9732e6`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/token/ERC20/extensions/ERC4626Upgradeable.sol`
- release match: exact v5.3.0; normalized v5.4.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### strata-usde `@openzeppelin/contracts-upgradeable/utils/cryptography/EIP712Upgradeable.sol`

- functions: 2; contracts: strata-usde-jrusde-implementation-e91869, strata-usde-srusde-implementation-e89405; deployed sha256 `b8d8b87f4291`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/utils/cryptography/EIP712Upgradeable.sol`
- release match: exact v5.3.0; normalized v5.0.0 to v5.5.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### strata-usde `@openzeppelin/contracts/proxy/Proxy.sol`

- functions: 10; contracts: strata-usde-accounting-a436c5, strata-usde-aprpairfeed-2bb416, strata-usde-erc20cooldown-d6dad1, strata-usde-jrusde-c58d04, strata-usde-srusde-3d7d6f, strata-usde-stratacdo-908b39, strata-usde-susdestrategy-dbf4fb, strata-usde-tranchedepositor-50e850, strata-usde-twostepconfigmanager-0f93ba, strata-usde-unstakecooldown-735edd; deployed sha256 `5f5081378d4b`
- library: OpenZeppelin/openzeppelin-contracts `contracts/proxy/Proxy.sol`
- release match: exact v5.0.0 to v5.4.0; normalized none
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 2, p. 7); 3 normalized statements differ at 8fff875
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: names it (Scope (diff from v5.4.0 c64a1ed), p. 6); 6 normalized statements differ at 68e4095
- result: not credited: no audit names this file at a commit where its code is the same

### tori-finance `@openzeppelin/contracts-upgradeable/access/AccessControlUpgradeable.sol`

- functions: 3; contracts: tori-finance-trusd-implementation-b1d133; deployed sha256 `a5dee9f239e3`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/access/AccessControlUpgradeable.sol`
- release match: exact v5.4.0; normalized v5.0.0 to v5.7.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### tori-finance `@openzeppelin/contracts-upgradeable/access/extensions/AccessControlDefaultAdminRulesUpgradeable.sol`

- functions: 12; contracts: tori-finance-trusd-implementation-b1d133; deployed sha256 `7682ff33903d`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/access/extensions/AccessControlDefaultAdminRulesUpgradeable.sol`
- release match: exact v5.4.0; normalized v5.0.0 to v5.7.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### tori-finance `@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol`

- functions: 3; contracts: tori-finance-trusd-implementation-b1d133; deployed sha256 `2d07bcf97281`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/proxy/utils/UUPSUpgradeable.sol`
- release match: exact v5.3.0 to v5.4.0; normalized v5.0.0 to v5.2.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### tori-finance `@openzeppelin/contracts-upgradeable/token/ERC20/ERC20Upgradeable.sol`

- functions: 9; contracts: tori-finance-trusd-implementation-b1d133; deployed sha256 `5c0c6f1cc199`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/token/ERC20/ERC20Upgradeable.sol`
- release match: exact v5.4.0; normalized v5.2.0 to v5.7.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### tori-finance `@openzeppelin/contracts-upgradeable/token/ERC20/extensions/ERC20BurnableUpgradeable.sol`

- functions: 2; contracts: tori-finance-trusd-implementation-b1d133; deployed sha256 `15b8cfe5d0c0`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/token/ERC20/extensions/ERC20BurnableUpgradeable.sol`
- release match: exact v5.0.0 to v5.4.0; normalized v5.5.0 to v5.6.1
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### tori-finance `@openzeppelin/contracts-upgradeable/token/ERC20/extensions/ERC20PermitUpgradeable.sol`

- functions: 3; contracts: tori-finance-trusd-implementation-b1d133; deployed sha256 `f624b376be44`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/token/ERC20/extensions/ERC20PermitUpgradeable.sol`
- release match: exact v5.4.0; normalized v5.0.0 to v5.3.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### tori-finance `@openzeppelin/contracts-upgradeable/utils/cryptography/EIP712Upgradeable.sol`

- functions: 1; contracts: tori-finance-trusd-implementation-b1d133; deployed sha256 `91c98a39169b`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/utils/cryptography/EIP712Upgradeable.sol`
- release match: exact v5.4.0; normalized v5.0.0 to v5.5.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### tori-finance `@openzeppelin/contracts/access/AccessControl.sol`

- functions: 3; contracts: tori-finance-minting-e16b82; deployed sha256 `93c8ebfe7b36`
- library: OpenZeppelin/openzeppelin-contracts `contracts/access/AccessControl.sol`
- release match: exact v5.4.0 to v5.5.0; normalized v5.0.0 to v5.7.0
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 3, p. 7); 24 normalized statements differ at b027c35
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: names it (Scope (compared with e4f7021), p. 5); same code at f6fea85, but its code is unchanged in the diff from e4f7021 (comments, pragma or imports at most), so the diff did not review it
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: names it (Scope (diff from v5.4.0 c64a1ed), p. 5); same code at 68e4095, but its code is unchanged in the diff from c64a1ed (comments, pragma or imports at most), so the diff did not review it
- result: not credited: no audit names this file at a commit where its code is the same

### tori-finance `@openzeppelin/contracts/access/Ownable.sol`

- functions: 1; contracts: tori-finance-staking-rewards-distributor-a0c49f; deployed sha256 `38578bd71c0a`
- library: OpenZeppelin/openzeppelin-contracts `contracts/access/Ownable.sol`
- release match: exact v5.0.0 to v5.7.0; normalized none
  - oz-2017-03: names it (Scope, p. 1); 44 normalized statements differ at 9c5975a
  - oz-2018-10: names it (Introduction, p. 2); 45 normalized statements differ at dac5bcc
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 3, p. 7); 3 normalized statements differ at b027c35
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: its scope does not name this file
- result: not credited: no audit names this file at a commit where its code is the same

### tori-finance `@openzeppelin/contracts/access/Ownable2Step.sol`

- functions: 3; contracts: tori-finance-staking-rewards-distributor-a0c49f; deployed sha256 `c75345d7b9fe`
- library: OpenZeppelin/openzeppelin-contracts `contracts/access/Ownable2Step.sol`
- release match: exact v5.1.0 to v5.7.0; normalized v5.0.0 to v5.0.2
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 3, p. 7); same code at b027c35 (identical): credited
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: its scope does not name this file
- result: credited by oz-v5-0

### tori-finance `@openzeppelin/contracts/access/extensions/AccessControlDefaultAdminRules.sol`

- functions: 13; contracts: tori-finance-minting-e16b82; deployed sha256 `54c4ee01bdbd`
- library: OpenZeppelin/openzeppelin-contracts `contracts/access/extensions/AccessControlDefaultAdminRules.sol`
- release match: exact v5.4.0; normalized v5.0.0 to v5.7.0
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: names it (Scope (access subfolder), p. 5); 207 normalized statements differ at fa112be
  - oz-v5-0: names it (Scope Phase 3, p. 7); 11 normalized statements differ at b027c35
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: names it (Scope (compared with e4f7021), p. 5); same code at f6fea85, but its code is unchanged in the diff from e4f7021 (comments, pragma or imports at most), so the diff did not review it
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: names it (Scope (diff from v5.4.0 c64a1ed), p. 5); same code at 68e4095, but its code is unchanged in the diff from c64a1ed (comments, pragma or imports at most), so the diff did not review it
- result: not credited: no audit names this file at a commit where its code is the same

### tori-finance `@openzeppelin/contracts/proxy/Proxy.sol`

- functions: 2; contracts: tori-finance-strusd-proxy-280839, tori-finance-trusd-d05801; deployed sha256 `5f5081378d4b`
- library: OpenZeppelin/openzeppelin-contracts `contracts/proxy/Proxy.sol`
- release match: exact v5.0.0 to v5.4.0; normalized none
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 2, p. 7); 3 normalized statements differ at 8fff875
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: names it (Scope (diff from v5.4.0 c64a1ed), p. 6); 6 normalized statements differ at 68e4095
- result: not credited: no audit names this file at a commit where its code is the same

### tori-finance `@openzeppelin/contracts/utils/Pausable.sol`

- functions: 1; contracts: tori-finance-minting-e16b82; deployed sha256 `2c26130748f0`
- library: OpenZeppelin/openzeppelin-contracts `contracts/utils/Pausable.sol`
- release match: exact v5.3.0 to v5.7.0; normalized none
  - oz-2017-03: names it (Scope, p. 1); 45 normalized statements differ at 9c5975a
  - oz-2018-10: names it (Introduction, p. 2); 46 normalized statements differ at dac5bcc
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 3, p. 8); 3 normalized statements differ at b027c35
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: names it (Scope (diff against acd4ff7), p. 4); same code at d4b2e98 (identical): credited
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: its scope does not name this file
- result: credited by oz-v5-3

### tori-finance `node_modules/@openzeppelin/contracts-upgradeable/access/AccessControlUpgradeable.sol`

- functions: 3; contracts: tori-finance-strusd-implementation-656127; deployed sha256 `a5dee9f239e3`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/access/AccessControlUpgradeable.sol`
- release match: exact v5.4.0; normalized v5.0.0 to v5.7.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### tori-finance `node_modules/@openzeppelin/contracts-upgradeable/access/extensions/AccessControlDefaultAdminRulesUpgradeable.sol`

- functions: 12; contracts: tori-finance-strusd-implementation-656127; deployed sha256 `7682ff33903d`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/access/extensions/AccessControlDefaultAdminRulesUpgradeable.sol`
- release match: exact v5.4.0; normalized v5.0.0 to v5.7.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### tori-finance `node_modules/@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol`

- functions: 3; contracts: tori-finance-strusd-implementation-656127; deployed sha256 `2d07bcf97281`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/proxy/utils/UUPSUpgradeable.sol`
- release match: exact v5.3.0 to v5.4.0; normalized v5.0.0 to v5.2.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### tori-finance `node_modules/@openzeppelin/contracts-upgradeable/token/ERC20/ERC20Upgradeable.sol`

- functions: 8; contracts: tori-finance-strusd-implementation-656127; deployed sha256 `5c0c6f1cc199`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/token/ERC20/ERC20Upgradeable.sol`
- release match: exact v5.4.0; normalized v5.2.0 to v5.7.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### tori-finance `node_modules/@openzeppelin/contracts-upgradeable/token/ERC20/extensions/ERC20PermitUpgradeable.sol`

- functions: 3; contracts: tori-finance-strusd-implementation-656127; deployed sha256 `f624b376be44`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/token/ERC20/extensions/ERC20PermitUpgradeable.sol`
- release match: exact v5.4.0; normalized v5.0.0 to v5.3.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### tori-finance `node_modules/@openzeppelin/contracts-upgradeable/token/ERC20/extensions/ERC4626Upgradeable.sol`

- functions: 13; contracts: tori-finance-strusd-implementation-656127; deployed sha256 `8769acf7e5cb`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/token/ERC20/extensions/ERC4626Upgradeable.sol`
- release match: exact v5.4.0; normalized v5.3.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### tori-finance `node_modules/@openzeppelin/contracts-upgradeable/utils/cryptography/EIP712Upgradeable.sol`

- functions: 1; contracts: tori-finance-strusd-implementation-656127; deployed sha256 `91c98a39169b`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/utils/cryptography/EIP712Upgradeable.sol`
- release match: exact v5.4.0; normalized v5.0.0 to v5.5.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### tori-finance `node_modules/@openzeppelin/contracts/access/AccessControl.sol`

- functions: 6; contracts: tori-finance-historical-timelock-a95245; deployed sha256 `93c8ebfe7b36`
- library: OpenZeppelin/openzeppelin-contracts `contracts/access/AccessControl.sol`
- release match: exact v5.4.0 to v5.5.0; normalized v5.0.0 to v5.7.0
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 3, p. 7); 24 normalized statements differ at b027c35
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: names it (Scope (compared with e4f7021), p. 5); same code at f6fea85, but its code is unchanged in the diff from e4f7021 (comments, pragma or imports at most), so the diff did not review it
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: names it (Scope (diff from v5.4.0 c64a1ed), p. 5); same code at 68e4095, but its code is unchanged in the diff from c64a1ed (comments, pragma or imports at most), so the diff did not review it
- result: not credited: no audit names this file at a commit where its code is the same

### tori-finance `node_modules/@openzeppelin/contracts/governance/TimelockController.sol`

- functions: 20; contracts: tori-finance-historical-timelock-a95245; deployed sha256 `4a5946a9ea4a`
- library: OpenZeppelin/openzeppelin-contracts `contracts/governance/TimelockController.sol`
- release match: exact v5.4.0; normalized v5.3.0
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: names it (Scope (other contracts), p. 5); 164 normalized statements differ at ca82221
  - oz-v5-0: names it (Scope Phase 5, p. 9); 5 normalized statements differ at adbb8c9
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: names it (Scope (diff from v5.4.0 c64a1ed), p. 5); 13 normalized statements differ at 68e4095
- result: not credited: no audit names this file at a commit where its code is the same

### tori-finance `node_modules/@openzeppelin/contracts/token/ERC1155/utils/ERC1155Holder.sol`

- functions: 2; contracts: tori-finance-historical-timelock-a95245; deployed sha256 `08dbc044feab`
- library: OpenZeppelin/openzeppelin-contracts `contracts/token/ERC1155/utils/ERC1155Holder.sol`
- release match: exact v5.4.0; normalized v5.0.0 to v5.7.0
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 1, p. 6); 12 normalized statements differ at 99a4cfc
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: names it (Scope (compared with e4f7021), p. 6); same code at f6fea85, but its code is unchanged in the diff from e4f7021 (comments, pragma or imports at most), so the diff did not review it
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: names it (Scope (diff from v5.4.0 c64a1ed), p. 7); same code at 68e4095, but its code is unchanged in the diff from c64a1ed (comments, pragma or imports at most), so the diff did not review it
- result: not credited: no audit names this file at a commit where its code is the same

### tori-finance `node_modules/@openzeppelin/contracts/token/ERC721/utils/ERC721Holder.sol`

- functions: 1; contracts: tori-finance-historical-timelock-a95245; deployed sha256 `fa1e231eedfd`
- library: OpenZeppelin/openzeppelin-contracts `contracts/token/ERC721/utils/ERC721Holder.sol`
- release match: exact v5.0.0 to v5.4.0; normalized v5.5.0 to v5.7.0
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: names it (Introduction, p. 2); 8 normalized statements differ at dac5bcc
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 3, p. 8); same code at b027c35 (identical): credited
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: names it (Scope (diff from v5.4.0 c64a1ed), p. 6); same code at 68e4095, but its code is unchanged in the diff from c64a1ed (comments, pragma or imports at most), so the diff did not review it
- result: credited by oz-v5-0

### treehouse-teth `@chainlink/contracts-ccip/src/v0.8/ccip/pools/LockReleaseTokenPool.sol`

- functions: 10; contracts: treehouse-teth-teth-ccip-lockreleasetokenpool-8113f0; deployed sha256 `e4e6e2c72643`
- result: not a library file: the path names a library only as part of the protocol's own file or folder name

### treehouse-teth `@chainlink/contracts-ccip/src/v0.8/ccip/pools/TokenPool.sol`

- functions: 23; contracts: treehouse-teth-teth-ccip-lockreleasetokenpool-8113f0; deployed sha256 `734676dfc9a1`
- result: not a library file: the path names a library only as part of the protocol's own file or folder name

### treehouse-teth `@chainlink/contracts-ccip/src/v0.8/shared/access/Ownable2Step.sol`

- functions: 3; contracts: treehouse-teth-teth-ccip-lockreleasetokenpool-8113f0; deployed sha256 `19347fd9874f`
- result: not a library file: the path names a library only as part of the protocol's own file or folder name

### treehouse-teth `@openzeppelin/contracts-upgradeable/access/Ownable2StepUpgradeable.sol`

- functions: 2; contracts: treehouse-teth-teth-implementation-d1a622; deployed sha256 `6c12fae191c6`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/access/Ownable2StepUpgradeable.sol`
- release match: exact v5.0.0 to v5.0.2; normalized v5.1.0 to v5.7.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### treehouse-teth `@openzeppelin/contracts-upgradeable/access/OwnableUpgradeable.sol`

- functions: 2; contracts: treehouse-teth-teth-implementation-d1a622; deployed sha256 `9247b9ad7939`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/access/OwnableUpgradeable.sol`
- release match: exact v5.0.0 to v5.4.0; normalized v5.5.0 to v5.7.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### treehouse-teth `@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol`

- functions: 3; contracts: treehouse-teth-teth-implementation-d1a622; deployed sha256 `da01ed1f405a`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/proxy/utils/UUPSUpgradeable.sol`
- release match: exact v5.0.0 to v5.0.2; normalized v5.1.0 to v5.4.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### treehouse-teth `@openzeppelin/contracts-upgradeable/token/ERC20/ERC20Upgradeable.sol`

- functions: 8; contracts: treehouse-teth-teth-implementation-d1a622; deployed sha256 `a671661c93ff`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/token/ERC20/ERC20Upgradeable.sol`
- release match: exact v5.0.0 to v5.0.2; normalized v5.1.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### treehouse-teth `@openzeppelin/contracts-upgradeable/token/ERC20/extensions/ERC20PermitUpgradeable.sol`

- functions: 3; contracts: treehouse-teth-teth-implementation-d1a622; deployed sha256 `2961c5480c43`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/token/ERC20/extensions/ERC20PermitUpgradeable.sol`
- release match: exact v5.0.0 to v5.0.2; normalized v5.1.0 to v5.4.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### treehouse-teth `@openzeppelin/contracts-upgradeable/token/ERC20/extensions/ERC4626Upgradeable.sol`

- functions: 16; contracts: treehouse-teth-teth-implementation-d1a622; deployed sha256 `a163afed3f80`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/token/ERC20/extensions/ERC4626Upgradeable.sol`
- release match: exact v5.0.0 to v5.0.2; normalized none
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### treehouse-teth `@openzeppelin/contracts-upgradeable/utils/cryptography/EIP712Upgradeable.sol`

- functions: 1; contracts: treehouse-teth-teth-implementation-d1a622; deployed sha256 `15f71bb751c9`
- library: OpenZeppelin/openzeppelin-contracts-upgradeable `contracts/utils/cryptography/EIP712Upgradeable.sol`
- release match: exact v5.0.0 to v5.0.2; normalized v5.1.0 to v5.5.0
  - oz-2017-03: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-2018-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-checkpoints-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-erc4626-2022-10: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v4-9: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-0: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-1: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-2: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-3: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-4: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-5: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-rlp-2025-11: states commits of OpenZeppelin/openzeppelin-contracts only
  - oz-v5-6: states commits of OpenZeppelin/openzeppelin-contracts only
- result: not credited: a transpiled upgradeable copy; no audit in the audits/ folder states a commit of OpenZeppelin/openzeppelin-contracts-upgradeable

### treehouse-teth `@openzeppelin/contracts/access/AccessControl.sol`

- functions: 6; contracts: treehouse-teth-teth-timelock-controller-2225da; deployed sha256 `1086a1ad3788`
- library: OpenZeppelin/openzeppelin-contracts `contracts/access/AccessControl.sol`
- release match: exact v5.0.0 to v5.2.0; normalized v5.3.0 to v5.7.0
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 3, p. 7); 22 normalized statements differ at b027c35
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: names it (Scope (compared with e4f7021), p. 5); same code at f6fea85, but its code is unchanged in the diff from e4f7021 (comments, pragma or imports at most), so the diff did not review it
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: names it (Scope (diff from v5.4.0 c64a1ed), p. 5); same code at 68e4095, but its code is unchanged in the diff from c64a1ed (comments, pragma or imports at most), so the diff did not review it
- result: not credited: no audit names this file at a commit where its code is the same

### treehouse-teth `@openzeppelin/contracts/access/Ownable.sol`

- functions: 4; contracts: treehouse-teth-teth-router-efa3fa, treehouse-teth-teth-vault-551d15; deployed sha256 `38578bd71c0a`
- library: OpenZeppelin/openzeppelin-contracts `contracts/access/Ownable.sol`
- release match: exact v5.0.0 to v5.7.0; normalized none
  - oz-2017-03: names it (Scope, p. 1); 44 normalized statements differ at 9c5975a
  - oz-2018-10: names it (Introduction, p. 2); 45 normalized statements differ at dac5bcc
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 3, p. 7); 3 normalized statements differ at b027c35
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: its scope does not name this file
- result: not credited: no audit names this file at a commit where its code is the same

### treehouse-teth `@openzeppelin/contracts/access/Ownable2Step.sol`

- functions: 4; contracts: treehouse-teth-teth-router-efa3fa, treehouse-teth-teth-vault-551d15; deployed sha256 `90f1f1cdd07c`
- library: OpenZeppelin/openzeppelin-contracts `contracts/access/Ownable2Step.sol`
- release match: exact v5.0.0 to v5.0.2; normalized v5.1.0 to v5.7.0
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 3, p. 7); same code at b027c35 (identical): credited
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: its scope does not name this file
- result: credited by oz-v5-0

### treehouse-teth `@openzeppelin/contracts/governance/TimelockController.sol`

- functions: 20; contracts: treehouse-teth-teth-timelock-controller-2225da; deployed sha256 `89a4cf0e404a`
- library: OpenZeppelin/openzeppelin-contracts `contracts/governance/TimelockController.sol`
- release match: exact v5.0.0 to v5.2.0; normalized none
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: names it (Scope (other contracts), p. 5); 141 normalized statements differ at ca82221
  - oz-v5-0: names it (Scope Phase 5, p. 9); same code at adbb8c9 (identical): credited
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: names it (Scope (diff from v5.4.0 c64a1ed), p. 5); 10 normalized statements differ at 68e4095
- result: credited by oz-v5-0

### treehouse-teth `@openzeppelin/contracts/proxy/Proxy.sol`

- functions: 1; contracts: treehouse-teth-teth-d11c45; deployed sha256 `5f5081378d4b`
- library: OpenZeppelin/openzeppelin-contracts `contracts/proxy/Proxy.sol`
- release match: exact v5.0.0 to v5.4.0; normalized none
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 2, p. 7); 3 normalized statements differ at 8fff875
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: names it (Scope (diff from v5.4.0 c64a1ed), p. 6); 6 normalized statements differ at 68e4095
- result: not credited: no audit names this file at a commit where its code is the same

### treehouse-teth `@openzeppelin/contracts/token/ERC1155/utils/ERC1155Holder.sol`

- functions: 2; contracts: treehouse-teth-teth-timelock-controller-2225da; deployed sha256 `b121da3ff007`
- library: OpenZeppelin/openzeppelin-contracts `contracts/token/ERC1155/utils/ERC1155Holder.sol`
- release match: exact v5.0.0 to v5.0.2; normalized v5.1.0 to v5.7.0
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 1, p. 6); 12 normalized statements differ at 99a4cfc
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: names it (Scope (compared with e4f7021), p. 6); same code at f6fea85, but its code is unchanged in the diff from e4f7021 (comments, pragma or imports at most), so the diff did not review it
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: names it (Scope (diff from v5.4.0 c64a1ed), p. 7); same code at 68e4095, but its code is unchanged in the diff from c64a1ed (comments, pragma or imports at most), so the diff did not review it
- result: not credited: no audit names this file at a commit where its code is the same

### treehouse-teth `@openzeppelin/contracts/token/ERC721/utils/ERC721Holder.sol`

- functions: 1; contracts: treehouse-teth-teth-timelock-controller-2225da; deployed sha256 `fa1e231eedfd`
- library: OpenZeppelin/openzeppelin-contracts `contracts/token/ERC721/utils/ERC721Holder.sol`
- release match: exact v5.0.0 to v5.4.0; normalized v5.5.0 to v5.7.0
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: names it (Introduction, p. 2); 8 normalized statements differ at dac5bcc
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 3, p. 8); same code at b027c35 (identical): credited
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: names it (Scope (diff from v5.4.0 c64a1ed), p. 6); same code at 68e4095, but its code is unchanged in the diff from c64a1ed (comments, pragma or imports at most), so the diff did not review it
- result: credited by oz-v5-0

### treehouse-teth `@openzeppelin/contracts/utils/Pausable.sol`

- functions: 1; contracts: treehouse-teth-teth-router-efa3fa; deployed sha256 `6543160582b3`
- library: OpenZeppelin/openzeppelin-contracts `contracts/utils/Pausable.sol`
- release match: exact v5.0.0 to v5.2.0; normalized none
  - oz-2017-03: names it (Scope, p. 1); 48 normalized statements differ at 9c5975a
  - oz-2018-10: names it (Introduction, p. 2); 47 normalized statements differ at dac5bcc
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 3, p. 8); same code at b027c35 (identical): credited
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: names it (Scope (diff against acd4ff7), p. 4); 3 normalized statements differ at d4b2e98
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: its scope does not name this file
- result: credited by oz-v5-0

### treehouse-teth `node_modules/@openzeppelin/contracts/access/Ownable.sol`

- functions: 2; contracts: treehouse-teth-teth-redemption-v3-62fb20; deployed sha256 `38578bd71c0a`
- library: OpenZeppelin/openzeppelin-contracts `contracts/access/Ownable.sol`
- release match: exact v5.0.0 to v5.7.0; normalized none
  - oz-2017-03: names it (Scope, p. 1); 44 normalized statements differ at 9c5975a
  - oz-2018-10: names it (Introduction, p. 2); 45 normalized statements differ at dac5bcc
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 3, p. 7); 3 normalized statements differ at b027c35
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: its scope does not name this file
- result: not credited: no audit names this file at a commit where its code is the same

### treehouse-teth `node_modules/@openzeppelin/contracts/access/Ownable2Step.sol`

- functions: 2; contracts: treehouse-teth-teth-redemption-v3-62fb20; deployed sha256 `90f1f1cdd07c`
- library: OpenZeppelin/openzeppelin-contracts `contracts/access/Ownable2Step.sol`
- release match: exact v5.0.0 to v5.0.2; normalized v5.1.0 to v5.7.0
  - oz-2017-03: the file is not in the library tree at the stated commit
  - oz-2018-10: the file is not in the library tree at the stated commit
  - oz-checkpoints-2022-10: its scope does not name this file
  - oz-erc4626-2022-10: its scope does not name this file
  - oz-v4-9: its scope does not name this file
  - oz-v5-0: names it (Scope Phase 3, p. 7); same code at b027c35 (identical): credited
  - oz-v5-1: its scope does not name this file
  - oz-v5-2: its scope does not name this file
  - oz-v5-3: its scope does not name this file
  - oz-v5-4: its scope does not name this file
  - oz-v5-5: its scope does not name this file
  - oz-rlp-2025-11: its scope does not name this file
  - oz-v5-6: its scope does not name this file
- result: credited by oz-v5-0
