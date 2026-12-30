# #769: the registered lines, over whichever pairs have been read.  python3 lab/port/out-769/decide.py     (written while F33 ran its first leg)
import json,glob,os,sys
from collections import Counter
sys.argv=['x','/dev/null']; D='lab/port/out-769/'; H='/home/user/f769/'; U=['collective','u0','u1']
src=open(D+'gain.py').read().split("a0,_=rd(")[0]; exec(src)
P=[F for F in ('F33','F34') if len(glob.glob(D+F+'/r-*.json'))==9]; T={k:[0,0] for k in ('gain','kinds','tick','big')}; G=[[],[]]; cnt=0; ok=True; low=[]
for F in P:
    for u in U:
        s,_=rd(f'{H}{F}/S-L0-{u}.json'); n0=s['n']; ks=set(json.load(open(f'{H}{F}/keys-S-L0-{u}.json'))['kinds']); row=[]; forgot=False
        for x in 'AB':
            f=f'{H}{F}/{x}-L3-{u}.json'; a,m=rd(f); K=[k for k in range(len(m)) if a['on'][k] and m[k]>n0]; R=json.loads(json.load(open(f))['p'])['rows']; c=Counter(w[20] for w in R); r=json.loads(open(f'{D}{F}/r-{x}-L3-{u}.json').read().strip().splitlines()[-1])
            row.append(dict(gain=a['n']-n0,grade=sum(a['gr'][k] for k in K)/max(1,len(K)),kinds=len(set(json.load(open(f'{H}{F}/keys-{x}-L3-{u}.json'))['kinds'])-ks),alive=len(R),big=sum(v>=.025*len(R) for v in c.values()),held=r['held'],asks=sum(1 for q in a['on'] if q),back=a['n']>=n0)); forgot|=x=='B' and bool(a.get('st',{}).get('s'))
        A,B=row; print(F,u,'forgot' if forgot else 'DID NOT FORGET','| A',A,'| B',B); ok&=A['back'] and B['back'] and (B['alive']>=1000 or A['alive']<1000)
        if forgot:
            cnt+=1; low.append(B['gain']/A['gain'])
            for k in ('gain','kinds','big'): T[k][0]+=A[k]; T[k][1]+=B[k]
            for q in (0,1): G[q].append((row[q]['gain'],row[q]['grade']))
    pk={}
    for x in 'AB':
        for L in (1,2,3):
            J=[json.loads(l) for l in open(f'{D}{F}/{x}-leg{L}.jsonl') if l.startswith('{')]; k=[j['K'] for j in J if 'K' in j]; T['tick']['AB'.index(x)]+=k[-1]-k[0]; ok&=all((j.get('threw') or 0)==0 for j in J)
        M=[l.split() for l in open(f'{D}{F}/mem.txt') if len(l.split())==4 and l.split()[1]==('0,1' if x=='A' else '2,3')]; pk[x]=(max(int(v[3]) for v in M),min(int(v[2]) for v in M if float(v[0])>240))
    print(F,'line 4 page in leg 3 (highest, floor) A',pk['A'],'B',pk['B'],'holds' if pk['B'][0]<pk['A'][0] and pk['B'][1]<pk['A'][1] else 'FAILS')
q=lambda k:T[k][1]/max(1,T[k][0]); g=[sum(n*z for n,z in v)/max(1,sum(n for n,z in v)) for v in G]
print('universes that forgot',cnt,'(four needed over both pairs)')
for n,v,need in (('1 newly mastered',q('gain'),.9),('2 kinds not at the start',q('kinds'),.9),('3 grade of the newly mastered',g[1]/max(.01,g[0]),.95),('5 ticks',q('tick'),.95),('6 lines of descent',q('big'),.7)): print('line %-32s %.3f needs %.2f  %s'%(n,v,need,'holds' if v>=need else 'FAILS'))
print('line 1 lowest universe %.2f needs 0.70'%min(low or [0]),'| line 6 back, alive, nothing thrown',ok)
