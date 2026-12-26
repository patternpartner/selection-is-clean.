# #721's reading (from #720's), written before any leg was read. python3 decide.py DIR...  each DIR holds asks-leg5.txt (read.js), chance-leg5.txt (chance.js), cost.txt (ask-cost.js), size.txt ("name ... share of gz X%")
import re,sys,math
U=('collective','u0','u1'); P=[]
for d in sys.argv[1:]:
    H,C={},{}
    for l in open(d+'/asks-leg5.txt'):
        m=re.match(r'([AB])-L5-(\S+)\s+creatures \d+ generation (\d+) \| held ([\d.]+) .*HEADS (\d+) grade (\d+) \| home ([\d.]+) away ([\d.]+)',l); H[m[1],m[2]]=[float(m[i]) for i in range(3,9)]
    for l in open(d+'/chance-leg5.txt'):
        m=re.match(r'([AB])-L5-(\S+)\s.*HELD-CHANCE ([\d.]+) .*LISTFREE>2 (\d+) grade (\d+)',l); C[m[1],m[2]]=[float(m[3]),float(m[4]),float(m[5])]
    assert len(H)==6==len(C); P.append((d,H,C))
def line(name,tab,k,need,each=None):
    r=[sum(p[tab]['B',u][k] for u in U)/sum(p[tab]['A',u][k] for u in U) for p in P]; g=math.exp(sum(map(math.log,r))/len(r)); up=[p[tab]['B',u][k]/p[tab]['A',u][k] for p in P for u in U]; ab=sum(x>1 for x in up)
    ok=g>=need and (each is None or ab>=each*len(up)/6); print(('HOLDS' if ok else 'FAILS'),name,'%.3f (needs %.2f)'%(g,need),'pairs',' '.join('%.2f'%x for x in r),'| above in',ab,'of',len(up),' '.join('%.2f'%x for x in up)); return ok
ok=[line('1 grade of things, equal heads',1,3,1.25,5),line('2 list-free grade above 2',2,2,1.25,5),line('3a list-free above grade 2',2,1,.95),line('3b held less chance',2,0,.95)]; line('(held, reported)',1,1,0); line('(things, equal heads, reported)',1,2,0)
ha=[p[1]['B',u][4]/p[1]['B',u][5] for p in P for u in U]; k=sum(x>=1.5 for x in ha); ok.append(k>=5*len(ha)/6); print('HOLDS' if ok[-1] else 'FAILS','4 home over away',k,'of',len(ha),' '.join('%.2f'%x for x in ha))
co=[float(x) for d in sys.argv[1:] for x in re.findall(r'^B-L5.*"sharePercent":([\d.]+)',open(d+'/cost.txt').read(),re.M)]; sz=[float(x) for d in sys.argv[1:] for x in re.findall(r'^B-L5.*share of gz ([\d.]+)%',open(d+'/size.txt').read(),re.M)]
n=3*len(P); ok.append(len(co)==n and max(co)<=3); print('HOLDS' if ok[-1] else 'FAILS','6a % of a tick',co); ok.append(len(sz)==n and max(sz)<=10); print('HOLDS' if ok[-1] else 'FAILS','6b % of a snapshot',sz)
GR=[{(m[1],m[2]):[float(m[3]),float(m[4])] for m in re.finditer(r'^([AB])-L5-(\S+) .*STRUCTURED (\d+) over117 ([\d.]+)%',open(p[0]+'/grades.txt').read(),re.M)} for p in P]; assert all(len(g)==6 for g in GR)
P=[(p[0],g) for p,g in zip(P,GR)]; ok.append(line('2b the same, only functions under half of noise',1,0,1.25)); x=[g['B',u][1] for g in GR for u in U]; ok.append(max(x)<=10); print('HOLDS' if ok[-1] else 'FAILS','share of grade at 117 or more',x)
print('ALL' if all(ok) else 'NOT ALL')
