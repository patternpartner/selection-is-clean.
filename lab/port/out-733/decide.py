# #733's reading, written before any leg was read. python3 decide.py LEG DIR...   each DIR: read-legLEG.jsonl (ask-read.js, OWN=0, REF the pair's common start), cost.txt (ask-cost.js), size.txt ("name world.ask N gz M")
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
line('1 skills made in common','skills',1.25,6); line('2 KINDS of skill that are not splices','sKindsNew',1.25,6); line('3 grade of the skills, gates off, under a quarter of noise','sCoreQ',1.25,5); line('3b made in common, asked for or not, gates off, under a quarter of noise','coreQN',1.25,5); line('1b made in common, no list','common',1.25,6); line('2b KINDS made in common that are not splices, no list','kindsNew',1.25,6)
v=[p['B',u]['sCoreQ']/p['A',u]['coreQ'] for p in P for u in U]; g=math.exp(sum(math.log(sum(p['B',u]['sCoreQ'] for u in U)/sum(p['A',u]['coreQ'] for u in U)) for p in P)/len(P)); ok.append(g>=1.25 and sum(x>1 for x in v)>=5*len(v)/6); print('HOLDS' if ok[-1] else 'FAILS','3c B\'s sCoreQ against all A makes in common, list or not (coreQ) %.3f (needs 1.25)'%g,' '.join('%.2f'%x for x in v))
for a in 'AB': print('      coverage (skills / made in common)',a,' '.join('%.2f'%(p[a,u]['skills']/p[a,u]['common']) for p in P for u in U))
line('4 held on the starting lists','start',.97)
each('5 share of the grade at half of noise or more, at most a tenth',lambda o:1-o['struct']/o['grade'],lambda x:x<=.1,6); each('6a home over away, at least 1.5',lambda o:o['held']/o['away'],lambda x:x>=1.5,5); each('6b effective circuits a region, at least 100',lambda o:o['variety'],lambda x:x>=100,6)
num=lambda a,rx,fn:[float(x) for d in sys.argv[1:] for x in re.findall(r'^'+a+'-L'+L+rx,open(d+'/'+fn).read(),re.M)]
co=num('B',r'-.*"sharePercent":([\d.]+)','cost.txt'); z=r'-.*world\.ask \d+ gz (\d+)'; sb=num('B',z,'size.txt'); sa=num('A',z,'size.txt'); n=3*len(P)
ok.append(len(co)==n and max(co)<=6.5); print('HOLDS' if ok[-1] else 'FAILS','7 % of a tick, at most 6.5',co,'A',num('A',r'-.*"sharePercent":([\d.]+)','cost.txt')); ok.append(len(sb)==n==len(sa) and sum(sb)<=2*sum(sa) and max(sb)<=4e6); print('HOLDS' if ok[-1] else 'FAILS','8 bytes gzipped, at most 2 of A\'s and 4 MB',sb,'A',sa)
for k in ('sKinds','sKindsLow','held','less','kinds','common','sCoreN','coreN','mean','len','alive'): line(k,k,0)
for T in P:
    for a in 'AB': print(a,'inputs',[T[a,u]['ni'] for u in U],'core by inputs',[T[a,u]['coreBy'] for u in U])
print('ALL' if all(ok) else 'NOT ALL','(and line 9, memory, by hand)')
