import json,re
ROOT='/workspace/ktv-gapfill'; W=107
cl={c['fid']:c for c in json.load(open('clean_masters-of-the-universe_mondo.json'))}
KEEP=['10482','10466','10485','10484','10499','13633']
HOLD={'10463':'Anti-Eternia He-Man: name-only hits at Mattel (Origins/Masterverse) - cross-maker strict rule',
      '10481':'Prince Adam SDCC 2023: name-only hits at Mattel/Super7',
      '12115':'Clawful (200x Timed): 200x token hit at Mattel Creations 200X',
      '10483':'Scare Glow (Deluxe): name-only Scare Glow hits at Mattel/Super7'}
def clean(s): return s.replace('“','"').replace('”','"').replace('’',"'").replace('‘',"'")
def slug(s): return re.sub(r'[^a-z0-9]+','-',clean(s).lower().replace('&','and')).strip('-')
out=[]
for f in KEEP:
    c=cl[f]; nm=clean(c['name'])
    sub='Mondo Masters of the Universe 1/6'+(f' {c["wave"]} Exclusive' if c['wave'] else '')
    r=dict(id=f'mondo-w{W}-{slug(nm)}-{f}',name=nm,subtitle=sub,line='Mondo Masters of the Universe 1/6',company='mondo',kind='figure',
           releaseDate=f"{c['year']}-01-01",scale='1:6',demand=1.0,
           tags=['mondo','sixth-scale','motu','af-checklist',f'wave{W}','date-precision:year','af411:'+f],source=f'curated-dc-gap-wave{W}')
    if c['retail']: r['msrp']=float(c['retail'])
    out.append(r)
json.dump(out,open(f'{ROOT}/scripts/figure_oneshot/_dc_gap_wave{W}_data.json','w'),indent=1,ensure_ascii=False)
json.dump(dict(source='AF411 MOTU Mondo checklist (cached 2026-11-27)',out=[cl[f] for f in KEEP],cross={f:[cl[f],HOLD[f]] for f in HOLD},held={},not_figures={}),
          open(f'{ROOT}/scripts/figure_oneshot/_af411_checklists_wave{W}.json','w'),indent=1,ensure_ascii=False)
for r in out: print(r['name'],r['releaseDate'][:4],r.get('msrp'))
