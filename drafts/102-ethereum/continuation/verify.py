"""Check the isolated draft and cross-file references offline with Python 3."""

import csv
import hashlib
import json
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CATALOG = ROOT / "catalog"


def rows(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as file:
        yield from csv.DictReader(file)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check():
    incidents = list(rows("remaining.csv"))
    expected = [n for n in range(1, 349) if n not in (1, 3, 4)]
    require([int(r["Queue"]) for r in incidents] == expected, "Queue order")
    blocks = {}
    for r in rows("blocks.csv"):
        midnight = datetime.fromisoformat(r["UTC date"] + "T00:00:00+00:00").timestamp()
        require(int(r["Prior timestamp"]) < midnight <= int(r["Successor timestamp"]), r["Label"])
        blocks[r["Queue"]] = r["Prior block"]
    observed = {}
    for r in rows("chain.csv"):
        require(blocks[r["Queue"]] == r["Prior block"], r["Label"])
        if r["Isolated build"]:
            observed[r["Ethereum address"]] = r["Block 26392435 runtime Keccak-256"]
    compiled = {r["Ethereum address"]: r["Pinned runtime Keccak-256"] for r in rows("runtime.csv")}
    require(compiled == observed and len(compiled) == 39, "Address and runtime comparison")

    manifest = json.loads((CATALOG / "manifest.json").read_text())
    for name, digest in manifest["files"].items():
        file = (CATALOG / name).resolve()
        require(CATALOG in file.parents, name)
        require(hashlib.sha256(file.read_bytes()).hexdigest() == digest, name)
    docs = {r["SHA-256"] for r in rows("../documents.csv")}
    for r in rows("report-addresses.csv"):
        digest = r["PDF SHA-256"]
        name = f"{r['Product']}-{r['Key']}-{digest[:16]}.json"
        envelope = json.loads((CATALOG / "reports" / name).read_text())
        require(digest in docs and envelope["validation"]["valid"], name)
        require(envelope["candidate"]["origin"]["contentSha256"] == digest, name)

    index = json.loads((CATALOG / "index.json").read_text())
    expected_calls = set()
    for entry in index["protocols"]:
        file = CATALOG / Path(entry["dataUrl"]).name
        data = json.loads(file.read_text())
        addresses = {x["id"]: x["address"].lower() for x in data["contracts"]}
        for fn in data["functions"]:
            address = addresses[fn["contractId"]]
            require(data["nodes"][fn["nodeId"]]["sourcePath"], fn["signature"])
            expected_calls.add((address, fn["signature"]))
    table = list(rows("callables.csv"))
    actual = {(r["Ethereum address"].lower(), r["Signature"]) for r in table}
    require(len(actual) == len(table) == 1196 and expected_calls == actual, "Callable inventory")
    print(f"Checked {len(incidents)} records, {len(blocks)} block pairs and {len(actual)} callables.")


if __name__ == "__main__":
    check()
