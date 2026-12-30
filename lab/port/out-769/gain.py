#!/usr/bin/env python3
# #769: python3 gain.py start.json a.json b.json ...   what was MASTERED since the start (askMast above the start's count n), whoever lists it still: how many, mean pay-grade, mean inputs, how many need all sixteen; asks on the list; length and skills are ask-sim's
import json,sys,base64
def var(s,skip,n):
    b=base64.b64decode(s); o=[]; l=0; q=0
    while len(o)<n:
        x=0; m=1
        while True:
            y=b[q]; q+=1; x+=(y&127)*m; m*=128
            if y<128: break
        if x>=skip:
            d=x-skip; l+= -(d+1)//2 if d&1 else d//2; x=l
        o.append(x)
    return o
def rd(f):
    a=json.loads(json.load(open(f))['p'])['world']['ask']; m=var(a['m'],1,len(a['on'])); return a,m
a0,_=rd(sys.argv[1]); n0=a0['n']
for f in sys.argv[2:]:
    a,m=rd(f); K=[k for k in range(len(m)) if a['on'][k] and m[k]>n0]; c=max(1,len(K)); print(f.split('/')[-1],'mastered since',a['n']-n0,'still listed',len(K),'grade %.1f inputs %.2f all16 %.3f'%(sum(a['gr'][k] for k in K)/c,sum(a['sp'][k] for k in K)/c,sum(a['sp'][k]==16 for k in K)/c),'list',sum(1 for x in a['on'] if x),'starts',len(a.get('st',{}).get('s',[])),'words',len(a.get('st',{}).get('w',[])))
