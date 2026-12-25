# #811(a): every chained field I hold, every universe, leg by leg: alive at the leg's end, lifetime ticks (K), the law on trial, and law-log entries undone (verdict 0).
# Flags: FALL = alive < 500 at a leg end; RESEED = K fell by > 1,500 between legs (a reload rolls back <= ~500); UNDONE = a log entry with verdict 0 (law reverted).
import json,glob,os,re,sys,collections
files=sorted(set(glob.glob('lab/port/**/*.jsonl',recursive=True)+glob.glob('/home/user/night*/*.jsonl')))
S=collections.defaultdict(list)   # stream -> [(leg, name, K, alive, lawdict)]
for f in files:
    stream=re.sub(r'-leg\d+(-cut|-stopped)?\.jsonl$','',f)
    try: R=[json.loads(l) for l in open(f) if l.startswith('{')]
    except Exception as e: continue
    for r in R:
        if not isinstance(r.get('slots'),list): continue
        leg=r.get('leg') or (int(m.group(1)) if (m:=re.search(r'-leg(\d+)',f)) else 0)
        cut='cut' in f or 'stopped' in f
        for q in r['slots']:
            if not isinstance(q,list) or len(q)<3: continue
            law=next((v for v in q if isinstance(v,dict) and ('log' in v or 'trial' in v)),None)
            S[stream].append((leg,cut,q[0],q[1],q[2],law))
out=[]; nUL=0; undone=collections.Counter(); kept=collections.Counter(); trialAtFall=collections.Counter()
for st,rows in S.items():
    by=collections.defaultdict(list)
    for leg,cut,n,K,al,law in rows: by[n].append((leg,cut,K,al,law))
    for n,L in by.items():
        L.sort(key=lambda x:(x[0],x[1])); prevK=None; seen=set()
        for leg,cut,K,al,law in L:
            nUL+=1; tr=law.get('trial') if law else None
            if law:
                for e in law.get('log') or []:
                    key=(e[1],e[2],e[3])
                    if key in seen: continue
                    seen.add(key); (undone if len(e)>4 and e[4]==0 else kept)[e[1]]+=1
            flags=[]
            if isinstance(al,(int,float)) and al<500: flags.append('FALL')
            if prevK is not None and isinstance(K,(int,float)) and K<prevK-1500: flags.append('RESEED(K %d->%d)'%(prevK,K))
            if flags:
                trialAtFall[tr[0] if tr else None]+=1
                out.append(f'{st} | {n} leg {leg}{" cut" if cut else ""} | alive {al} K {K} | {" ".join(flags)} | trial {tr} | last log {(law or {}).get("log",[])[:3]}')
            prevK=K if isinstance(K,(int,float)) else prevK
print(f'streams {len(S)}, universe-legs {nUL}')
print('\n'.join(out))
print('\nlaw at the flagged moment (trial running):',dict(trialAtFall))
print('distinct log entries undone (verdict 0) by law:',dict(undone.most_common()))
print('distinct log entries kept (verdict 1) by law:',dict(kept.most_common(12)))
