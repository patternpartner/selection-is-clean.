# #774: the registered lines, over whichever pairs have been read.  python3 lab/port/out-774/decide.py     (written while F34 ran its first leg)
import sys,json,math,glob,re,os
from collections import Counter
D='lab/port/out-774/'; U=['collective','u0','u1']; geo=lambda v:math.exp(sum(math.log(max(.01,x)) for x in v)/len(v)); W=lambda t:' '.join('%.2f'%x for x in t)
P=[F for F in (sys.argv[1:] or ('F36','F37')) if len(glob.glob(D+F+'/r-*.json'))==9]; q={k:[] for k in 'new hard tick big start size uh uk steps asked quarter eighth'.split()}; tell={}; ok6=True; bigB=[]; mem=[]
sc=lambda x:x['held'] if isinstance(x,dict) else x
for F in P:
    r={os.path.basename(f)[2:-5]:json.loads(open(f).read().strip().splitlines()[-1]) for f in glob.glob(D+F+'/r-*.json')}; z=dict(l.split() for l in open(D+F+'/size.txt'))
    for u in U:
        s,a,b=r['S-L0-'+u],r['A-L3-'+u],r['B-L3-'+u]
        q['new'].append((b['strict']-s['strict'])/(a['strict']-s['strict'])); q['hard'].append(((b['sum']-s['sum'])/(b['kindsNew']-s['kindsNew']))/((a['sum']-s['sum'])/(a['kindsNew']-s['kindsNew'])))
        q['asked'].append((b['sKinds']-s['sKinds'])/(a['sKinds']-s['sKinds'])); q['quarter'].append((b['kindsNew']-s['kindsNew'])/(a['kindsNew']-s['kindsNew'])); q['eighth'].append((b['eighth']-s['eighth'])/(a['eighth']-s['eighth'])); print(F,u,'new kinds between an eighth and a quarter of noise: A %.2f B %.2f of all'%tuple(1-(v['eighth']-s['eighth'])/(v['kindsNew']-s['kindsNew']) for v in (a,b)))
        q['start'].append(sc(b['start'])/sc(a['start'])); q['uh'].append(sc(b['uHeld'])/sc(a['uHeld'])); q['uk'].append(b['uKinds']/a['uKinds']); q['size'].append(int(z['B-L3-'+u])/int(z['A-L3-'+u]))
        for k in ('kindsNew','new12','sKinds','held','sum','common'): tell.setdefault(k,[]).append((b[k]-s[k])/max(1,a[k]-s[k]))
        n={}
        for x in 'AB':
            R=json.loads(json.load(open('/home/user/f774/%s/%s-L3-%s.json'%(F,x,u)))['p'])['rows']; c=Counter(w[20] for w in R); n[x]=sum(v>=.025*len(R) for v in c.values()); al=len(R); ok6&=al>=1000; print(F,x,u,'alive',al,'kinds',n[x],'held',r[x+'-L3-'+u]['held'],'by inputs',r[x+'-L3-'+u]['newBy'])
        q['big'].append(n['B']/n['A']); bigB.append(n['B'])
        st={}
        for x in 'AB':
            f=D+F+'/n-%s-L3-%s.txt'%(x,u)
            if os.path.exists(f):
                for l in open(f):
                    j=json.loads(l); 
                    if j['set']=='new': st[x]=j['steps'][1]; print(F,x,u,'a new skill rests on',j['steps'],'steps, deep',j['deep'],'reach',j['reach'],'of',j['len'])
        if len(st)==2: q['steps'].append(st['B']/st['A'])
    K={}
    for x in 'AB':
        t=0
        for L in (1,2,3):
            J=[json.loads(l) for l in open('%s%s/%s-leg%d.jsonl'%(D,F,x,L)) if l.startswith('{')]; k=[j['K'] for j in J if 'K' in j]; t+=k[-1]-k[0]; ok6&=all((j.get('threw') or 0)==0 for j in J)
            S=[j['slots'] for j in J if j.get('slots')]; ok6&=all(v[2]>=1000 for v in S[-1]); print(F,x,'leg',L,'ticks',k[-1]-k[0],'start',' '.join(str(v[2]) for v in S[0]),'end',' '.join(str(v[2]) for v in S[-1]))
        K[x]=t
    q['tick'].append(K['B']/K['A'])
    m={}
    for l in open(D+F+'/mem.txt'):
        v=l.split()
        if len(v)==4 and v[0].isdigit(): m[v[1]]=max(m.get(v[1],0),int(v[3]))
    a,b=m.get('0,1',0),m.get('2,3',0); mem.append((a,b)); print(F,'page peak in leg 3: A',a,'B',b,'(leg 3: A on cores 0,1)')
def line(n,k,need,extra=''): print('line %-44s B/A %s  pooled %.3f  needs %.2f  %s %s'%(n,W(q[k]),geo(q[k]),need,'holds' if geo(q[k])>=need else 'FAILS',extra))
line('1 new kinds gained (strict)','new',1.30,'above 1 in %d of %d'%(sum(x>1 for x in q['new']),len(q['new']))); line('2 their mean grade','hard',1.30); line('1b asked for and made in common, gained','asked',.95); line('2a new kinds under a quarter of noise','quarter',1.00); line('2b new kinds under an eighth of noise','eighth',1.00); line('3 ticks','tick',.85); line('4 kinds of organism','big',.70,"B's %s, 3 or more in %d"%(bigB,sum(x>=3 for x in bigB)))
d=sum(b-a for a,b in mem)/len(mem); print('line 5 page peak B less A, mean %d MB (under 600), highest %d (5000 at most)  %s'%(d,max(max(m) for m in mem),'holds' if d<600 and max(max(m) for m in mem)<=5000 else 'FAILS')); print('line 6 alive and nothing thrown',ok6)
line("7 the start's list still done",'start',.90); print('line 8 gzipped save',W(q['size']),'pooled %.3f needs <= 1.5'%geo(q['size']))
if q['steps']: line('9 steps a new skill rests on','steps',2.0,'above 1 in %d of %d read'%(sum(x>1 for x in q['steps']),len(q['steps'])))
line('10a held, on both arms\' lists together','uh',1.20,'above 1 in %d'%sum(x>1 for x in q['uh'])); line('10b kinds asked for, on both lists','uk',1.00)
for k,v in tell.items(): print('told: gained',k,W(v),'pooled %.3f'%geo(v))
