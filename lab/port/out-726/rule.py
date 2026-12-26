import re,math
D={}
for l in open('decision.txt'):
    m=re.match(r'SEED=(\d+) (.*?) \| +(\d+) home ([\d.]+) away ([\d.]+).*?does (\d+).*? NZ (\d+)/(\d+)/(\d+)/(\d+) STRUCT (\d+)',l)
    if m: n=[int(m[i]) for i in range(7,11)]; D[int(m[1]),'PAYGL' in m[2],int(m[3])]=(float(m[4]),float(m[6]),float(m[11]),float(m[4])/float(m[5]),n[3]/sum(n))
S=sorted({k[0] for k in D}); T=sorted({k[2] for k in D}); g=lambda v:math.exp(sum(map(math.log,v))/len(v))
for t in T:
    for n,i in (('held',0),('things',1),('STRUCT',2)):
        v=[D[s,True,t][i]/D[s,False,t][i] for s in S]; print(t,n,round(g(v),3),[round(x,2) for x in v])
print('c home over away at 2000',[round(D[s,True,2000][3],1) for s in S]); print('d share at half of noise, B, 2000',[round(D[s,True,2000][4],4) for s in S],'A',[round(D[s,False,2000][4],4) for s in S],'B 3000',[round(D[s,True,3000][4],4) for s in S])
r=[D[s,True,3000][2]/D[s,False,3000][2]/(D[s,True,2000][2]/D[s,False,2000][2]) for s in S]; print('e lead 3000 over 2000',round(g(r),3),[round(x,2) for x in r])
