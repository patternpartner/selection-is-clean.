import re,math
D={}
for l in open('decision-sum.txt'):
    m=re.match(r'SEED=(\d+) SWAT=1000( OLD.*)? \| +(\d+) home ([\d.]+) things (\d+) grade (\d+) .* STRUCT (\d+)',l)
    if m: D[int(m[1]),bool(m[2]),int(m[3])]=tuple(map(float,m.groups()[3:]))
H={}
for l in open('decision.txt'):
    m=re.match(r'SEED=(\d+) SWAT=1000 OLD.*? \| +2000 home ([\d.]+) away ([\d.]+)',l)
    if m: H[int(m[1])]=round(float(m[2])/float(m[3]),1)
S=sorted({k[0] for k in D}); g=lambda v:math.exp(sum(map(math.log,v))/len(v))
for t in (1000,2000,3000):
    for n,i in (('held',0),('things',1),('grade',2),('STRUCT',3)):
        v=[D[s,True,t][i]/D[s,False,t][i] for s in S]; print(t,n,round(g(v),3),[round(x,2) for x in v])
print('d home over away at 2000',H)
print('e lead 3000 over lead 2000',[round(D[s,True,3000][3]/D[s,False,3000][3]/(D[s,True,2000][3]/D[s,False,2000][3]),2) for s in S])
