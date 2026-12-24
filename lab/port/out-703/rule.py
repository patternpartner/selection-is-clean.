# #703's rule, read off the legs.   python3 lab/port/out-703/rule.py [folder ...]   (F5 = out-703, N5 = out-703/N)
import json,sys,os
Ds=sys.argv[1:] or ['lab/port/out-703','lab/port/out-703/N']; K=('zN','zQ','z8','bdH','bdN','runs'); T={}
for D in Ds:
    for L in range(1,11):
        if not os.path.exists(f'{D}/leg{L}.done'): continue
        o=[]
        for a in 'AB':
            r=[x for x in (json.loads(l) for l in open(f'{D}/{a}-leg{L}.jsonl') if l.startswith('{')) if x.get('slots')][-1]
            T[D,a,L]={k:sum((q[12].get(k) or 0) for q in r['slots']) for k in K}; o.append('/'.join(str(q[2]) for q in r['slots']))
        A,B=T[D,'A',L],T[D,'B',L]; print(D[-6:],'leg',L,'B/A count %.3f deep %.3f deepest %.3f creature-ticks %.3f'%tuple(B[k]/A[k] for k in ('zN','zQ','z8','runs')),'deepest M %.1f %.1f'%(A['z8']/1e6,B['z8']/1e6),'alive',*o)
def R(Dl,ls,k):
    a=sum(T[D,'A',L][k] for D in Dl for L in ls if (D,'A',L) in T); b=sum(T[D,'B',L][k] for D in Dl for L in ls if (D,'B',L) in T); return b/a if a else float('nan')
for n,Dl in [('pooled',Ds)]+[(D[-6:],[D]) for D in Ds]:
    print(n,'legs 6-10: count %.3f deep %.3f deepest %.3f'%tuple(R(Dl,range(6,11),k) for k in ('zN','zQ','z8')),'| deepest legs 5-7 %.3f, 8-10 %.3f'%(R(Dl,range(5,8),'z8'),R(Dl,range(8,11),'z8')))
