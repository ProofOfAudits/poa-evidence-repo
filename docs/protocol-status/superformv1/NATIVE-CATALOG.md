# Superform V1 native clone evidence

The minimal-proxy verifier patch applies to evidence commit `6a1224d5255acdb7057d1ff9284e3da7432f5d2b`. The uncompressed patch SHA-256 is `275cd9e077a413256dcde1798fef2b11f36a42d9f4c80668f123076e27d8658f`. [Gzip-compressed verifier patch](./eip1167-evidence-verifier.patch.gz)

The patch verifies both providers' pinned observations, extracts the implementation from each standard 45-byte EIP-1167 runtime, and checks that cloned callables use the verified implementation's ABI and source definitions. Clone addresses and runtime hashes remain independent of the implementation address and hash. The native candidate build ID is `88381874635f4b9ec39b49a442e1aa2338e59c62b23bbe5963bc02adb042d21e`. [Reconciliation](../../../data/drafts/64/closure/native-catalog-reconciliation.json)

The native catalog passed verification. All seven altered fixtures were rejected. The catalog contains 15,234 entries, of which 14,174 belong to 503 minimal proxies. The draft scope evidence still needs the canonical website bindings and the four status checks before release.

The [native catalog candidate archive](./native-catalog-candidate.tar.gz) contains all 65 protocol-specific catalog artifacts and their SHA-256 values. Archive SHA-256 is `debecebe55d73be62ba66487b68d642b88679990d590eb31bcd349801bba2c0c`. The canonical audit-status supplement is recorded separately in the [draft evidence](../../../data/drafts/64/closure/native-status/).
