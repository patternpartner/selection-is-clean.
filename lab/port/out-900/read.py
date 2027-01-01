import re,sys
D={}
for l in open(sys.argv[1]):
    m=re.match(r'SEED=(\d+) (?:SWP=1 SIZE=\d+ )(.*?) \| +\d+ home ([\d.]+).*?universe does (\d+).*?grade sum (\d+) mean ([\d.]+) \| mastered ever (\d+).*?length (\d+)',l)
    if m: D.setdefault((int(m[1]),m[2]),[]).append((float(m[3]),int(m[4]),int(m[5]),float(m[6]),int(m[7]),int(m[8])))
for s in sorted({k[0] for k in D}):
    R={}
    for (q,a),v in D.items():
        if q!=s: continue
        g=sum(x[2] for x in v[5:])/sum(x[5] for x in v[5:]); n=v[-1][4]-v[4][4]; R[a]=(g,n)
        print(s,a.ljust(14),'len',*[x[5] for x in v],'| does',*[x[1] for x in v],'| mean grade',*[round(x[3]) for x in v],'| grade an instr %.2f new %d'%(g,n))
    k=[a for a in R if 'HOW=4' in a][0]; o=[R[a] for a in R if a!=k]; print('   HOW=4 over the better: grade an instruction %.2f  new %.2f'%(R[k][0]/max(x[0] for x in o),R[k][1]/max(x[1] for x in o)))
