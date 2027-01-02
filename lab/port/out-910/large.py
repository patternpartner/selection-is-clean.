# #910: large.sh's lines: kinds made in common at one time, and never seen (against field B's leg 68 and the run's own earlier leg), B over A
import json,os
O='lab/port/out-910/r/'; D='/home/user/s910/'; A=[[0,0],[0,0]]
for u in ('u0','collective','u1'):
    r=[]
    for e in (0,1):
        try:
            J=[json.loads(open(f'{O}big{e}-{u}-{l}.json').read().strip().split('\n')[-1]) for l in (1,2)]; seen=set(json.load(open(f'/home/user/s910/start68/keys-{u}.json'))['kindsNew']); n=0
            for l in (1,2): k=set(json.load(open(f'{D}big{e}-{u}/keys-{l}.json'))['kindsNew']); n+=len(k-seen); seen|=k
            r.append((sum(j['kinds'] for j in J),n,[round(j['held']) for j in J]))
        except FileNotFoundError as x: print('missing',x); break
    if len(r)==2:
        for e in (0,1): A[0][e]+=r[e][0]; A[1][e]+=r[e][1]
        print(u,'at one time %.3f never seen %.3f'%(r[1][0]/r[0][0],r[1][1]/r[0][1]),r)
if A[0][0]: print('pooled: at one time %.3f (0.95)  never seen %.3f (0.95)'%(A[0][1]/A[0][0],A[1][1]/A[1][0]))
