# Tokemak Autopilot evidence draft

Ethereum block 26,392,435. The checkpoint includes the deployed registry, vault and destination routes, the later proxy administrator inventory, and the defining source for discovered callable functions.

The linked-library follow-up reproduces three previously unavailable executable bodies from their callers' compiler inputs and maps 14 callable functions. The standalone addresses still lack the required source-registry confirmation. Four proxy administrators and other versions only have partial registry verification. Reviewed source remains unavailable for several cited phases, including the Hexens SwapRouter review.

The JSON records evidence observations for review. The protocol has no published catalog entry and the four protocol status gates have not passed.

## Vault dependency follow-up

The pinned vault and registry reads identify additional strategy, rewarder, and factory contracts. Four strategy clone routes resolve to three verified implementations. Repeated calls to the two vaults whose strategy pointer is the burn address agree on that pointer, and two providers confirm it has no deployed code.

There are 675 callable entries across the 22 dependency version records. Of these, 441 have both approved source-registry provenance and a matching executable rebuild. Fourteen entries have a reviewed defining-source match. Several factory candidates still fail the runtime rebuild even after retrying the source settings. Other entries still require scope attribution, and the earlier standalone-library registry gaps remain open.

## Factory bytecode reconciliation

Two factories that had appeared to differ now reproduce their pinned runtime. The independent compiler output agrees with the Sourcify recompilation outside the documented relocations. Applying only the validated immutable and CBOR metadata ranges, including metadata embedded in factory-produced bytecode, reproduces the runtime returned by both Ethereum providers.

This resolves the runtime and source provenance for 29 callable entries. Four inherited entries, accessController and getSystemRegistry on each factory, match reviewed defining source. The other 25 still need final audit-scope evidence. Three other factory builds now reproduce the pinned executable after the compiler metadata digests and immutable values are accounted for. These 45 entries still have only partial Blockscout source verification.

The standalone AutopoolFactory now has a documented earlier audit observation for 12 callable entries. GitHub records both path renames from LMPVaultFactory.sol to AutopoolFactory.sol and confirms that the original Halborn-reviewed commit is an ancestor of the change. Halborn's preliminary report covers that earlier file under its page 21 source-folder scope. The deployed defining source differs at that reviewed revision. The final status still depends on completing the applicable later audit comparisons.
