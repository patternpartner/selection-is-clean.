#!/usr/bin/env python3
# #780's lines a-e, as PREREG.md says them.   python3 lab/port/out-780/decide.py
import json,re
R='/home/user/f780/read/keys-%s-%s.txt'; U=['collective','u0','u1']; T=['S-L0','B-L3','B-L9','L13','L17']
L={}
for l in open('lab/port/out-780/legs.txt'):
    m=re.match(r'leg (\d+) ticks (-?\d+) peakMB (\d+) floorMB (\d+)',l); e=re.findall(r'(\w+):(\d+):\d+',l.split('end')[1]); s=re.findall(r'(\w+):(\S+)',l.split('start')[1].split('end')[0]); L[int(m[1])]=(int(m[2]),int(m[3]),int(m[4]),e,s,int(re.search(r'threw (\d+)',l)[1]))
mean=lambda a:sum(a)/len(a)
for k,n in ((1,'highest'),(2,'lowest')): print('a',n,'legs 15-17 / 10-12  %.3f (<=1.10)'%(mean([L[q][k] for q in (15,16,17)])/mean([L[q][k] for q in (10,11,12)])),[L[q][k] for q in sorted(L)])
tk={13:sum(L[q][0] for q in range(10,14)),17:sum(L[q][0] for q in range(14,18))}; new={13:0,17:0}; val={13:0,17:0}; back=0; gain=0
for u in U:
    D=[json.load(open(R%(t,u))) for t in T]; K=[set(d['kindsNew']) for d in D]; seen=[set(d['kinds']) for d in D]
    for i,q in ((3,13),(4,17)):
        old=set().union(*seen[:i]); v=[z for k,z in zip(D[i]['kindsNew'],D[i]['newV']) if k not in old]; new[q]+=len(v); val[q]+=sum(v); print('  ',u,'leg',q,'new',len(v),'grade %.1f'%(sum(v)/max(1,len(v))))
    g=seen[4]-seen[3]; b=g&set().union(*seen[:3]); gain+=len(g); back+=len(b); print('  ',u,'of',len(g),'come since 13, seen before 13:',len(b),'| held',[len(s) for s in seen])
print('b new a tick, 14-17 over 10-13  %.3f (>=0.80)'%((new[17]/tk[17])/(new[13]/tk[13])),new,tk); print('c come round again  %.4f (<=0.10)'%(back/gain)); print('d grade  %.3f (>=0.95)'%((val[17]/new[17])/(val[13]/new[13])))
print('e threw',[L[q][5] for q in sorted(L)],'fewest alive',min(int(x[1]) for q in L for x in L[q][3]),'back',[len([x for x in L[q][4] if x[1].isdigit()]) for q in sorted(L)])
