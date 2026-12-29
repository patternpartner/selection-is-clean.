# python3 decide.py READDIR...   (each holds read-leg0.jsonl, read-leg5.jsonl, cost.txt, size.txt, mem.txt, [AB]-leg[1-5].jsonl)
import json,sys,glob
def rd(f): return {j['f']:j for j in map(json.loads,open(f)) if 1}
G={k:[0,0] for k in('kindsNew','strict','new12','sum','common','held','core','sKinds','uKinds','uHeld')}; up=0; n=0; st=[0,0]; va=[]; al=[]; tk={'A':0,'B':0}
for d in sys.argv[1:]:
    R=rd(d+'/read-leg5.jsonl'); S=rd(d+'/read-leg0.jsonl')
    for u in('collective','u0','u1'):
        a,b,s=R['A-L5-'+u],R['B-L5-'+u],S['S-L0-'+u]; g={k:(a[k]-s[k],b[k]-s[k]) for k in G}; n+=1; up+=g['kindsNew'][1]>g['kindsNew'][0]
        for k in G: G[k][0]+=g[k][0]; G[k][1]+=g[k][1]
        st[0]+=a['start']; st[1]+=b['start']; va+=[int(x) for x in b['variety'].split()]; al.append((a['alive'],b['alive']))
        print(d,u,' '.join('%s %.2f'%(k,g[k][1]/g[k][0]) for k in G),'start %.3f'%(b['start']/a['start']),'variety A',a['variety'],'B',b['variety'],'\n   newBy A',a['newBy'],'\n   newBy B',b['newBy'])
    for a in 'AB':
        for f in sorted(glob.glob(d+'/%s-leg[1-5].jsonl'%a)):
            K=[j['K'] for j in map(json.loads,open(f)) if 'K' in j]; tk[a]+=K[-1]-K[0]
r={k:v[1]/v[0] for k,v in G.items()}; t=tk['B']/max(1,tk['A']); print('POOLED',' '.join('%s %.3f'%x for x in r.items()),'start %.3f'%(st[1]/st[0]),'kinds up in',up,'of',n,'alive',al,'ticks B/A %.3f'%t)
f=max(1,t); print('ruled on (over ticks when B ran more):',' '.join('%s %.3f'%(k,r[k]/f) for k in('kindsNew','strict','sum','common'))); r={k:v/f for k,v in r.items()}
print('1 KINDS',r['kindsNew']>=1.25 and up*6>=5*n and r['strict']>=1.2,'| 2 GRADE',r['sum']>=1.2,'| 3 MORE',r['common']>=1.1,'| 3b SKILLS, not cargo',r['uKinds']>=1.2 and r['uHeld']>=1.1,'| 4 NOTHING LOST',st[1]/st[0]>=.97,'| 5 (part) TICKS',t>=.92,'| 6 ALIVE',all(b>=1000 or a<1000 for a,b in al) and sum(va)/len(va)>=100)
for d in sys.argv[1:]:
    for f in('cost.txt','size.txt'):
        try: print(open(d+'/'+f).read()[:3000])
        except OSError: print(d,f,'missing')
    try:
        h={}
        for l in open(d+'/mem.txt'):
            w=l.split()
            if len(w)>3: h[w[1]]=max(h.get(w[1],0),int(w[3]))
        print(d,'highest memory by cores (leg 5: A on 0,1 and B on 2,3):',h)
    except OSError: print(d,'mem.txt missing')
