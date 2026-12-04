#!/usr/bin/env python3
"""Fetch all Metron issues for a publisher, dedupe vs whole catalog, write candidate json.
usage: metron_pub.py <publisher_id> <catalog_pub_name> <id_prefix> [after_date]"""
import json, sys, time, re, pickle, base64, urllib.request, urllib.parse
from pathlib import Path
from collections import defaultdict
OUT = Path(__file__).resolve().parent
U = Path('/home/box/.config/krypton/metron-username').read_text().strip()
P = Path('/home/box/.config/krypton/metron-password').read_text().strip()
AUTH = 'Basic ' + base64.b64encode(f'{U}:{P}'.encode()).decode()
UA = 'KryptonsToyVault/1.0 (personal collection; indie gap fill)'
CACHE = OUT / 'metron_cache'; CACHE.mkdir(exist_ok=True)
last = [0.0]
def get(url):
    ck = CACHE / (re.sub(r'[^A-Za-z0-9]+', '_', url)[-180:] + '.json')
    if ck.exists(): return json.loads(ck.read_text())
    for attempt in range(4):
        w = 3.2 - (time.time() - last[0])
        if w > 0: time.sleep(w)
        last[0] = time.time()
        req = urllib.request.Request(url, headers={'Authorization': AUTH, 'User-Agent': UA})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                d = json.loads(r.read()); ck.write_text(json.dumps(d)); return d
        except urllib.error.HTTPError as e:
            if e.code == 429:
                ra = int(e.headers.get('Retry-After', '30')); print('429 wait', ra, file=sys.stderr)
                if ra > 120: raise SystemExit('metron rate limit long wait')
                time.sleep(ra); continue
            raise
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            print('neterr', e, file=sys.stderr); time.sleep(5); continue
    raise SystemExit('metron failed')

def norm(s):
    s = s.lower().replace('’', "'").replace('&', 'and')
    s = re.sub(r'\(\d{4}\)', '', s); s = re.sub(r'\[.*?\]', '', s)
    s = re.sub(r'^the\s+', '', s.strip())
    s = re.sub(r'\b(vol\.?|volume)\s*\d+\b', '', s)
    return re.sub(r'[^a-z0-9]+', '', s)
def nissue(i): return str(i).strip().lstrip('#').lower().lstrip('0') or '0'

if __name__ == '__main__':
    pid, catpub, prefix = sys.argv[1], sys.argv[2], sys.argv[3]
    after = sys.argv[4] if len(sys.argv) > 4 else None
    q = {'publisher_id': pid}
    if after: q['store_date_range_after'] = after
    url = 'https://metron.cloud/api/issue/?' + urllib.parse.urlencode(q)
    issues = []
    while url:
        d = get(url); issues += d['results']; url = d['next']
    print('metron issues', len(issues), file=sys.stderr)
    series = {}
    for s in {i['series']['id'] for i in issues}:
        series[s] = get(f'https://metron.cloud/api/series/{s}/')
    rows = pickle.load(open('/tmp/ktvrows.pkl', 'rb'))
    idx = defaultdict(list)
    for r in rows:
        y = int(r[4][:4]) if r[4][:4].isdigit() else 0
        idx[(norm(r[1]), nissue(r[2]))].append((y, r[0], r[1], r[3]))
    ids = {r[0] for r in rows}
    cands, dups, other = [], [], []
    for i in issues:
        st = series[i['series']['id']]
        stype = (st.get('series_type') or {}).get('name', '')
        sname = i['series']['name']; yb = i['series'].get('year_began')
        date = i.get('store_date') or i.get('cover_date')
        if not date: other.append(['nodate', i['issue']]); continue
        y = int(date[:4])
        if stype not in ('Ongoing Series', 'Limited Series', 'One-Shot', 'Annual Series', 'Single Issue', 'Mini-Series', 'Maxi-Series'):
            other.append([stype, i['issue']]); continue
        hits = idx.get((norm(sname), nissue(i['number'])), [])
        close = [h for h in hits if abs(h[0] - y) <= 1]
        if close: dups.append([i['issue'], close[0][1]]); continue
        vol = i['series'].get('volume') or 1
        disp = sname
        if hits:  # same name+issue exists from another volume/year -> disambiguate with year
            disp = f'{sname} ({yb})'
            if idx.get((norm(disp) + str(yb), nissue(i['number']))): dups.append([i['issue'], 'x']); continue
        slug = re.sub(r'[^a-z0-9]+', '-', sname.lower()).strip('-')[:40]
        num = str(i['number'])
        rid = f'{prefix}-{slug}-{yb}-{re.sub(r"[^a-z0-9.]+", "-", num.lower())}'
        if rid in ids: dups.append([i['issue'], rid]); continue
        extra = {'streetDate': i['store_date']} if i.get('store_date') else {}
        if i.get('image'): extra['cover'] = i['image']
        cands.append({'row': [rid, disp, num, catpub, i.get('cover_date') or date, '', '', f'{disp} #{num}', 3.99, 'single',
                              0.8 if num == '1' else 0.55, 0, '111827,e5e7eb,f8fafc', extra],
                      'metron': i['id'], 'stype': stype, 'hits_other_year': [h[:2] for h in hits]})
    json.dump({'cands': cands, 'dups': dups, 'other': other}, open(OUT / f'cand_{prefix}_{pid}.json', 'w'), indent=1)
    print(f'cands {len(cands)} dups {len(dups)} other {len(other)}')
