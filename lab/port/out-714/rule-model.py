import re,math,os
D={}
for l in open(os.path.dirname(os.path.abspath(__file__))+'/decision.txt'):
    if not re.search(r' 300 home',l): continue
    s=int(re.search(r'SEED=(\d+)',l)[1]); a='GROWN' if 'RGAT' in l else 'FOUR' if 'RG=4' in l else 'LONG' if 'M=2048' in l else 'ONE'
    D[s,a]=dict(home=float(re.search(r'home ([\d.]+)',l)[1]),away=float(re.search(r'away ([\d.]+)',l)[1]),does=int(re.search(r'universe does (\d+)',l)[1]),gs=float(re.search(r'grade sum (\d+)',l)[1]))
c=[0]*4; G=[];H=[]
for s in range(101,107):
    O,F,L,R=(D[s,a] for a in('ONE','FOUR','LONG','GROWN')); r=[F['does']/O['does'],F['home']/max(.1,F['away']),F['does']/L['does'],R['does']/O['does']]; ok=[r[0]>=2,r[1]>=1.5,r[2]>=1.5,r[3]>=1.4]; c=[x+y for x,y in zip(c,ok)]; G.append(F['gs']/O['gs']); H.append(F['home']/O['home'])
    print(s,'universe does ONE %d FOUR %d LONG %d GROWN %d'%(O['does'],F['does'],L['does'],R['does']),'| x%.2f'%r[0],'grade x%.2f'%G[-1],'creature x%.2f (%.0f to %.0f)'%(H[-1],O['home'],F['home']),'home/away %.2f'%r[1],'over long %.2f'%r[2],'grown x%.2f (creature %.0f)'%(r[3],R['home']))
g=lambda v:math.exp(sum(map(math.log,v))/len(v)); print('1 more: %d of 6 | 2 grade geo %.2f | 3 creature geo %.2f | 4 kinds %d of 6 | 5 over long %d of 6 | 6 grown %d of 6'%(c[0],g(G),g(H),c[1],c[2],c[3]))
