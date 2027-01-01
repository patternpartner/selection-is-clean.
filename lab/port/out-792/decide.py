import math,sys,os
D=os.path.dirname(os.path.abspath(__file__)); S=sys.argv[1:] or ['11','12','13','14','15','16']; P=sys.argv[0] and 'u'
def rd(s,f):
    R=[l.split() for l in open(f'{D}/{P}{s}-{f}.txt')]; return [(int(r[7]) if r[6]=='gens' else int(r[8]),r) for r in R]
def g(s,f): 
    out=[]
    for l in open(f'{D}/{P}{s}-{f}.txt'):
        w=l.split(); out.append((w[4],int(w[w.index('gens')+1]),float(w[w.index('told')+1])))
    return out
gm=lambda v: math.exp(sum(map(math.log,v))/len(v)); t=sh=gr=0
for s in S:
    c,f,h=g(s,0),g(s,1),g(s,2); assert len(c)==len(f)==len(h)==18 and [x[0] for x in c]==[x[0] for x in f]==[x[0] for x in h]
    r=lambda a,i,j: gm([a[k][1]/c[k][1] for k in range(i,j)])
    a,b,e,l=r(f,1,18),r(h,1,18),r(f,1,9),r(f,9,18); t+=a>=1.3; sh+=b>=1.3; gr+=l>e
    print('seed',s,'fresh/carried %.2f shuffled/carried %.2f | laws 2-9 %.2f laws 10-18 %.2f | given up: carried %d fresh %d shuffled %d'%(a,b,e,l,*[sum(1 for x in z[1:] if x[1]>=600) for z in (c,f,h)]))
print('TRANSFER' if t>=5 and sh>=5 else 'no transfer',t,sh,'| GROWS' if gr>=5 else '| does not grow by the rule',gr)
