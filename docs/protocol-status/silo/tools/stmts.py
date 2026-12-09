"""Solidity statement comparison: identical (only comments, whitespace, pragma or licence differ), imports-only, or differs."""
import re, difflib

def strip_comments(src):
    out, i, n = [], 0, len(src)
    while i < n:
        c = src[i]
        if c in '"\'':
            j = i + 1
            while j < n and src[j] != c:
                j += 2 if src[j] == '\\' else 1
            out.append(src[i:j + 1]); i = j + 1
        elif src.startswith('//', i):
            j = src.find('\n', i); i = n if j < 0 else j
        elif src.startswith('/*', i):
            j = src.find('*/', i + 2); i = n if j < 0 else j + 2
            out.append(' ')
        else:
            out.append(c); i += 1
    return ''.join(out)

def statements(src):
    s = strip_comments(src)
    s = re.sub(r'pragma\s+[^;]*;', '', s)
    s = re.sub(r'\s+', ' ', s)
    parts = [p.strip() for p in re.split(r'(?<=[;{}])', s)]
    return [p for p in parts if p]

def compare(deployed, reviewed):
    a, b = statements(deployed), statements(reviewed)
    lines = sum(1 for l in difflib.unified_diff(deployed.splitlines(), reviewed.splitlines(), lineterm='', n=0) if (l.startswith('+') or l.startswith('-')) and not l.startswith('+++') and not l.startswith('---'))
    if a == b:
        return {'state': 'identical', 'changed': 0}, lines
    imp = lambda xs: [x for x in xs if not x.startswith('import ')]
    changed = sum(max(i2 - i1, j2 - j1) for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if op != 'equal')
    if imp(a) == imp(b):
        return {'state': 'imports-only', 'changed': changed}, lines
    return {'state': 'differs', 'changed': changed}, lines
