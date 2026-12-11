# Lido CuratedModule upgrade: checker outputs (2026-12-11)

Outputs for the Lido rebuild at block 26,606,129 after the CuratedModule proxy upgrade
(tx `0x7dc0be52b99a08b164af88e01dba740f79114ee29fc6c04ea5f03a11b17ff261`, block 26,506,947). See `STATUS.md` at the
repository root for the change itself.

The checkers are the unmodified scripts of ProofOfAudits/veersec `main` 52c6fb81a, run on Part 2 exports
(`products/proofofaudits/frontend/scripts/part2/export-evidence.vitest.ts`) of this branch and of `main` 922a117:

    python3 docs/evidence/part2-2026-11-28/check_same_code.py <export> <held documents> --out <json>
    python3 docs/evidence/true-negatives-2026-12-03/check_code_changed.py <export> <held documents> --only lido --out <json>
    python3 docs/evidence/true-negatives-2026-12-03/check_not_confirmed.py <export> <held documents> --only lido --out <json>
    python3 docs/evidence/true-negatives-2026-12-03/check_no_report.py <export> <held documents> --only lido --out <json>

| File | What |
|---|---|
| `checker-output-check_same_code-all.txt` | `check_same_code.py` over all 80 protocols, branch export (Lido 3,392 / 0 / 0) |
| `checker-output-check_code_changed-lido.txt` | `check_code_changed.py --only lido`, branch export (136 / 0 / 0) |
| `checker-output-check_not_confirmed-lido.txt` | `check_not_confirmed.py --only lido`, branch export (7 / 45 / 0) |
| `checker-output-check_no_report-lido.txt` | `check_no_report.py --only lido`, branch export (462 / 293 / 0) |
| `checker-output-*-lido-main.txt` | the same three Lido checkers on the export of `main`, with the same held documents |
| `checker-output-*-vs-main.txt` | per-function comparison of each checker's rows (state, category, reason) between `main` and the branch, once by function id and once with the renamed keys mapped to the code they hold (`-proposed` on `main` is `-active` here, `-active` on `main` is `-previous` here) |
| `checker-output-check_same_code-vs-main.txt` | the same comparison for `check_same_code.py`, against its run on `main` |
| `checker-output-tp_gate-curatedmodule.txt` | `tp_gate.gate()` on the 7 source-identical bindings of the CuratedModule implementations (7 PASS) |
| `checker-output-rowdiff-vs-main.txt` | per-function comparison of the two Part 2 exports: rows of other protocols and of the unaffected Lido contracts byte-identical, CuratedModule rows compared by key and by code |

The FAIL rows of `check_not_confirmed.py` (45) and `check_no_report.py` (293) for Lido exist on `main` with the same
counts and the same rows; the FAIL and UNAVAILABLE rows of the all-protocol `check_same_code.py` run belong to later
protocols and are the same on `main`.

The `main` run of `check_same_code.py` used the documents held before three Lido reports were added (Composable
Security EDF on-chain audit `357f3e0d...`, MixBytes two-phase voting `c92a2f23...`, Statemind Lido V2 `2c51f905...`, all
from lidofinance/audits@606ee4f87f49afb4b1d79c49f79e5164ae20507e and checked against their recorded sha256). Its
per-protocol lines equal those of the branch run.
