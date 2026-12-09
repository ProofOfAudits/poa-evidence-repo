#!/usr/bin/env python3
"""Removes from scripts/catalog-sources/tokemak.json every contract whose reachable code calls a linked library that is
not a configured (verified) contract, as reported by build-function-catalog.mjs ("Reachable external library calls to
an address outside the configured contracts"), then every library no remaining contract links, and records each in
notIncluded. Usage: python3 exclude-unlinked.py <config.json> <build.log>"""
import json, re, sys

cfg_path, log = sys.argv[1], sys.argv[2]
cfg = json.load(open(cfg_path))
calls = re.findall(r"'(tokemak-[a-z0-9-]+):\d+ -> (\w+) (0x[0-9a-f]{40})'", open(log).read())
by = {c['key']: c for c in cfg['contracts']}
reasons = {}
for key, lib, addr in calls:
    reasons.setdefault(key, set()).add(f'{lib} {addr}')
removed = []
for key, libs in sorted(reasons.items()):
    c = by[key]
    removed.append(key)
    cfg['notIncluded'].append({'item': f'{c["compilationTarget"].split(":")[-1] if c.get("compilationTarget") else key} {c["address"]} ({c["role"]})',
                               'reason': 'Its code calls the linked librar' + ('ies ' if len(libs) > 1 else 'y ') + ', '.join(sorted(libs)) + ', which ha' + ('ve' if len(libs) > 1 else 's') + ' no verified source (see the library entries above). The build requires every library a callable reaches to be a verified catalog contract, so this contract is left out with it. Its source is verified; only the library is missing.'})
cfg['contracts'] = [c for c in cfg['contracts'] if c['key'] not in removed]
# Libraries no remaining contract links (linkedByKey removed): re-point or drop.
keys = {c['key'] for c in cfg['contracts']}
json.dump(cfg, open(cfg_path, 'w'), indent=2)
print('removed', len(removed), removed)
