#!/usr/bin/env python3
"""Validate repository consistency. Does not authenticate third-party claims."""
from pathlib import Path
import json
import re
from urllib.parse import unquote

root = Path(__file__).resolve().parents[1]
sources = json.loads((root / 'data/sources.json').read_text())
source_ids = {s['id'] for s in sources}
assert len(source_ids) == len(sources), 'Duplicate source IDs'
incidents = json.loads((root / 'data/incidents.json').read_text())
assert len({i['id'] for i in incidents}) == len(incidents), 'Duplicate incidents'
for incident in incidents:
    assert (root / incident['path']).is_file(), incident['path']
    assert set(incident['sources']) <= source_ids, incident['id']
protocols = json.loads((root / 'data/protocols.json').read_text())['protocols']
assert len({p['slug'] for p in protocols}) == len(protocols)
for p in protocols:
    assert p['stacks_tvl_usd'] is None or p['stacks_tvl_usd'] >= 0
    if p['controls_status'] == 'verified':
        assert p['last_verified_block'] and p['control_evidence'] and p['contracts']
payouts = json.loads((root / 'data/aibtc-payouts-2026-11-19.json').read_text())
assert all(p['status'] == 'success' for p in payouts)
assert sum(int(t['amount']) for p in payouts for t in p['transfers']) == 12000
for p in payouts:
    assert re.fullmatch(r'0x[0-9a-f]{64}', p['tx_id'])
    assert all(t['asset_id'].endswith('.sbtc-token::sbtc-token') for t in p['transfers'])
for path in root.rglob('*.md'):
    for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)', path.read_text()):
        if '://' in target or target.startswith('#'):
            continue
        local = unquote(target.split('#')[0])
        assert (path.parent / local).exists(), f'{path}: missing {local}'
    assert 'BALLOT_URL' not in path.read_text(), f'{path}: ballot URL pending'
print(f'OK: {len(incidents)} case files, {len(sources)} sources, {len(protocols)} directory entries, 5 payouts / 12,000 sats; local links resolve.')
