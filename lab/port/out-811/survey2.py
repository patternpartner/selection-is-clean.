# #811(a), refined. Every slot sample in every chained field log I hold, in order per (stream, universe). An EVENT is a universe that had held >= 1,000 creatures falling under 500 (re-armed once it is back over 1,000), or its lifetime
# ticks K falling by > 1,500 between samples (a reseed restarts K; a reload rolls back <= ~500). For each event: the law on trial at the first sample at or under the line, and at the sample before it.
import json,glob,re,collections
files=sorted(set(glob.glob('lab/port/**/*.jsonl',recursive=True)+glob.glob('/home/user/night*/*.jsonl')))
S=collections.defaultdict(list)
for f in files:
    stream=re.sub(r'-leg\d+(-cut|-stopped)?\.jsonl$','',f)
    try: R=[json.loads(l) for l in open(f) if l.startswith('{')]
    except Exception: continue
    legf=int(m.group(1)) if (m:=re.search(r'-leg(\d+)',f)) else 0
    for i,r in enumerate(R):
        if not isinstance(r.get('slots'),list): continue
        leg=r.get('leg') or legf; t=r.get('t',i)
        for q in r['slots']:
            if not isinstance(q,list) or len(q)<3 or not isinstance(q[2],(int,float)): continue
            law=next((v for v in q if isinstance(v,dict) and ('log' in v or 'trial' in v)),None)
            S[(stream,q[0])].append((leg,t,q[1],q[2],law,f))
ev=[]; ul=0; samples=0
for (st,n),rows in S.items():
    rows.sort(key=lambda x:(x[0],x[1])); samples+=len(rows); ul+=len({r[0] for r in rows})
    armed=False; prevK=None; prev=None
    for leg,t,K,al,law,f in rows:
        if al>=1000: armed=True
        tr=law.get('trial') if law else None; ptr=prev[4].get('trial') if prev and prev[4] else None
        if armed and al<500:
            ev.append(('FALL',st,n,leg,t,al,K,tr,ptr,(law or {}).get('log',[])[:2])); armed=False
        elif prevK is not None and isinstance(K,(int,float)) and K<prevK-1500 and prev[0]==leg or (prevK is not None and isinstance(K,(int,float)) and K<prevK-1500 and leg==prev[0]+1):
            ev.append(('RESEED',st,n,leg,t,al,K,tr,ptr,(law or {}).get('log',[])[:2]))
        prevK=K if isinstance(K,(int,float)) else prevK; prev=(leg,t,K,al,law)
print(f'universe streams {len(S)}, universe-legs {ul}, samples {samples}, events {len(ev)}')
c=collections.Counter(); c2=collections.Counter()
for e in ev:
    print(f'{e[0]:6s} {e[1]} | {e[2]} leg {e[3]} t {e[4]} | alive {e[5]} K {e[6]} | trial now {e[7]} | trial before {e[8]} | log {e[9]}')
    c[(e[0],(e[7] or e[8] or [None])[0])]+=1
print('\nevents by kind and law on trial (now, else just before):'); [print(' ',k,v) for k,v in c.most_common()]
