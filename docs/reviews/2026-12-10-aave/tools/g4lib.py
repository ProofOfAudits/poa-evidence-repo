"""Helpers for the g4 review: cached GitHub fetches, deployed sources, comparisons, descent checks."""
import hashlib, json, os, re, subprocess, sys, glob

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "web/docs/evidence/full-versions-2026-11-21"))
os.environ.setdefault("FV_CLONE_DIR", os.path.join(HERE, "clones"))
import fvlib  # noqa: E402

EV = os.path.join(HERE, "ev")
DATA = os.path.join(EV, "data")
SUP = os.path.join(DATA, "supplements")
CACHE = os.path.join(HERE, "gh")
os.makedirs(CACHE, exist_ok=True)


def qsha(q):
    return hashlib.sha256(q.encode("utf-8")).hexdigest()


def _cache(key):
    return os.path.join(CACHE, hashlib.sha256(key.encode()).hexdigest()[:32])


def fetch(repo, commit, path):
    """Raw file at repo@commit:path, or None."""
    fn = _cache(f"raw:{repo}@{commit}:{path}")
    if os.path.exists(fn + ".missing"):
        return None
    if not os.path.exists(fn):
        r = subprocess.run(["curl", "-sSfL", "--max-time", "60", "-o", fn, f"https://raw.githubusercontent.com/{repo}/{commit}/{path}"], capture_output=True)
        if r.returncode:
            if os.path.exists(fn):
                os.remove(fn)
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
    """GitHub compare base...head: 'ahead' / 'identical' means head descends from base."""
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


_SRC = {}
_URI = {}


def _uris():
    if not _URI:
        idx = json.load(open(os.path.join(DATA, "catalog/index.json")))
        for f in glob.glob(os.path.join(DATA, "catalog/*.json")):
            b = os.path.basename(f)
            if b.startswith(("pinned-state", "index", "manifest")):
                continue
            try:
                d = json.load(open(f))
            except Exception:
                continue
            for c in d.get("contracts", []) if isinstance(d, dict) else []:
                u = c.get("sourceUri")
                if u:
                    _URI.setdefault(c["id"], []).append(os.path.join(DATA, u.replace("/evidence/", "", 1)))
    return _URI


def sources_of(cid):
    """All source dicts of catalog contract id (one per build file)."""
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
        if not hit:
            hit = [t for k, t in s.items() if k.endswith("/" + sp)]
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
    return bool(c) and (c["state"] == "source-identical" or c.get("statements", {}).get("state") in ("identical", "imports-only"))


def find_version(dep, repo, path, branch=None, pages=3):
    """First (newest) commit on repo history of `path` whose file has the same normalized code as `dep`."""
    for c in path_commits(repo, path, branch, pages):
        rv = fetch(repo, c, path)
        if rv is not None and same(fvlib.code_match(dep, rv, c, repo, path)):
            return c
    return None


def load(name):
    return json.load(open(os.path.join(SUP, name)))


def save(name, d, indent=1, ascii=False):
    with open(os.path.join(SUP, name), "w") as f:
        json.dump(d, f, indent=indent, ensure_ascii=ascii)
        f.write("\n")


def indent_of(name):
    t = open(os.path.join(SUP, name)).read(200)
    m = re.search(r"\n( +)\"", t)
    return len(m.group(1)) if m else 1


def pages(sha):
    for p in (f"{HERE}/txt/{sha}.json", f"{HERE}/txt/{sha}.mismatch.json"):
        if os.path.exists(p):
            return json.load(open(p))
    return None


def descent_verdict(repo, commit, rp, dep, pages=5):
    """Rule 2: is the deployed version in public history descending from the reviewed commit?
    Returns (verdict, versionCommit, equivalentCommit); verdict in descends, descends-equivalent, no-descent, version-not-found."""
    c = find_version(dep, repo, rp, None, pages=pages)
    if not c:
        return "version-not-found", None, None
    if descends(repo, commit, c):
        return "descends", c, None
    rv = fetch(repo, commit, rp)
    for x in path_commits(repo, rp, c, pages=pages):
        t = fetch(repo, x, rp)
        if t is not None and rv is not None and fvlib.compare(rv, t)["state"] == "identical":
            return "descends-equivalent", c, x
    return "no-descent", c, None


def git_blob_sha1(text):
    b = text.encode("utf-8")
    return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()


def blob_commit(repo, path, blob, pages=5):
    """Oldest commit in the path history (default branch) whose file is the git blob `blob`."""
    hit = None
    for c in path_commits(repo, path, None, pages):
        t = fetch(repo, c, path)
        # Consensys lists plain SHA-1 file hashes; accept a git blob hash too.
        if t is not None and blob in (git_blob_sha1(t), hashlib.sha1(t.encode("utf-8")).hexdigest()):
            hit = c
    return hit


def extract_decl(text, name):
    """The source of `contract|library|interface name { ... }` in text (brace-matched), or None."""
    if text is None:
        return None
    m = re.search(r"\b(?:abstract\s+)?(?:contract|library|interface)\s+" + re.escape(name) + r"\b[^{]*\{", text)
    if not m:
        return None
    i, depth = m.end(), 1
    while i < len(text) and depth:
        ch = text[i]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
        i += 1
    return text[m.start():i]


def decl_version(dep_text, name, repo, path, pages=10):
    """Newest commit in the path history whose declaration `name` has the same normalized code as in dep_text."""
    want = extract_decl(dep_text, name)
    if want is None:
        return None, None
    for c in path_commits(repo, path, None, pages):
        got = extract_decl(fetch(repo, c, path), name)
        if got is not None and fvlib.compare(got, want)["state"] in ("identical", "imports-only"):
            return c, want
    return None, want


_PIDC = {}


def pid_contracts(pid):
    """Catalog contract ids of a protocol (current build in index.json)."""
    if pid not in _PIDC:
        idx = json.load(open(os.path.join(DATA, "catalog/index.json")))
        items = idx.get("protocols") or idx.get("catalogs") or idx
        e = next(x for x in items if isinstance(x, dict) and x.get("id") == pid)
        d = json.load(open(os.path.join(DATA, e["dataUrl"].replace("/evidence/", "", 1))))
        _PIDC[pid] = [c["id"] for c in d.get("contracts", [])]
    return _PIDC[pid]


def cids_of(pid, b):
    """The binding's contractIds, or every contract of pid whose sources hold its sourcePath."""
    if b.get("contractIds"):
        return b["contractIds"]
    return [c for c in pid_contracts(pid) if deployed(c, b["sourcePath"])]
