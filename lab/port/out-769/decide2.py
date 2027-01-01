# #769, second registration (M1): F33's arms carried on to leg 9.  python3 lab/port/out-769/decide2.py     written before legs 7-9 were read
import json,sys
D='lab/port/out-769/F33/'; H='/home/user/f769/F33/'; U=['collective','u0','u1']; sys.argv=['x','/dev/null']; exec(open('lab/port/out-769/gain.py').read().split("a0,_=rd(")[0])
def mem(L,x):
    A,B=('0,1','2,3') if L%2 else ('2,3','0,1'); c=A if x=='A' else B; M=[l.split() for l in open(D+('mem.txt' if L==3 else 'mem%d.txt'%L)) if len(l.split())==4 and l.split()[1]==c]; return max(int(v[3]) for v in M),min(int(v[2]) for v in M if float(v[0])>240)
m={x:{L:mem(L,x) for L in range(3,10)} for x in 'AB'}; print('highest, floor by leg 3-9:\n A',list(m['A'].values()),'\n B',list(m['B'].values()))
f=lambda x,k:sum(m[x][L][k] for L in (7,8,9))/3; T={}; ok=True
for x in 'AB':
    T[x]=0
    for L in range(4,10):
        J=[json.loads(l) for l in open(f'{D}{x}-leg{L}.jsonl') if l.startswith('{')]; k=[j['K'] for j in J if 'K' in j]; T[x]+=k[-1]-k[0]; S=[j for j in J if j.get('slots')]; bad=[(s[0],s[2],s[6]) for s in S[-1]['slots'] if s[2]<1000 or not s[6]]; ok&=all((j.get('threw') or 0)==0 for j in J); print(x,'leg',L,'ticks',k[-1]-k[0],'low or not restored',bad)
g={x:[0,0] for x in 'AB'}
for u in U:
    for x in 'AB':
        a,_=rd(f'{H}{x}-L3-{u}.json'); b,mm=rd(f'{H}{x}-L9-{u}.json'); K=[k for k in range(len(mm)) if b['on'][k] and mm[k]>a['n']]; n=b['n']-a['n']; z=sum(b['gr'][k] for k in K)/max(1,len(K)); g[x][0]+=n; g[x][1]+=n*z; print(u,x,'mastered over legs 4-9',n,'grade',round(z,2),'asks listed',sum(1 for q in b['on'] if q))
R=[('a mean floor legs 7-9',f('B',1)/f('A',1),'<=',.75),('b mean highest legs 7-9',f('B',0)/f('A',0),'<=',.85),("c B's floor leg 9 over leg 4",m['B'][9][1]/m['B'][4][1],'<=',1.15),('d newly mastered',g['B'][0]/g['A'][0],'>=',.9),('d their grade',(g['B'][1]/g['B'][0])/(g['A'][1]/g['A'][0]),'>=',.95),('e ticks',T['B']/T['A'],'>=',.95)]
for n,v,o,t in R: print('line %-30s %.3f needs %s %.2f  %s'%(n,v,o,t,'holds' if (v<=t if o=='<=' else v>=t) else 'FAILS'))
print('line f nothing thrown',ok,'(low or not restored: see the legs)')
