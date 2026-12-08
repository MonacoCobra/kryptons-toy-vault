#!/usr/bin/env python3
"""Third pass: Metron '#1' one-shots vs catalog '[nn]' rows (loose name, +-1yr or same pub), plus manual drop list.
usage: recheck_nn.py <batch.json> <pubregex> [drop1|drop2] [apply]"""
import json, sys, re, pickle
from collections import defaultdict
from recheck import keys
bf, pubre = sys.argv[1], sys.argv[2]
drop = set(sys.argv[3].split('|')) if len(sys.argv) > 3 and sys.argv[3] else set()
apply = 'apply' in sys.argv[4:]
rows = pickle.load(open('/tmp/ktvrows.pkl', 'rb'))
nn = defaultdict(list)
for r in rows:
    if r[2].strip().lower() in ('[nn]', 'nn', '', '[ nn ]'):
        for k in keys(r[1]): nn[k].append(r)
b = json.load(open(bf)); keep, hits = [], []
for r in b['rows']:
    if r[1] in drop: hits.append([r[0], r[1], r[2], 'manual-drop']); continue
    ks = keys(r[1]) | keys(f'{r[1]} #{r[2]}') | keys(f'{r[1]} {r[2]}') | (keys(r[1].split(':')[0]) if ':' in r[1] else set())
    if r[2] != '1': keep.append(r); continue  # only one-shot style #1 vs [nn]
    m = []
    for k in ks:
        for c in nn.get(k, []):
            y = int(c[4][:4]) if c[4][:4].isdigit() else 0
            if re.search(pubre, c[3], re.I) or abs(y - int(r[4][:4])) <= 1: m.append(c[:5])
    if m: hits.append([r[0], r[1], r[2], r[4], m[:2]])
    else: keep.append(r)
for h in hits: print('HIT', h)
print('rows', len(b['rows']), 'nn/manual hits', len(hits), 'keep', len(keep))
if apply:
    b['rows'] = keep; b['addedCount'] = len(keep)
    from collections import Counter; b['byPublisher'] = dict(Counter(r[3] for r in keep))
    b['focus'] += f'; [nn] one-shot/manual recheck dropped {len(hits)}'
    open(bf, 'w').write(json.dumps(b, indent=2) + '\n')
    json.dump(hits, open(bf.split('/')[-1].replace('.json', '.nnheld.json'), 'w'), indent=1)
