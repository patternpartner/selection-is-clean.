# how kinds stand in space: share of a creature's 8 nearest that are of its kind, against chance; kinds of 2.5% and the effective number.   python3 place.py saves...
import json,sys,random
from collections import Counter
for f in sys.argv[1:]:
    o=json.loads(json.load(open(f))['p']); P=[(x[0],x[1],x[20] if len(x)>20 else 0) for x in o['rows']]; n=len(P); c=Counter(p[2] for p in P); ch=sum(v*(v-1) for v in c.values())/(n*(n-1)); same=0
    S=random.Random(1).sample(range(n),400)
    for i in S:
        x,y,k=P[i]; same+=sum(P[j][2]==k for _,j in sorted(((a-x)**2+(b-y)**2,j) for j,(a,b,_) in enumerate(P) if j!=i)[:8])
    print(f.split('/')[-1],'mine nearby %.2f chance %.2f'%(same/3200,ch),'kinds',sum(v>=.025*n for v in c.values()),'eff %.1f'%(1/sum((v/n)**2 for v in c.values())))
