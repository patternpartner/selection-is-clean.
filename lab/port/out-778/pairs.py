#!/usr/bin/env python3
# reads knock.sh's runs:  python3 pairs.py NAME id id ...
import json,sys,glob,re,math
from statistics import mean,stdev
D='lab/port/out-778/'+sys.argv[1]+'/'; ids=sys.argv[2:]
def rd(f):
    t=open(f).read(); a=json.loads(re.search(r'start (\{.*?\})',t)[1]); b=json.loads(re.search(r'KNOCKEND (\{.*?\})',t)[1]); return a,b
def resp(k):
    out=[]
    for f in sorted(glob.glob(D+'k%s-s*.txt'%k)):
        a,b=rd(f); K=[j for j in ids if j!=k]; A=sum(a.get(j,0) for j in K); B=sum(b.get(j,0) for j in K); out.append({j:math.log(max(.5,b.get(j,0))/B)-math.log(a[j]/A) for j in K})
    return out
def base(k):   # nobody out, shares among the kinds other than k
    out=[]
    for f in sorted(glob.glob(D+'k0-s*.txt')):
        a,b=rd(f); K=[j for j in ids if j!=k]; A=sum(a.get(j,0) for j in K); B=sum(b.get(j,0) for j in K); out.append({j:math.log(max(.5,b.get(j,0))/B)-math.log(a[j]/A) for j in K})
    return out
print('out\\left'.ljust(10),' '.join(j.rjust(14) for j in ids)); hits=[]
for k in ids:
    R,Z=resp(k),base(k)
    if len(R)<2 or len(Z)<2: continue
    row=[]
    for j in ids:
        if j==k: row.append('-'.rjust(14)); continue
        x=[r[j] for r in R]; y=[z[j] for z in Z]; d=mean(x)-mean(y); se=math.sqrt(stdev(x)**2/len(x)+stdev(y)**2/len(y)); t=d/max(se,1e-9); row.append(('%+.2f (%+.1f)'%(d,t)).rjust(14)); 
        if abs(t)>3.6: hits.append((k,j,round(d,2),round(t,1)))
    print(k.ljust(10),' '.join(row))
print('ends, nobody out:',[{j:rd(f)[1].get(j,0) for j in ids} for f in sorted(glob.glob(D+'k0-s*.txt'))]); print('past 3.6:',hits)
