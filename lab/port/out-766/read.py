#!/usr/bin/env python3
# #766: python3 read.py DIR   the page's memory and ticks, both legs, both arms (A on cores 0,1 in leg 1, on 2,3 in leg 2)
import json,sys
D=sys.argv[1]; T={}
for l in '12':
    M={}
    for x in open(f'{D}/mem{l}.txt'):
        v=x.split(); 
        if len(v)==4: M.setdefault(v[1],[]).append((int(v[2]),int(v[3])))
    for a in 'AB':
        m=M['0,1' if (a=='A')==(l=='1') else '2,3']; rows=[json.loads(x) for x in open(f'{D}/{a}-leg{l}.jsonl')]; k=[r for r in rows if 'K' in r and r['t']<=660]; s=[r for r in rows if r.get('slots')]; d=k[-1]['K']-k[0]['K']; T[a]=T.get(a,0)+d
        print(a,'leg',l,'highest',max(x[1] for x in m),'mean',sum(x[0] for x in m)//len(m),'| ticks',d,'threw',max(r.get('threw',0) for r in k),[(x[0],x[2],x[16]['q'],x[16]['l']) for x in (s[-1]['slots'] if s else [])])
print('ticks B/A',round(T['B']/T['A'],3))
