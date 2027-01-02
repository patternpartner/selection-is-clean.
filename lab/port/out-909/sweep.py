# #909 afterwards: how many of the kinds alive at the start of a run have living descendants at its end, and how the living are shared among them.   python3 sweep.py
import json,math
H='/home/user/h909/'; U=('u0','u1','collective')
def kh(f):
    w=json.loads(json.loads(open(f).read())['p'])['world']; w=json.loads(w) if isinstance(w,str) else w; return w['ask']['kh']
def last(k): x=k['s'][-1]; return dict(zip(x[0::2],x[1::2]))
for u in U:
    S=last(kh(f'/home/user/h907/saves/L10-{u}.json')); print(u,'start',len(S),'kinds')
    for n in (1,4,2,3):
        prev=S
        for l in (1,2):
            k=kh(f'{H}run{n}/saves/L{l}-{u}.json'); P={a:b for a,b in k['pa']}; E=last(k); c={}; lost=0
            for x,m in E.items():
                y=x; g=0
                while y not in prev and y in P and P[y]!=y and g<999: y=P[y]; g+=1
                if y not in prev: lost+=m
                c[y]=c.get(y,0)+m
            t=sum(c.values()); e=math.exp(-sum(v/t*math.log(v/t) for v in c.values()))
            r=json.loads(open(f'lab/port/out-909/r/run{n}-{l}-{u}.json').read().strip().split('\n')[-1])
            print(' run',n,'AB'[n in(2,3)],'leg',l,'kinds now %2d, from %2d of the leg-start kinds, effective %.1f, largest %.2f, untraced %d; skills at once %d, each holds %d'%(len(E),len(c),e,max(c.values())/t,lost,r['kinds'],r['held'])); prev=E
