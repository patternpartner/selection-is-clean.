# #763: the registered lines, over whichever pairs have been read.  python3 lab/port/out-763/decide.py     (written while F31 ran its first leg)
import json,math,glob,re,os
from collections import Counter
D='lab/port/out-763/'; U=['collective','u0','u1']; geo=lambda v:math.exp(sum(math.log(max(.01,x)) for x in v)/len(v)); W=lambda t:' '.join('%.2f'%x for x in t)
P=[F for F in ('F31','F32') if len(glob.glob(D+F+'/r-*.json'))==9]; q={k:[] for k in 'new hard tick big start size'.split()}; tell={}; pk=[]; ok6=True
for F in P:
    r={os.path.basename(f)[2:-5]:json.loads(open(f).read().strip().splitlines()[-1]) for f in glob.glob(D+F+'/r-*.json')}
    for u in U:
        s,a,b=r['S-L0-'+u],r['A-L3-'+u],r['B-L3-'+u]; ga,gb=a['kindsNew']-s['kindsNew'],b['kindsNew']-s['kindsNew']
        q['new'].append(gb/ga); q['hard'].append(((b['sum']-s['sum'])/gb)/((a['sum']-s['sum'])/ga)); q['start'].append((b['start'] if not isinstance(b['start'],dict) else b['start']['held'])/(a['start'] if not isinstance(a['start'],dict) else a['start']['held']))
        for k in ('strict','new12','sKinds','held','sum'): tell.setdefault(k,[]).append((b[k]-s[k])/(a[k]-s[k]))
        n={}
        for x in 'AB':
            R=json.loads(json.load(open('/home/user/f763/%s/%s-L3-%s.json'%(F,x,u)))['p'])['rows']; c=Counter(w[20] for w in R); n[x]=sum(v>=.025*len(R) for v in c.values()); al=len(R); ok6&=al>=1000; print(F,x,u,'alive',al,'kinds',n[x],'held',r[x+'-L3-'+u]['held'])
        q['big'].append(n['B']/n['A'])
    K={}
    for x in 'AB':
        t=0
        for L in (1,2,3):
            J=[json.loads(l) for l in open('%s%s/%s-leg%d.jsonl'%(D,F,x,L)) if l.startswith('{')]; k=[j['K'] for j in J if 'K' in j]; t+=k[-1]-k[0]; ok6&=all((j.get('threw') or 0)==0 for j in J)
        K[x]=t
    q['tick'].append(K['B']/K['A'])
    z=dict((m[0],int(m[1])) for m in re.findall(r'(\S+?)\.json.*? gz (\d+) \|',open(D+F+'/size.txt').read())); q['size']+= [z['B-L3-'+u]/z['A-L3-'+u] for u in U]
    if os.path.exists(D+F+'/mem.txt'): print(F,'mem.txt',open(D+F+'/mem.txt').read().strip()[-600:])
for k,n,need in (('new','1 new kinds of skill gained',1.30),('hard','2 their mean hardness',.90),('tick','3 ticks',.85),('big','4 kinds of creature',.80),('start','7 of the start\'s list still done',.90)): print('line %-36s B/A %s  pooled %.3f  needs %.2f  %s'%(n,W(q[k]),geo(q[k]),need,'holds' if geo(q[k])>=need else 'FAILS'))
print('line 1 above 1 in',sum(x>1 for x in q['new']),'of',len(q['new'])); print('line 8 gzipped save',W(q['size']),'pooled %.3f needs <= 1.5'%geo(q['size'])); print('line 6 alive and nothing thrown',ok6,'(reloads: compare the legs\' first rows)')
for k,v in tell.items(): print('told: gained',k,W(v),'pooled %.3f'%geo(v))
