# Normalization copied from veersec docs/evidence/full-versions-2026-11-21/strict_match.py (comments, whitespace, pragma, licence; imports).
import re, difflib, hashlib
def sha(b): return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()
def _strip_comments(src):
    out, i, n = [], 0, len(src)
    while i < n:
        c = src[i]
        if c in "\"'":
            j = i + 1
            while j < n and src[j] != c: j += 2 if src[j] == "\\" else 1
            out.append(src[i:j + 1]); i = j + 1
        elif src.startswith("//", i):
            j = src.find("\n", i); i = n if j < 0 else j
        elif src.startswith("/*", i):
            j = src.find("*/", i + 2); out.append(" "); i = n if j < 0 else j + 2
        else: out.append(c); i += 1
    return "".join(out)
def _squeeze(src):
    out, i, n = [], 0, len(src)
    while i < n:
        c = src[i]
        if c in "\"'":
            j = i + 1
            while j < n and src[j] != c: j += 2 if src[j] == "\\" else 1
            out.append(src[i:j + 1]); i = j + 1
        elif c.isspace(): i += 1
        else: out.append(c); i += 1
    return "".join(out)
_STRING = r"\"(?:[^\"\\]|\\.)*\"|'(?:[^'\\]|\\.)*'"
def _drop(src, kw):
    rx = re.compile(rf"({_STRING})|\b{kw}\b(?:[^;\"']|{_STRING})*;")
    return rx.sub(lambda m: m.group(1) if m.group(1) is not None else " ", src)
def normalize(src): return _squeeze(_drop(_strip_comments(src), "pragma"))
def without_imports(src): return _squeeze(_drop(_drop(_strip_comments(src), "pragma"), "import"))
def changed_lines(a, b): return sum(1 for l in difflib.unified_diff(a.splitlines(), b.splitlines(), lineterm="", n=0) if l[:1] in "+-" and l[:3] not in ("+++", "---"))
def compare(deployed, reviewed):
    if deployed == reviewed: return 'identical'
    if normalize(deployed) == normalize(reviewed): return 'identical-normalized'
    if without_imports(deployed) == without_imports(reviewed): return 'imports-only'
    return 'differs'
def statements(deployed, reviewed):
    """Changed statements: normalized-line diff count (statements split at ; { })."""
    s = lambda x: [t for t in re.split(r'(?<=[;{}])', normalize(x)) if t]
    return sum(1 for l in difflib.unified_diff(s(reviewed), s(deployed), lineterm="", n=0) if l[:1] in "+-" and l[:3] not in ("+++", "---"))
