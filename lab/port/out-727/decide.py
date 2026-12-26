# #727's reading, written before any leg was read. python3 decide.py LEG DIR...  each DIR holds asks-legLEG.txt (read.js), chance-legLEG.txt (chance.js), cost.txt (ask-cost.js), size.txt ("name ... share of gz X%")
import re,sys,math
L=sys.argv.pop(1)
U=('collective','u0','u1'); P=[]
for d in sys.argv[1:]:
    H,C={},{}
    for l in open(d+'/asks-leg'+L+'.txt'):
        m=re.match(r'([AB])-L'+L+r'-(\S+)\s+creatures \d+ generation (\d+) \| held ([\d.]+) .*HEADS (\d+) grade (\d+) \| home ([\d.]+) away ([\d.]+)',l); H[m[1],m[2]]=[float(m[i]) for i in range(3,9)]
    for l in open(d+'/chance-leg'+L+'.txt'):
        m=re.match(r'([AB])-L'+L+r'-(\S+)\s.*HELD-CHANCE ([\d.]+) .*LISTFREE>2 (\d+) grade (\d+)',l); C[m[1],m[2]]=[float(m[3]),float(m[4]),float(m[5])]
    assert len(H)==6==len(C); P.append((d,H,C))
def line(name,tab,k,need,each=None):
    r=[sum(p[tab]['B',u][k] for u in U)/sum(p[tab]['A',u][k] for u in U) for p in P]; g=math.exp(sum(map(math.log,r))/len(r)); up=[p[tab]['B',u][k]/p[tab]['A',u][k] for p in P for u in U]; ab=sum(x>1 for x in up)
    ok=g>=need and (each is None or ab>=each*len(up)/6); print(('HOLDS' if ok else 'FAILS'),name,'%.3f (needs %.2f)'%(g,need),'pairs',' '.join('%.2f'%x for x in r),'| above in',ab,'of',len(up),' '.join('%.2f'%x for x in up)); return ok
ok=[line('1a held less chance',2,0,1.25,5),line('1b things made in common, asked for or not, above grade 2',2,1,1.25,5)]; line('(held, reported)',1,1,0); line('(things on the lists, equal heads, reported)',1,2,0); line('(their grade, reported)',1,3,0); line('(their grade, reported)',2,2,0)
ha=[p[1]['B',u][4]/p[1]['B',u][5] for p in P for u in U]; k=sum(x>=1.5 for x in ha); ok.append(k>=5*len(ha)/6); print('HOLDS' if ok[-1] else 'FAILS','4 home over away',k,'of',len(ha),' '.join('%.2f'%x for x in ha))
co=[float(x) for d in sys.argv[1:] for x in re.findall(r'^B-L'+L+r'-.*"sharePercent":([\d.]+)',open(d+'/cost.txt').read(),re.M)]; sz=[float(x) for d in sys.argv[1:] for x in re.findall(r'^B-L'+L+r'-.*world\.ask \d+ gz (\d+)',open(d+'/size.txt').read(),re.M)]
n=3*len(P); ok.append(len(co)==n and max(co)<=5); print('HOLDS' if ok[-1] else 'FAILS','5a % of a tick',co); ok.append(len(sz)==n and max(sz)<=512000); print('HOLDS' if ok[-1] else 'FAILS','5b bytes gzipped',sz)
GR=[{(m[1],m[2]):[float(m[3]),float(m[4])] for m in re.finditer(r'^([AB])-L'+L+r'-(\S+) .*STRUCTURED (\d+) over117 ([\d.]+)%',open(p[0]+'/grades.txt').read(),re.M)} for p in P]; assert all(len(g)==6 for g in GR)
P=[(p[0],g) for p,g in zip(P,GR)]; ok.append(line('2 list-free grade, only functions under half of noise',1,0,1.25,5)); x=[float(m) for p in P for m in re.findall(r'^B-L\d+-.*share of the sum at half of noise or more ([\d.]+)%',open(p[0]+'/grades.txt').read(),re.M)]; ok.append(len(x)==3*len(P) and max(x)<=10); print('HOLDS' if ok[-1] else 'FAILS','3 % of the grade at half of noise or more',x)
v=[float(m) for d in sys.argv[1:] for m in re.findall(r'^B-L'+L+r'-.*per region effective ([\d.]+)',open(d+'/fixed.txt').read(),re.M)]; ok.append(len(v)==n and min(v)>=100); print('HOLDS' if ok[-1] else 'FAILS','6 effective circuits a region',v)
FX=[{(m[1],m[2]):[float(m[3])] for m in re.finditer(r'^([AB])-L'+L+r'-(\S+) .*FIXED-LIST held ([\d.]+)',open(d+'/fixed.txt').read(),re.M)} for d in sys.argv[1:]]; assert all(len(g)==6 for g in FX)
P=[(p[0],g) for p,g in zip(P,FX)]; ok.append(line('7 held on the starting lists',1,0,.9))
VA=[{(m[1],m[2]):[float(m[3])] for m in re.finditer(r'^([AB])-L'+L+r'-(\S+) .*per region effective ([\d.]+)',open(d+'/fixed.txt').read(),re.M)} for d in sys.argv[1:]]; P=[(p[0],g) for p,g in zip(P,VA)]; line('(variety, reported)',1,0,0)
print('ALL' if all(ok) else 'NOT ALL')
