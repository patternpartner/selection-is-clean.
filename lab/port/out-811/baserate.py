# #811(a) base rate: over every slot sample (universes whose cosmos column is logged), how often is any trial running, and how often each law; then the same over the FALL episodes of survey2.
import json,glob,re,collections
files=sorted(set(glob.glob('lab/port/**/*.jsonl',recursive=True)+glob.glob('/home/user/night*/*.jsonl')))
n=0; on=0; by=collections.Counter()
for f in files:
    try: R=[json.loads(l) for l in open(f) if l.startswith('{')]
    except Exception: continue
    for r in R:
        if not isinstance(r.get('slots'),list): continue
        for q in r['slots']:
            if not isinstance(q,list): continue
            law=next((v for v in q if isinstance(v,dict) and ('log' in v or 'trial' in v)),None)
            if law is None: continue
            n+=1; tr=law.get('trial')
            if tr: on+=1; by[tr[0]]+=1
print(f'samples with the law column: {n}; a trial running in {on} ({on/n:.3f})')
print('share of samples with each law on trial (top 15):'); [print(f'  {k:24s} {v/n:.4f}') for k,v in by.most_common(15)]
print('BIRTH_ENERGY_COST on trial in', f'{by["BIRTH_ENERGY_COST"]/n:.4f}', 'of samples')
