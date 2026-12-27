# #728's reading, written before any leg was read. python3 decide.py LEG DIR...   each DIR: read-legLEG.jsonl (ask-read.js with REF the pair's common start), cost.txt (ask-cost.js), size.txt ("name world.ask N gz M")
import re,sys,math,json
L=sys.argv.pop(1); NEW='F18' not in ' '.join(sys.argv);   # F18 (void) was read by the first registration; F19 and N11 by the second
U=('collective','u0','u1'); P=[]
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
line('1 core: grade of what is made in common, gates taken off','core',1.25,5)
line('1b own: what each core function adds to the others','own',.9); line('1c own, a core function',lambda o:o['own']/o['coreN'],.9)
each('2 share of own that comes from functions needing a ninth or tenth input, at least a tenth',lambda o:o['ownWide']/o['own'],lambda x:x>=.1,5)
line('3 the same circuits with the new inputs held still: structured grade, the mean of held at 0 and at 1' if NEW else '3 the same circuits with the new inputs held at 0: structured grade',(lambda o:(o['cut8']+o['cut1'])/2) if NEW else 'cut8',.8 if NEW else .9); line('4 things made in common','common',.9); line('5 held on the starting lists','start',.9)
each('6 share of the grade at half of noise or more, at most a tenth',lambda o:1-o['struct']/o['grade'],lambda x:x<=.1,6); each('7 home over away, at least 1.5',lambda o:o['held']/o['away'],lambda x:x>=1.5,5); each('8 effective circuits a region, at least 100',lambda o:o['variety'],lambda x:x>=100,6)
co=[float(x) for d in sys.argv[1:] for x in re.findall(r'^B-L'+L+r'-.*"sharePercent":([\d.]+)',open(d+'/cost.txt').read(),re.M)]; sz=[float(x) for d in sys.argv[1:] for x in re.findall(r'^B-L'+L+r'-.*world\.ask \d+ gz (\d+)',open(d+'/size.txt').read(),re.M)]
n=3*len(P); ok.append(len(co)==n and max(co)<=5); print('HOLDS' if ok[-1] else 'FAILS','9a % of a tick, at most 5',co); sa=[float(x) for d in sys.argv[1:] for x in re.findall(r'^A-L'+L+r'-.*world\.ask \d+ gz (\d+)',open(d+'/size.txt').read(),re.M)]
if NEW: ok.append(len(sz)==n==len(sa) and all(b<=1.1*a for a,b in zip(sa,sz))); print('HOLDS' if ok[-1] else 'FAILS',"9b bytes gzipped, at most 1.1 of A's",sz,sa)
else: ok.append(len(sz)==n and max(sz)<=512000); print('HOLDS' if ok[-1] else 'FAILS','9b bytes gzipped, at most 512000',sz)
for k in ('less','struct','coreN','mean','len','alive'): line(k,k,0)
for T in P:
    for a in 'AB': print(a,'inputs',[T[a,u]['ni'] for u in U],'core by inputs',[T[a,u]['coreBy'] for u in U])
print('ALL' if all(ok) else 'NOT ALL')
