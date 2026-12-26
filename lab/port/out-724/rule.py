import re,math
D={}
for l in open('decision-sum.txt'):
    m=re.match(r'SEED=(\d+)( M=8192)? \| +(\d+) home ([\d.]+) things (\d+) grade (\d+) .* STRUCT (\d+)',l)
    if m: D[(int(m[1]),'W' if m[2] else 'F',int(m[3]))]=tuple(map(float,m.groups()[3:]))
S=sorted({k[0] for k in D}); g=lambda v:math.exp(sum(map(math.log,v))/len(v))
for n,i in (('a held',0),('a things',1),('c STRUCT',3)):
    v=[D[s,'F',4000][i]/D[s,'W',4000][i] for s in S]; print(n,round(g(v),3),[round(x,3) for x in v])
print('b gain 3000-4000 F',[round(D[s,'F',4000][0]-D[s,'F',3000][0],1) for s in S],'W',[round(D[s,'W',4000][0]-D[s,'W',3000][0],1) for s in S])
print('d same at 1000',[D[s,'F',1000]==D[s,'W',1000] for s in S])
