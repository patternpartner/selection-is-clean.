import re,sys
D={}
for l in open(sys.argv[1]):
    m=re.match(r'(SEED=\d+) (.*?) \| +(\d+) home ([\d.]+).*?universe does (\d+).*?mean ([\d.]+) \| mastered ever (\d+).*?levels (\d+)',l); n=re.search(r'NZ (\d+)/(\d+)/(\d+)/(\d+)',l)
    if m: D.setdefault(m[2]+' '+m[1],[]).append((float(m[4]),int(m[8]),int(m[5]),float(m[6]),int(m[7]),n and int(n[1])+int(n[2])))
for a in sorted(D):
    v=D[a]; print(a); print('  held ',*[round(x[0]) for x in v]); print('  pay  ',*[x[1] for x in v]); print('  does ',*[x[2] for x in v],'mean grade',v[-1][3]); print('  new  ',v[0][4],*[v[i][4]-v[i-1][4] for i in range(1,len(v))])
