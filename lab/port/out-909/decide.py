# #909: the lines of PREREG.md. Runs 1 4 are A, 2 3 are B; 2 is held against 1 and 3 against 4.
import json
O='lab/port/out-909/'; H='/home/user/h909/'; U=('u0','u1','collective'); SM=lambda f:f
def leg(n,l): return [json.loads(x) for x in open(f'{O}r{n}-leg{l}.jsonl') if x.startswith('{')]
def mem(n,l): return max(int(r[2]) for r in (x.split() for x in open(f'{O}r{n}-mem{l}.txt')) if len(r)==4 and r[1]=='2,3' and float(r[0])>120)
R={}
for n in (1,2,3,4):
    r={'new':{},'grade':[0,0],'kinds':0,'ticks':0,'zQ':0,'mem':0,'creat':0,'ok':True}
    for l in (1,2):
        J=leg(n,l); K=[j['K'] for j in J if 'K' in j]; r['ticks']+=K[-1]-K[0]; s=[j for j in J if j.get('slots')][-1]['slots']
        for x in s:
            r['zQ']+=x[12].get('zQ') or 0; r['ok']&=(x[6]>0 and x[2]>=1000)
        r['ok']&=len(s)==3 and not any(j.get('threw') for j in J); r['mem']=max(r['mem'],mem(n,l))
    for u in U:
        seen=set(json.load(open(f'/home/user/h907/read/keys-10-{u}.json'))['kindsNew']); c=0
        for l in (1,2):
            d=json.load(open(f'{H}run{n}/keys-{l}-{u}.json')); V=dict(zip(d['kindsNew'],d['newV'])); w=set(V)-seen; seen|=w; c+=len(w); r['grade'][0]+=sum(V[k] for k in w); r['grade'][1]+=len(w); r['kinds']+=len(V)
            a=json.loads(json.loads(open(f'{H}run{n}/saves/L{l}-{u}.json').read())['p'])['world']; a=json.loads(a) if isinstance(a,str) else a
            X=a['ask']['kh']['s'][-20:]; r['creat']+=sum(sum(c>=.025*sum(x[1::2]) for c in x[1::2]) for x in X)/len(X)   # the river's last twenty readings
        r['new'][u]=c
    R[n]=r; print(n,'AB'[n in(2,3)],{k:v for k,v in r.items()})
q=lambda f:(f(R[2])+f(R[3]))/(f(R[1])+f(R[4])); N=lambda r:sum(r['new'].values())
pr=[(u,R[2]['new'][u]/R[1]['new'][u],R[3]['new'][u]/R[4]['new'][u]) for u in U]; up=sum(x>1 for p in pr for x in p[1:])
print('1 never seen %.3f (1.25), above 1 in %d of 6 (5)'%(q(N),up),pr)
g=lambda a,b:(R[a]['grade'][0]+R[b]['grade'][0])/(R[a]['grade'][1]+R[b]['grade'][1]); print('2 grade %.3f (0.95)'%(g(2,3)/g(1,4)))
print('3 kinds at one time %.3f (0.85)'%q(lambda r:r['kinds'])); print('4 ticks %.3f (0.85)'%q(lambda r:r['ticks'])); print('5 zQ %.3f (0.85)'%q(lambda r:r['zQ']))
print('6 page %.3f (1.15), highest B %d (2000)'%(q(lambda r:r['mem']),max(R[2]['mem'],R[3]['mem']))); print('7 whole',[R[n]['ok'] for n in R])
print('8 kinds of creature %.3f (0.80)'%q(lambda r:r['creat']))
