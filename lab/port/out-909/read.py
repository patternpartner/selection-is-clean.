# #909: kinds never seen before (not at the start, not in an earlier leg of its own run), by pace; and what they are like
import json,os
D='/home/user/s909/'
for u in ('u0','collective','u1'):
    st=set(json.load(open(f'/home/user/h907/read/keys-10-{u}.json'))['kindsNew'])
    for p in (32,64,128):
        seen=set(st); o=[]
        for n in (1,2,3):
            f=f'{D}{p}-{u}/keys-{n}.json'
            if not os.path.exists(f): break
            d=json.load(open(f)); V=dict(zip(d['kindsNew'],d['newV'])); new=set(V)-seen; seen|=set(V); r=open(f'lab/port/out-909/r/{p}-{u}-{n}.json').read(); r=json.loads(r.strip().split('\n')[-1]) if r.strip() else {}
            o.append(f"{len(V)}/{len(new)}/{sum(V[k] for k in new)/max(1,len(new)):.1f}/8th {r.get('eighth')}")
        L=[l for l in open(f'lab/port/out-909/{p}-{u}.log')] if os.path.exists(f'lab/port/out-909/{p}-{u}.log') else []
        print(u,p,'kinds/never seen/grade',' | '.join(o),' ms',[l.split('} ')[1].split(' ms')[0] for l in L],'cuts',[json.loads(l[l.index('{'):l.rindex('}')+1])['aCut'] for l in L])
