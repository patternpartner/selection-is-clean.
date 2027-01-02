# #910: the lines of PREREG.md. Runs 1 4 are A, 2 3 are B; 2 is held against 1 and 3 against 4.
import json
O='lab/port/out-910/'; H='/home/user/h910/'; U=('u0','u1','collective')
def leg(n,l): return [json.loads(x) for x in open(f'{O}r{n}-leg{l}.jsonl') if x.startswith('{')]
def mem(n,l): return max(int(r[2]) for r in (x.split() for x in open(f'{O}r{n}-mem{l}.txt')) if len(r)==4 and r[1]=='2,3' and float(r[0])>120)
def kh(f): a=json.loads(json.loads(open(f).read())['p'])['world']; a=json.loads(a) if isinstance(a,str) else a; return a['ask']['kh']
def start(n,u): s=(1,1,4,4)[n-1]; return f'/home/user/h909/run{s}/', s
R={}
for n in (1,2,3,4):
    r={'new':{},'grade':[0,0],'at':{},'ten':{},'ticks':0,'zQ':0,'mem':0,'big':[],'creat':[],'ok':True}
    for l in (1,2):
        J=leg(n,l); K=[j['K'] for j in J if 'K' in j]; r['ticks']+=K[-1]-K[0]; s=[j for j in J if j.get('slots')][-1]['slots']
        for x in s: r['zQ']+=x[12].get('zQ') or 0; r['ok']&=(x[6]>0 and x[2]>=1000)
        r['ok']&=len(s)==3 and not any(j.get('threw') for j in J); r['mem']=max(r['mem'],mem(n,l))
    for u in U:
        S,_=start(n,u); seen=set(json.load(open(S+f'keys-2-{u}.json'))['kindsNew']); old=set(); c=0
        for f in (f'/home/user/h907/read/keys-10-{u}.json',S+f'keys-1-{u}.json'): old|=set(json.load(open(f))['kindsNew'])
        for l in (1,2):
            d=json.load(open(f'{H}run{n}/keys-{l}-{u}.json')); V=dict(zip(d['kindsNew'],d['newV'])); w=set(V)-seen; seen|=w; c+=len(w); r['new2']=r.get('new2',0)+len(w-old); r['grade'][0]+=sum(V[k] for k in w); r['grade'][1]+=len(w)
            r['at'][f'{u}-{l}']=json.loads(open(f'{O}r/run{n}-{l}-{u}.json').read().strip().split('\n')[-1])['kinds']; r['ten'][f'{u}-{l}']=json.loads(open(f'{O}r/ten{n}-{l}-{u}.json').read().strip().split('\n')[-1])['kinds']
        r['new'][u]=c; a=kh(S+f'saves/L2-{u}.json'); b=kh(f'{H}run{n}/saves/L2-{u}.json')
        # columns of the run: those after the last one the start had; if the river was thinned in between, its second half-life counts alike in both arms and is said
        m=len(b['s'])-len(a['s']) if b['e']==a['e'] else None
        if m is None: m=max(1,len(b['s'])-(len(a['s'])*a['e']//b['e'])); print('  river thinned',n,u,m)
        for x in b['s'][-m:]: t=sum(x[1::2]); r['big'].append((u,max(x[1::2])/t)); r['creat'].append((u,sum(v>=.025*t for v in x[1::2])))
    mu=lambda L: sum(sum(v for a,v in L if a==u)/max(1,sum(a==u for a,v in L)) for u in U)/3
    r['most']={u:round(max(v for a,v in r['big'] if a==u),2) for u in U}; r['big']=mu(r['big']); r['creat']=mu(r['creat']); R[n]=r; print(n,'AB'[n in(2,3)],r)
q=lambda f:(f(R[2])+f(R[3]))/(f(R[1])+f(R[4])); up=[(k,round(R[b]['at'][k]/R[a]['at'][k],2)) for a,b in ((1,2),(4,3)) for k in R[a]['at']]
print('1 at one time %.3f (1.15), above 1 in %d of 12 (9)'%(q(lambda r:sum(r['at'].values())),sum(v>1 for k,v in up)),up)
print('1b by ten heads %.3f (1.10)'%q(lambda r:sum(r['ten'].values())),[(k,round(R[b]['ten'][k]/R[a]['ten'][k],2)) for a,b in ((1,2),(4,3)) for k in R[a]['ten']])
print('  with the larger baseline %.3f (rules nothing)'%q(lambda r:r['new2']))
print('2 never seen %.3f (1.05)'%q(lambda r:sum(r['new'].values())),[(u,round(R[2]['new'][u]/R[1]['new'][u],2),round(R[3]['new'][u]/R[4]['new'][u],2)) for u in U])
g=lambda a,b:(R[a]['grade'][0]+R[b]['grade'][0])/(R[a]['grade'][1]+R[b]['grade'][1]); print('3 grade %.3f (0.97)'%(g(2,3)/g(1,4)))
print('4 largest kind %.3f (at most 0.80)'%q(lambda r:r['big'])); print('5 kinds of creature %.3f (0.95)'%q(lambda r:r['creat'])); print('6 ticks %.3f (0.90)'%q(lambda r:r['ticks'])); print('7 zQ %.3f (0.90)'%q(lambda r:r['zQ']))
print('8 page %.3f (1.10), highest B %d (2000)'%(q(lambda r:r['mem']),max(R[2]['mem'],R[3]['mem']))); print('9 whole',[R[n]['ok'] for n in R])
