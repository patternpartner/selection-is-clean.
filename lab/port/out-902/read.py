# #902: the registered reading: python3 lab/port/out-902/read.py   (kinds joined over every reading; early R3-R8, late the last six)
import json,os
D='/home/user/s902/'
for u in ('u0','collective'):
    R=[]; seen=set(); prev=set()
    for n in range(10,251,10):
        f=f'{D}keys-{n}-{u}.json'
        if not os.path.exists(f): break
        d=json.load(open(f)); V=dict(zip(d['kindsNew'],d['newV'])); S=set(V)
        new=S-seen; come=S-prev; back=come&seen
        R.append((n,len(S),len(new),100*len(back)/max(1,len(come)),sum(V[k] for k in new)/max(1,len(new)))); seen|=S; prev=S
    print(u); [print('  leg %3d  kinds %6d  never seen %6d  come back %5.2f%% of what came  mean grade of the never seen %.2f'%r) for r in R]
    if len(R)<15: print('  too few readings for the lines'); continue
    E,L=R[3:9],R[-6:]; m=lambda X,i:sum(r[i] for r in X)/len(X)
    print('  late over early: never seen %.3f (0.8)  grade %.3f (0.9)  come back late %.2f%% (under 10)  readings %d of 25'%(m(L,2)/m(E,2),m(L,4)/m(E,4),m(L,3),len(R)))
