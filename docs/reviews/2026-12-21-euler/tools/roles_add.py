"""Commit roles for Euler reports added in review 2026-12-21 (part 2, 2026-12-22), merged into veersec
docs/evidence/commit-roles-2026-11-30/commit-roles.v1.json.

The full rebuild (build_commit_roles.py) needs every protocol's held documents. This runs the same build() on the new
documents only, with the same occurrence rules and the overrides of those documents, and adds their entries. Entries of
other documents are left byte-identical.

Run:  PYTHONPATH=<pypdf> WEB=<veersec> python3 roles_add.py <pdf dir>
"""
import json, os, sys

WEB = os.environ.get("WEB", "/projects/sandbox/veersec")
CR = os.path.join(WEB, "docs/evidence/commit-roles-2026-11-30")
sys.path.insert(0, CR)
sys.path.insert(0, os.path.join(WEB, "docs/evidence/part2-2026-11-28"))
import build_commit_roles as b  # noqa: E402
import part2lib  # noqa: E402

NEW = {  # document sha256 -> (firm, title); the protocol is euler
    "01232e8b4a81819472a929fc81d2632765a2b86e15e5cc30fb5632d608dc2197": ("yAudit", "Euler Price Oracles review (LidoFundamentalOracle, FixedRateOracle, RateProviderOracle)"),
    "7d39c9b3fb6603efd3fdfdc3fa4fdf5f105f1e78ef4a500de9734d4b7a32af22": ("yAudit", "Euler PendleOracle review"),
    "9157a5f9d2f00817d5df0bb733cd8e4aba27478daba19b75d7cf4d3803bbbdae": ("Electisec", "Euler-price-oracle PR#78 and PR#79 review"),
}


def main(pdf_dir):
    docs = part2lib.Docs(pdf_dir, os.path.join(os.environ.get("EU_SCRATCH", "/projects/sandbox/.scratch/eu"), "s/out/text"))
    registry = part2lib.Registry(docs, [])
    b.OVERRIDES = {k: v for k, v in b.OVERRIDES.items() if any(d.startswith(k[0]) for d in NEW)}
    b.protocol_map = lambda: {d: ["euler"] for d in NEW}
    held = {d: {"firm": f, "title": t} for d, (f, t) in NEW.items()}
    for d in NEW:
        assert docs.held(d), f"{d[:12]} is not in {pdf_dir}"
    data = b.build(docs, held, registry)
    fn = os.path.join(CR, "commit-roles.v1.json")
    cur = json.load(open(fn))
    cur["documents"].update(data)
    with open(fn, "w") as fh:
        fh.write(json.dumps(cur, indent=1, sort_keys=True) + "\n")
    for d, r in data.items():
        print(d[:8], [(c["commit"], c["role"], c["rule"], c["page"]) for c in r["commits"]])


if __name__ == "__main__":
    main(sys.argv[1])
