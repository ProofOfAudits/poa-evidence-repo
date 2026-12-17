# Verifying protocols 81–85

Run `npm ci`, `npm run check` and `npm run verify` at the evidence repository root. The release ID starts with `5c8ac87f`. The verifier checks the custom Splits route, all wallet reads, the ABI and source spans, pinned-state extensions and manifest. The resulting inventory contains 85 builds and 99,168 callables.

## Website evidence checks

The reference is [veersec at cda502e4](https://github.com/ProofOfAudits/veersec/tree/cda502e49a1b2e970a2a850e88434ee5dc8b2adf). Use a disposable copy of that checkout. Point the frontend’s `public/evidence` to this branch’s `data` and use this branch’s `release.json` as `src/lib/server/evidence/release.generated.json`. Use the Part 2 Vitest export in `scripts/part2`. The full export includes all 85 builds. Restrict the five-product export to `sablierflow,aqua,splitsv1,calibur,entrypoint-v07` in index order.

The unmodified site status calculation on the five products matched their rows in the full export. For the full comparison, indexing candidate lists by protocol before running the existing filters sped up both exports. The original 80-product export with this optimization also matched the unmodified calculation byte for byte.

[The checker patch](checker-registration.patch) registers the five IDs for the existing library version rule, includes the quoted role decisions and applies the existing OpenZeppelin repository distinction to Sablier Flow. Before that registration, the no-report checker flagged three Sablier functions. The reviewed repository was `OpenZeppelin/openzeppelin-contracts` and the installed source was `OpenZeppelin/openzeppelin-contracts-upgradeable`. The checker still requires both repository identities for that rule to apply. The patch changes no site calculation or status thresholds.

Use absolute paths for `BATCH` (this directory), `EXPORT` (the scoped Part 2 export), `PDF` (hash-named reports including the checker fixtures), `PART2_SCRATCH` and `FV_CLONE_DIR`. Export those variables before running the commands below from the disposable website checkout with the Python dependencies installed.

```bash
set -e
git apply --check "$BATCH/checker-registration.patch"
git apply "$BATCH/checker-registration.patch"
export PYTHONPATH="$PWD/docs/evidence/commit-roles-2026-11-30:$PWD/docs/evidence/full-versions-2026-11-21:${PYTHONPATH:-}"
python3 - <<'PY'
import json, os
from pathlib import Path
roles = Path("docs/evidence/commit-roles-2026-11-30/commit-roles.v1.json")
data = json.loads(roles.read_text())
new = json.loads((Path(os.environ["BATCH"]) / "commit-roles.json").read_text())
for digest, record in new["documents"].items():
    old = data["documents"].setdefault(digest, record)
    assert {c["commit"]: c["role"] for c in old["commits"]} == {c["commit"]: c["role"] for c in record["commits"]}
roles.write_text(json.dumps(data))
PY
ids=sablierflow,aqua,splitsv1,calibur,entrypoint-v07
mkdir -p "$PART2_SCRATCH/out"
python3 docs/evidence/part2-2026-11-28/check_same_code.py "$EXPORT" "$PDF" --out "$PART2_SCRATCH/out/same_code.json"
for group in code_changed not_confirmed no_report
do
    python3 "docs/evidence/true-negatives-2026-12-03/check_$group.py" "$EXPORT" "$PDF" --only "$ids" --out "$PART2_SCRATCH/out/$group.json"
done
```

| Scoped check | Passed | Failed | Unavailable |
|---|---:|---:|---:|
| Same code | 133 | 0 | 0 |
| Code changed | 39 | 0 | 0 |
| Not confirmed | 24 | 0 | 0 |
| No report | 4 | 0 | 0 |

A full historical recheck also requires the original bytes of pre-existing reports. Current versions of some older URLs return different hashes or access errors. The scoped totals above only describe the new products.
