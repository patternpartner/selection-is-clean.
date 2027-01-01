import re,sys
D={}
for l in open(sys.argv[1] if len(sys.argv)>1 else 'lab/port/out-787/m1.txt'):
    m=re.match(r'SEED=(\d+) (.*?) \| +(\d+) home',l); n=re.search(r'NZ (\d+)/(\d+)/(\d+)/(\d+)',l); arm='0' if 'BUY=0' in m[2] else m[2].replace('NZL=4 ','')
    if n: D.setdefault((arm,int(m[1])),[]).append((float(re.search(r'a head ([\d.]+)',l)[1]),int(n[1])+int(n[2]),float(re.search(r'shut ([\d.]+)',l)[1]),int(re.search(r'does (\d+)',l)[1])))
A={}
for (a,s),v in sorted(D.items()):
    f=[ '%d:%.2f'%(i+1,v[i][0]/v[i-1][0]) for i in range(1,len(v)) if v[i][0]<.8*v[i-1][0]]; w=v[4:10]; print(a.ljust(18),s,'readings',len(v),'held 5-10',round(sum(x[0] for x in w)/len(w)) if w else '-','under a quarter',round(sum(x[1] for x in w)/len(w)) if w else '-','shut at last',v[-1][2],'does',v[-1][3],'FALLS',f or 'none')
    if len(v)==10: A.setdefault(a,{})[s]=[sum(x[0] for x in w),sum(x[1] for x in w)]
for a in A:
    if a!='0':
        c=sorted(set(A[a])&set(A.get('0',{}))); print(a,'over none, seeds',c,'held %.3f under a quarter %.3f'%tuple(sum(A[a][s][k] for s in c)/max(1,sum(A['0'][s][k] for s in c)) for k in (0,1)))
