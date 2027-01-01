# kinds of skill (not splices: kindsNew) made in common at a reading that no EARLIER reading had, per 10,000 ticks.  python3 -I novel.py DIR(saves, keys) OUT(legs.txt, r/) LEG LEG ...
import sys,os,json
D,O,Ls=sys.argv[1],sys.argv[2],[int(x) for x in sys.argv[3:]]; T={}
for l in open(O+'/legs.txt'):
    w=l.split()
    if w[:1]==['leg']: 
        for x in w[w.index('end')+1:w.index('end')+4]: u,a,t=x.split(':'); T[int(w[1]),u]=int(t)
for u in('u0','collective','u1'):
    seen=set(); was=None; pl=None
    for L in Ls:
        p=f'{D}/keys/L{L}-{u}.txt'; j=f'{O}/r/L{L}-{u}.json'
        if not(os.path.exists(p) and os.path.exists(j)): continue
        K=set(json.load(open(p))['kindsNew']); new=K-seen; back=len((K&seen)-(was or set())); d=json.load(open(j)); n=T[L,u]-T.get((pl,u),0)
        print(f"{u:10} leg {L:2} ticks {T[L,u]:6} kinds {len(K):7} new {len(new):7} a 10k ticks {len(new)/n*1e4:8.0f} kept {len(K&(was or set())):7} come back {back:5} under an eighth {d['eighth']/max(1,d['kindsNew']):.2f} variety {str(d.get('variety')).split()[0]}"); seen|=K; was=K; pl=L
