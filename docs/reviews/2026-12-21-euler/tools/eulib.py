"""Helpers for the Euler review (2026-12-21): cached GitHub fetches, deployed sources, comparisons, descent checks,
held report text, commit roles. Adapted from docs/reviews/2026-12-10-g4/tools/g4lib.py.

Environment:
  EV        this repository (default: two levels above this folder's parent)
  WEB       veersec checkout (fvlib.py and commit roles), default /projects/sandbox/veersec
  EU_CACHE  cache folder for GitHub reads (default <scratch>/gh)
  EU_TXT    folder of held report texts <sha256>.json (pages, links), made with fvlib.pdf_pages
"""
import glob, hashlib, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
EV = os.environ.get("EV", os.path.abspath(os.path.join(HERE, "../../../..")))
WEB = os.environ.get("WEB", "/projects/sandbox/veersec")
SCRATCH = os.environ.get("EU_SCRATCH", "/projects/sandbox/.scratch/eu")
sys.path.insert(0, os.path.join(WEB, "docs/evidence/full-versions-2026-11-21"))
os.environ.setdefault("FV_CLONE_DIR", os.path.join(SCRATCH, "clones"))
import fvlib  # noqa: E402

DATA = os.path.join(EV, "data")
SUP = os.path.join(DATA, "supplements")
CACHE = os.environ.get("EU_CACHE", os.path.join(SCRATCH, "gh"))
TXT = os.environ.get("EU_TXT", os.path.join(SCRATCH, "pdf/txt"))
os.makedirs(CACHE, exist_ok=True)
CATALOG = os.environ.get("EU_CATALOG", "catalog/euler-ddbd443b17f4bfc7.json")  # current build (2026-12-22: adds the oracle adapters, hooks and IRMs)
SUPP = "full-version-euler.v1.json"
SEARCH = "full-version-euler-audit-search.v1.json"


def qsha(q):
    return hashlib.sha256(q.encode("utf-8")).hexdigest()


def _cache(key):
    return os.path.join(CACHE, hashlib.sha256(key.encode()).hexdigest()[:32])


def fetch(repo, commit, path):
    """Raw file at repo@commit:path, or None (cached)."""
    fn = _cache(f"raw:{repo}@{commit}:{path}")
    if os.path.exists(fn + ".missing"):
        return None
    if not os.path.exists(fn):
        r = subprocess.run(["curl", "-sSfL", "--max-time", "60", "-o", fn,
                            f"https://raw.githubusercontent.com/{repo}/{commit}/{path}"], capture_output=True)
        if r.returncode:
            if os.path.exists(fn):
                os.remove(fn)
            if b"404" in r.stderr:
                open(fn + ".missing", "w").close()
            return None
    return open(fn, encoding="utf-8", errors="replace").read()


def ghapi(url):
    fn = _cache("api:" + url)
    if os.path.exists(fn):
        return json.load(open(fn))
    r = subprocess.run(["gh", "api", url], capture_output=True, text=True)
    out = json.loads(r.stdout) if r.returncode == 0 and r.stdout.strip() else {"_error": (r.stderr or r.stdout)[:300]}
    if "_error" not in out or "Not Found" in out["_error"] or "No common ancestor" in out["_error"]:
        json.dump(out, open(fn, "w"))
    return out


def compare_status(repo, base, head):
    o = ghapi(f"repos/{repo}/compare/{base}...{head}?per_page=1")
    return o.get("status") or o.get("_error")


def descends(repo, base, head):
    return compare_status(repo, base, head) in ("ahead", "identical")


def path_commits(repo, path, sha=None, pages=3):
    out = []
    for p in range(1, pages + 1):
        u = f"repos/{repo}/commits?path={path}&per_page=100&page={p}" + (f"&sha={sha}" if sha else "")
        o = ghapi(u)
        if not isinstance(o, list) or not o:
            break
        out += [c["sha"] for c in o]
        if len(o) < 100:
            break
    return out


def commit_prs(repo, sha):
    o = ghapi(f"repos/{repo}/commits/{sha}/pulls")
    return [(p["number"], p["title"]) for p in o] if isinstance(o, list) else []


def range_commits(repo, base, head, path):
    """Commits in base..head (head's history, not in base's) that touch path, oldest first."""
    inbase = set(path_commits(repo, path, base, pages=10))
    return [c for c in reversed(path_commits(repo, path, head, pages=10)) if c not in inbase]


_SRC = {}
_URI = {}


def _uris():
    if not _URI:
        d = json.load(open(os.path.join(DATA, CATALOG)))
        for c in d.get("contracts", []):
            u = c.get("sourceUri")
            if u:
                _URI.setdefault(c["id"], []).append(os.path.join(DATA, u.replace("/evidence/", "", 1)))
    return _URI


def sources_of(cid):
    if cid in _SRC:
        return _SRC[cid]
    out = []
    for f in sorted(set(_uris().get(cid, []))):
        s = json.load(open(f))["sources"]
        out.append({k: (v["content"] if isinstance(v, dict) else v) for k, v in s.items()})
    _SRC[cid] = out
    return out


def deployed(cid, sp):
    out = []
    for s in sources_of(cid):
        hit = [t for k, t in s.items() if k == sp]
        out += hit
    return out


def one_deployed(cid, sp):
    ds = deployed(cid, sp)
    assert ds, (cid, sp)
    assert all(fvlib.sha(x) == fvlib.sha(ds[0]) for x in ds), (cid, sp, len(ds))
    return ds[0]


def cm(dep, repo, commit, rp):
    rv = fetch(repo, commit, rp)
    return fvlib.code_match(dep, rv, commit, repo, rp) if rv is not None else None


def same(c):
    return bool(c) and (c["state"] == "source-identical" or (c.get("statements") or {}).get("state") in ("identical", "imports-only"))


def stmt(c):
    if c is None:
        return "file absent"
    st = (c.get("statements") or {})
    if c["state"] == "source-identical":
        return "identical"
    if st.get("state") in ("identical", "imports-only"):
        return "same normalized code"
    return f"{st.get('changed')} normalized statements differ"


def find_version(dep, repo, path, branch=None, pages=5):
    """Newest commit on repo history of `path` whose file has the same normalized code as `dep`."""
    for c in path_commits(repo, path, branch, pages):
        rv = fetch(repo, c, path)
        if rv is not None and same(fvlib.code_match(dep, rv, c, repo, path)):
            return c
    return None


_REPOS = None


def descent_verdict(repo, commit, rp, dep, pages=5):
    """Rule 2 (K2) with the checkers' implementation (veersec docs/evidence/rules-2026-12-21/rules1221.descent): the
    deployed version is any branch's commit holding the deployed code. Returns (verdict, version, equivalent)."""
    global _REPOS
    sys.path.insert(0, os.path.join(WEB, "docs/evidence/rules-2026-12-21"))
    sys.path.insert(0, os.path.join(WEB, "docs/evidence/part2-2026-11-28"))
    import rules1221, part2lib
    if _REPOS is None:
        _REPOS = part2lib.Repos()
    v = rules1221.descent(_REPOS, repo, commit, rp, dep)
    if v["verdict"] == "unavailable":
        raise SystemExit(f"{repo} cannot be cloned for the descent check")
    return v["verdict"], v.get("version"), v.get("equivalent")


def load(name):
    return json.load(open(os.path.join(SUP, name)))


def save(name, d, indent=1):
    with open(os.path.join(SUP, name), "w") as f:
        json.dump(d, f, indent=indent, ensure_ascii=False)
        f.write("\n")


def pages(sha):
    p = os.path.join(TXT, f"{sha}.json")
    return json.load(open(p))["pages"] if os.path.exists(p) else None


def norm_ws(s):
    return re.sub(r"\s+", " ", s).strip()


def quote_on_page(sha, page, quote):
    ps = pages(sha)
    return bool(ps) and 0 < page <= len(ps) and norm_ws(quote) in norm_ws(ps[page - 1])


_ROLES = None


def roles():
    global _ROLES
    if _ROLES is None:
        _ROLES = json.load(open(os.path.join(WEB, "docs/evidence/commit-roles-2026-11-30/commit-roles.v1.json")))["documents"]
    return _ROLES


def role(doc, commit):
    e = roles().get(doc)
    if not e or not commit:
        return None
    for c in e["commits"]:
        if commit.startswith(c["commit"]) and (len(commit) <= 7 or c["full"].startswith(commit) or commit.startswith(c["full"])):
            return c
    return None
