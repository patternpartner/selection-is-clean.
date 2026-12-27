# #731's reading, written before any leg was read. python3 decide.py LEG DIR...   each DIR: read-legLEG.jsonl (ask-read.js, OWN=0, REF the pair's common start), cost.txt (ask-cost.js), size.txt ("name world.ask N gz M")
import re,sys,math,json
L=sys.argv.pop(1); U=('collective','u0','u1'); P=[]
for d in sys.argv[1:]:
    T={}
    for l in open(d+'/read-leg'+L+'.jsonl'):
        o=json.loads(l); m=re.match(r'([AB])-L'+L+r'-(\S+)',o['f']); T[m[1],m[2]]=o
    assert len(T)==6; P.append(T)
ok=[]
def line(name,k,need,each=None):
    f=k if callable(k) else (lambda o:o[k]); r=[sum(f(p['B',u]) for u in U)/sum(f(p['A',u]) for u in U) for p in P]; g=math.exp(sum(map(math.log,r))/len(r)); up=[f(p['B',u])/f(p['A',u]) for p in P for u in U]; ab=sum(x>1 for x in up); good=g>=need and (each is None or ab>=each*len(up)/6)
    if need: ok.append(good)
    print(('HOLDS' if good else 'FAILS') if need else '     ',name,'%.3f'%g,'(needs %.2f)'%need if need else '(reported)','pairs',' '.join('%.2f'%x for x in r),'| above in',ab,'of',len(up),' '.join('%.2f'%x for x in up))
def each(name,f,test,k):
    v=[f(p['B',u]) for p in P for u in U]; n=sum(test(x) for x in v); ok.append(n>=k*len(v)/6); print('HOLDS' if ok[-1] else 'FAILS',name,n,'of',len(v),' '.join('%.3g'%x for x in v))
line('1 KINDS of skill, gates off, under a quarter of noise','sKinds',1.5,6)
line('1b the same, not counting SPLICES (an input, old or new, that only chooses between things made in common already)','sKindsNew',1.25,6)
each('2 share of B\'s kinds that need a ninth input or more, at least a third',lambda o:o['sKindsWide']/o['sKinds'],lambda x:x>=1/3,5)
line('3 skills made in common','skills',1.05,5); line('4 held on the starting lists','start',.95); line('5 the same circuits, new inputs held still: structured grade',lambda o:(o['cut8']+o['cut1'])/2,.85)
each('6 share of the grade at half of noise or more, at most a tenth',lambda o:1-o['struct']/o['grade'],lambda x:x<=.1,6); each('7a home over away, at least 1.5',lambda o:o['held']/o['away'],lambda x:x>=1.5,5); each('7b effective circuits a region, at least 100',lambda o:o['variety'],lambda x:x>=100,6)
num=lambda a,rx,fn:[float(x) for d in sys.argv[1:] for x in re.findall(r'^'+a+'-L'+L+rx,open(d+'/'+fn).read(),re.M)]
co=num('B',r'-.*"sharePercent":([\d.]+)','cost.txt'); z=r'-.*world\.ask \d+ gz (\d+)'; sb=num('B',z,'size.txt'); sa=num('A',z,'size.txt'); n=3*len(P)
ok.append(len(co)==n and max(co)<=5); print('HOLDS' if ok[-1] else 'FAILS','8a % of a tick, at most 5',co,'A',num('A',r'-.*"sharePercent":([\d.]+)','cost.txt')); ok.append(len(sb)==n==len(sa) and sum(sb)<=1.5*sum(sa)); print('HOLDS' if ok[-1] else 'FAILS','8b bytes gzipped, at most 1.5 of A\'s',sb,'A',sa)
for k in ('sKindsLow','held','less','kinds','common','sCoreN','coreN','mean','len','alive'): line(k,k,0)
for T in P:
    for a in 'AB': print(a,'inputs',[T[a,u]['ni'] for u in U],'core by inputs',[T[a,u]['coreBy'] for u in U])
print('ALL' if all(ok) else 'NOT ALL','(and line 9, memory, by hand)')
