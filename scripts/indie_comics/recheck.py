#!/usr/bin/env python3
"""Second-pass fuzzy dedupe of a backlog batch vs whole catalog (loose names: brackets/parens content kept & dropped,
TMNT alias, punctuation). Moves fuzzy hits to held. usage: recheck.py <batch.json> <pubregex> [apply]"""
import json, sys, re, pickle, unicodedata
from collections import defaultdict
def L(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower().replace('’', "'").replace('&', 'and')
    s = s.replace('teenage mutant ninja turtles', 'tmnt')
    s = re.sub(r'^the\s+', '', s.strip())
    s = re.sub(r'\s*[-:]?\s*one[- ]shot\b', '', s)
    s = re.sub(r'\bthe\b', ' ', s)
    return s
def keys(s):
    s = L(s); out = set()
    a = re.sub(r'[\(\[][^\)\]]*[\)\]]', '', s)            # drop bracket content
    b = re.sub(r'[\(\[\)\]]', ' ', re.sub(r'\(\d{4}\)', '', s))  # keep bracket content, drop years
    for x in (a, b):
        x = re.sub(r'\b(vol\.?|volume)\s*\d+\b', '', x)
        out.add(re.sub(r'[^a-z0-9]+', '', x))
    return out
def ni(i): return re.sub(r'\s*\(.*?\)', '', str(i)).split(' / ')[0].strip().lstrip('#').lower().lstrip('0') or '0'  # 2026-12-11: 'N / legacy' numbering
def main():
  bf, pubre = sys.argv[1], sys.argv[2]; apply = len(sys.argv) > 3
  rows = pickle.load(open('/tmp/ktvrows.pkl', 'rb'))
  idx = defaultdict(list)
  for r in rows:
      for k in keys(r[1]): idx[(k, ni(r[2]))].append(r)
  b = json.load(open(bf)); keep, hits = [], []
  for r in b['rows']:
      m = []
      for k in keys(r[1]):
          for c in idx.get((k, ni(r[2])), []):
              y = int(c[4][:4]) if c[4][:4].isdigit() else 0
              if re.search(pubre, c[3], re.I) or abs(y - int(r[4][:4])) <= 1: m.append(c[:5])
      if m: hits.append([r[0], r[1], r[2], r[4], m[:3]])
      else: keep.append(r)
  for h in hits: print('HIT', h)
  print('rows', len(b['rows']), 'fuzzy hits', len(hits), 'keep', len(keep))
  if apply:
      b['rows'] = keep; b['addedCount'] = len(keep)
      from collections import Counter; b['byPublisher'] = dict(Counter(r[3] for r in keep))
      b['focus'] += f'; second-pass loose-name recheck dropped {len(hits)}'
      open(bf, 'w').write(json.dumps(b, indent=2) + '\n')
      json.dump(hits, open(bf.split('/')[-1].replace('.json', '.fuzzyheld.json'), 'w'), indent=1)

if __name__ == '__main__': main()