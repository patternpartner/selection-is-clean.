# creature-ticks, ticks and finds of the shipped engine (1) and #704's (2).   python3 lab/port/out-704/speed.py
import json,glob,os
for L in range(1,9):
    if not os.path.exists(f'lab/port/out-704/speed{L}.done'): continue
    o=[]
    for a in '12':
        R=[json.loads(l) for l in open(f'lab/port/out-704/speed{L}-{a}.jsonl') if l.startswith('{')]; r=[x for x in R if x.get('slots')][-1]; K=[x['K'] for x in R if 'K' in x]
        o.append({**{k:sum((q[12].get(k) or 0) for q in r['slots']) for k in ('runs','steps','zN','zQ','z8')},'ticks':K[-1]-K[1],'alive':'/'.join(str(q[2]) for q in r['slots'])})
    print('speed',L,'  '.join('%s %.3f'%(k,o[1][k]/o[0][k]) for k in ('runs','ticks','steps','zN','zQ','z8')),o[0]['alive'],o[1]['alive'],'runs M %.2f %.2f'%(o[0]['runs']/1e6,o[1]['runs']/1e6))
