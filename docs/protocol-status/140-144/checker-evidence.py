"""Reviewed-revision cues and file-scope wording used by the existing status checkers."""
import build_commit_roles
import part2lib


# These reports use the exact mixed-case Solidity contract names in prose, with
# capitalization that differs from their repository paths.
original_names_file = part2lib.names_file
COINSPECT_ARTWORK = "ChickenBonds NFT Artwork We reviewed the contracts in charge of handling and calculating token’s properties across their life cycle (i.e., from egg to hatched chickens)."
COINSPECT_DOC = "30c2cb001876dc53671b972c7319dcb23f10d878ed6121bdde151618d90575d0"
ARTWORK_FILES = {
    "BondNFTArtworkBase.sol", "BondNFTArtworkSwitcher.sol", "ChickenInArtwork.sol",
    "ChickenInData.sol", "ChickenInGenerated.sol", "ChickenInTraitWeights.sol",
    "ChickenOutArtwork.sol", "ChickenOutData.sol", "ChickenOutGenerated.sol",
    "ChickenOutTraitWeights.sol", "CommonData.sol",
}

def names_file(source, deployed_path, repo_path=None, node_contract=None, closure=None):
    result = original_names_file(source, deployed_path, repo_path, node_contract, closure)
    if result:
        return result
    citation = source.get("citation") or {}
    quote = citation.get("quote", "")
    doc = citation.get("documentSha256", "")
    if repo_path == "LUSDChickenBonds/src/BLUSDLPZap.sol" and doc == COINSPECT_DOC and quote == "BLUSDLPZAP":
        return "contract"
    if repo_path == "contracts/Amp.sol" and doc.startswith("eca144366690") and quote.casefold() == "amp":
        return "contract"
    # Section 2 explicitly includes the NFT artwork PR #246. These paths are
    # the members of its NFTArtwork subtree added to the report's reviewed tree.
    directory, _, basename = (repo_path or "").rpartition("/")
    if doc == COINSPECT_DOC and citation.get("page") == 5 and quote == COINSPECT_ARTWORK and directory == "LUSDChickenBonds/src/NFTArtwork" and basename in ARTWORK_FILES:
        return "folder"
    if doc.startswith("4c046efcaaac") and quote == "All smart contracts under /contracts folder." and (repo_path or "").startswith("contracts/"):
        return "folder"
    return None

part2lib.names_file = names_file

# Report role cues that the generic commit parser does not recognize.
ROLE_CUES = {
    ("284d70c3", "339b687"): (4, "as of commit 339b687a63cabd8e16c7e5f2ffd8a761689b4e42"),
    ("30c2cb00", "128e52f"): (4, "as of commit 128e52f14ca1874daa1e31e522c2a309cde05c7d"),
    ("e8a3b2f8", "6be551d"): (2, "No further issues were discovered in https://github.com/gnosis/dex-contracts/commit/6be551d8f0ec2ee0f0fe4c78301e4d303c4"),
    ("f6f7eb9d", "c448ad2"): (4, "Version 1 c448ad22a85596e72ecea75f25cc8fa1797e077a"),
    ("4d8df7ca", "c448ad2"): (4, "Version 1 c448ad22a85596e72ecea75f25cc8fa1797e077a"),
    ("f6f7eb9d", "8f4f9b1"): (4, "Version 2 8f4f9b179e2abe511ddffd9ab181744bff9addba"),
    ("4d8df7ca", "8f4f9b1"): (4, "Version 2 8f4f9b179e2abe511ddffd9ab181744bff9addba"),
}
build_commit_roles.OVERRIDES.update({
    key: {"role": "reviewed", "page": page, "quote": quote, "why": "The report identifies this revision in the scope or review summary. A delta revision applies only to reviewed changes."}
    for key, (page, quote) in ROLE_CUES.items()
})

# G0 Group page 2 explicitly includes these two Solidity package files.
# Resolve them at the npm/yarn integrity from the review commit's lockfile.
from base64 import b64encode
from functools import lru_cache
from hashlib import sha256, sha512
from io import BytesIO
from pathlib import Path
import json
import os
import re
import subprocess
import tarfile

_PACKAGE = "@gnosis.pm/solidity-data-structures"
_REVIEW_LOCKS = {
    "949f2e2f9d05a3570cb4dd5f4d1d54ecd5f5c009": ("package-lock.json", "1.1.0"),
    "6be551d8f0ec2ee0f0fe4c78301e4d303c4d57b6": ("yarn.lock", "1.2.2"),
}
_archive_blobs = {}
_original_entries = part2lib.Repos.entries
_original_blob = part2lib.Repos.blob

@lru_cache(maxsize=2)
def reviewed_dependencies(commit):
    lock_name, version = _REVIEW_LOCKS[commit]
    root = Path(os.environ.get('POA_PR88_SCRATCH', Path(__file__).resolve().parent))
    lock = subprocess.check_output(["git", "-C", str(root / "upstream/gnosis"), "show", f"{commit}:{lock_name}"], text=True)
    if lock_name == "package-lock.json":
        record = json.loads(lock)["dependencies"][_PACKAGE]
        actual_version, integrity = record["version"], record["integrity"]
    else:
        pinned = re.search(r'^"@gnosis\.pm/solidity-data-structures@\^[^"]+":\n  version "([^"]+)"\n  resolved "[^"]+"\n  integrity (sha512-\S+)', lock, re.M)
        assert pinned
        actual_version, integrity = pinned.groups()
    assert actual_version == version
    package = (root / "public" / f"gnosis-npm-{version}.tgz").read_bytes()
    assert integrity == "sha512-" + b64encode(sha512(package).digest()).decode()
    entries = {}
    with tarfile.open(fileobj=BytesIO(package)) as archive:
        for name in ("IdToAddressBiMap.sol", "IterableAppendOnlySet.sol"):
            path = f"contracts/libraries/{name}"
            with archive.extractfile("package/" + path) as member:
                data = member.read()
            oid = "npm-sha256:" + sha256(data).hexdigest()
            _archive_blobs[oid] = data.decode()
            entries[f"node_modules/{_PACKAGE}/{path}"] = oid
    return entries

def entries(repos, repo, commit):
    files = _original_entries(repos, repo, commit)
    if repo.casefold() == "gnosis/dex-contracts" and commit in _REVIEW_LOCKS and files:
        return {**files, **reviewed_dependencies(commit)}
    return files

def blob(repos, repo, oid):
    if repo.casefold() == "gnosis/dex-contracts" and oid in _archive_blobs:
        return _archive_blobs[oid]
    return _original_blob(repos, repo, oid)

part2lib.Repos.entries = entries
part2lib.Repos.blob = blob
