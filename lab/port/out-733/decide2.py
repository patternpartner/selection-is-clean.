# #733's second reading. python3 decide2.py LEG DIR...   each DIR: read-legLEG.jsonl, start.jsonl (ask-read.js of the common start), cost.txt, size.txt, mem.txt ("seconds cores MB", leg 5)
import re,sys,math,json
L=sys.argv.pop(1); U=('collective','u0','u1'); P=[]; D=sys.argv[1:]
for d in D:
    T={}
    for l in open(d+'/read-leg'+L+'.jsonl'): o=json.loads(l); m=re.match(r'([AB])-L'+L+r'-(\S+)',o['f']); T[m[1],m[2]]=o
    for l in open(d+'/start.jsonl'): o=json.loads(l); T['S',o['f'].split('-')[-1]]=o
    assert len(T)==9,(d,sorted(T)); P.append(T)
ok=[]; gm=lambda r:math.exp(sum(map(math.log,r))/len(r))
def gain(n,k,need):
    G=lambda p,a,u:p[a,u][k]-p['S',u][k]; q=lambda b,a:0.01 if b<=0 else 4. if a<=0 else max(.01,min(4.,b/a))   # a ratio of gains, held between .01 and 4: an arm that hardly gained cannot carry the mean
    r=[q(sum(G(p,'B',u) for u in U),sum(G(p,'A',u) for u in U)) for p in P]; up=[(G(p,'B',u),G(p,'A',u)) for p in P for u in U]; lv=gm([sum(p['B',u][k] for u in U)/sum(p['A',u][k] for u in U) for p in P]); g=gm(r)
    if need: ok.append(g>=need and all(b>0 and b>a for b,a in up))
    print(('HOLDS' if ok[-1] else 'FAILS') if need else '     ',n,k,'GAINED %.3f'%g,'(needs %.2f)'%need if need else '(reported)','pairs',' '.join('%.2f'%x for x in r),'| B/A gained',' '.join('%d/%d'%x for x in up),'| level %.3f'%lv)
def each(name,f,test,k):
    v=[f(p['B',u]) for p in P for u in U]; n=sum(test(x) for x in v); ok.append(n>=k*len(v)/6); print('HOLDS' if ok[-1] else 'FAILS',name,n,'of',len(v),' '.join('%.3g'%x for x in v))
for n,k in(('1','common'),('1','skills'),('2','kindsNew'),('3','coreQN')): gain(n,k,1.75)
r=[sum(p['B',u]['start'] for u in U)/sum(p['A',u]['start'] for u in U) for p in P]; ok.append(gm(r)>=.97); print('HOLDS' if ok[-1] else 'FAILS','4 held on the starting lists %.3f (needs 0.97)'%gm(r),r)
each('5 share of the grade near noise, at most a tenth',lambda o:1-o['struct']/o['grade'],lambda x:x<=.1,6); each('6a home over away, at least 1.5',lambda o:o['held']/o['away'],lambda x:x>=1.5,5); each('6b effective circuits a region, at least 100',lambda o:o['variety'],lambda x:x>=100,6)
num=lambda a,rx,fn:[float(x) for d in D for x in re.findall(r'^'+a+'-L'+L+rx,open(d+'/'+fn).read(),re.M)]; c=r'-.*"sharePercent":([\d.]+)'; z=r'-.*world\.ask \d+ gz (\d+)'; co=num('B',c,'cost.txt'); sb=num('B',z,'size.txt'); sa=num('A',z,'size.txt'); n=3*len(P)
ok.append(len(co)==n and max(co)<=6.5); print('HOLDS' if ok[-1] else 'FAILS','7 % of a tick, at most 6.5',co,'A',num('A',c,'cost.txt'))
ok.append(len(sb)==n==len(sa) and sum(sb)<=2*sum(sa) and max(sb)<=4e6); print('HOLDS' if ok[-1] else 'FAILS','8 ask save gzipped, at most 2 of A\'s and 4 MB',sb,'A',sa)
for d in D:   # leg 5 is odd: A on cores 0,1, B on 2,3
    m={}; [m.setdefault(x.split()[1],[]).append(int(x.split()[2])) for x in open(d+'/mem.txt')]; a,b=max(m['0,1']),max(m['2,3']); ok.append(b-a<=1024); print('HOLDS' if ok[-1] else 'FAILS','9 page, MB, peak of leg 5: B',b,'A',a)
for k in('sKindsNew','sCoreQN','sCoreQ','coreQ','coreN','held','len'): gain(' ',k,0)
for a in 'SAB': print('      ',a,'alive',[p[a,u]['alive'] for p in P for u in U],'inputs',[p[a,u]['ni'] for p in P for u in U],'mean grade',[p[a,u]['mean'] for p in P for u in U],'skills/common',['%.2f'%(p[a,u]['skills']/p[a,u]['common']) for p in P for u in U])
print('ALL' if all(ok) else 'NOT ALL')
