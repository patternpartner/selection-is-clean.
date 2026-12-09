# Per leg of a field-rate jsonl: outputs and payments per creature-tick, payments a creature an epoch (#546). python3 lab/port/legs.py file.jsonl
import json,sys
from collections import defaultdict
f=sys.argv[1]
legs=defaultdict(list)
for l in open(f):
    try:d=json.loads(l)
    except:continue
    if 'slots' not in d or not d['slots']:continue
    legs[d['leg']].append(d)
print(f)
print('leg  outs/ct  paid/ct  paid/cr/ep  gNew/outs refused/outs full/outs  alive')
for g in sorted(legs):
    ss=legs[g]; a,b=ss[1] if len(ss)>2 else ss[0],ss[-1]
    A={s[0]:s for s in a['slots'] if s and s[12]}; B={s[0]:s for s in b['slots'] if s and s[12]}
    o=p=gn=rf=fu=ct=0;al=0;n=0
    for k in B:
        if k not in A:continue
        ea,eb=A[k][12],B[k][12]; dt=B[k][1]-A[k][1]
        if dt<=0 or eb['outs']<ea['outs']:continue
        av=(A[k][2]+B[k][2])/2
        o+=eb['outs']-ea['outs'];p+=eb['paid']-ea['paid'];gn+=eb['gNew']-ea['gNew'];rf+=eb['refused']-ea['refused'];fu+=eb['full']-ea['full']
        ct+=av*dt;al+=B[k][2];n+=1
    if ct==0:continue
    print(f"{g:3d} {o/ct:8.3f} {p/ct:8.3f} {50*p/ct:10.2f} {gn/o:9.3f} {rf/o:9.3f} {fu/o:8.3f} {al/n:6.0f}")
