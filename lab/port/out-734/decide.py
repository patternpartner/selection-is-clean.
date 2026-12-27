# python3 decide.py READDIR...   (each holds read-leg5.jsonl, read-leg0.jsonl, cost.txt)
import json,sys
def rd(f): return {j['f']:j for j in map(json.loads,open(f)) if 1}
G={k:[0,0] for k in('kindsNew','strict','new12','sum','raw','common','held','core')}; up=0; n=0; st=[0,0]; va=[]; al=[]
for d in sys.argv[1:]:
    R=rd(d+'/read-leg5.jsonl'); S=rd(d+'/read-leg0.jsonl')
    for u in('collective','u0','u1'):
        a,b,s=R['A-L5-'+u],R['B-L5-'+u],S['S-L0-'+u]; g={k:(a[k]-s[k],b[k]-s[k]) for k in G}; ran=b['ni']>12; n+=ran; no=globals().get('no',0)+(not ran)
        for k in G: G[k][0]+=g[k][0]; G[k][1]+=g[k][1]
        up+=ran and g['kindsNew'][1]>g['kindsNew'][0]; st[0]+=a['start']; st[1]+=b['start']; va+=[int(x) for x in b['variety'].split()]; al.append((a['alive'],b['alive']))
        print(d,u,' '.join('%s %.2f'%(k,g[k][1]/g[k][0]) for k in G),'start %.3f'%(b['start']/a['start']),'inputs',a['ni'],b['ni'],'needing 13+',sum(int(x) for x in b['needs'].split()[12:]),'variety',b['variety'],'\n    mean grade by inputs 5-16: start',s['meanBy'],'| A',a['meanBy'],'| B',b['meanBy'])
r={k:v[1]/v[0] for k,v in G.items()}; print('POOLED',' '.join('%s %.3f'%x for x in r.items()),'start %.3f'%(st[1]/st[0]),'kinds up in',up,'of',n,'that opened a 13th input;',no,'did not','alive',al)
print('1 KINDS',r['kindsNew']>=1.2 and up*6>=5*n,'| 1b STRICT',r['strict']>=1.1,'| 2 GRADE',r['sum']>=1.1,'| 3 NOT FEWER',r['held']>=.9 and r['common']>=.9,'| 4 NOTHING LOST',st[1]/st[0]>=.97,'| 6 ALIVE',all(b>=1000 or a<1000 for a,b in al) and sum(va)/len(va)>=100,'| 5: read cost.txt, size.txt, mem.txt')
for d in sys.argv[1:]:
    for f in('cost.txt','size.txt'):
        try: print(open(d+'/'+f).read()[:3000])
        except OSError: print(d,f,'missing')
