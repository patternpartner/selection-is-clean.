# ticks a leg and the highest page of leg 3, per arm.  python3 legtick.py F31|F32
import json,sys,os
F=sys.argv[1]; T={}
for a in 'AB':
    T[a]=[]
    for L in (1,2,3):
        p='lab/port/out-763/%s/%s-leg%d.jsonl'%(F,a,L)
        if os.path.exists(p): k=[j['K'] for j in map(json.loads,(l for l in open(p) if l.startswith('{'))) if 'K' in j]; T[a].append(k[-1]-k[0])
print(F,T,'B/A',[round(b/a,3) for a,b in zip(T['A'],T['B'])])
