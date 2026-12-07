#!/usr/bin/env python3
"""Filter metron candidates (same-publisher any-year dup, unreleased) and write backlog batch.
usage: mkbatch.py <worktree> <batch_id> <title> <cand.json> <pubregex> [dropseries|...]"""
import json, sys, re, pickle
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from metron_pub import norm, nissue
wt, bid, title, cf, pubre = sys.argv[1:6]
drop = set(sys.argv[6].split('|')) if len(sys.argv) > 6 and sys.argv[6] else set()
import datetime
TODAY = datetime.date.today().isoformat()
rows = pickle.load(open('/tmp/ktvrows.pkl', 'rb'))
same = {(norm(r[1]), nissue(r[2])) for r in rows if re.search(pubre, r[3], re.I)}
d = json.load(open(cf))
keep, held = [], []
for x in d['cands']:
    r = x['row']; sd = r[13].get('streetDate') or r[4]
    base = re.sub(r'\s*\(\d{4}\)$', '', r[1])
    if sd > TODAY: held.append([r[0], 'unreleased', sd]); continue
    if (norm(base), nissue(r[2])) in same: held.append([r[0], 'same-pub-other-year']); continue
    if base in drop or r[1] in drop: held.append([r[0], 'manual-drop']); continue
    keep.append(r)
keep.sort(key=lambda r: (r[4], r[1]), reverse=True)
from collections import Counter
bp = Counter(r[3] for r in keep)
out = Path(wt) / 'src/data/comic-backlog' / f'{bid}.json'
out.write_text(json.dumps({
  'id': bid, 'title': title, 'created': TODAY, 'status': 'queued',
  'focus': f'US indie expansion via Metron API publisher issue lists (single-issue series types only; trades/GNs skipped); deduped vs whole catalog by normalized series+issue (+/-1yr cross-publisher, any year same publisher); unreleased solicitations held. held={len(held)}',
  'source': 'metron-api', 'addedCount': len(keep), 'byPublisher': dict(bp), 'rows': keep,
  'conventions': {'floor': '1938-01-01', 'dates': 'Metron cover_date; streetDate = Metron store_date', 'msrp': '3.99 placeholder (Metron list has no price)', 'covers': 'Metron cover image URL'}}, indent=2) + '\n')
json.dump(held, open(Path(cf).with_suffix('.held.json'), 'w'), indent=1)
print('kept', len(keep), 'held', len(held), Counter(h[1] for h in held))
