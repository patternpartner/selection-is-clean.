# #850's lines for FIELD B.  python3 lab/port/out-797/claimB.py      (CLAIM.md with A-K; the measuring session's list of 08:56)
import json,re,os
O='lab/port/out-797/'; H='/home/user/h797/'; U=('u0','u1','collective'); S=[4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68]; FIRST={'u0':4,'u1':2,'collective':4}
K={}; leg={}
for l in open(O+'legs.txt'):
    m=re.match(r'leg (\d+) ticks (\d+) peakMB (\d+) floorMB (\d+) restored (.*?) end (.*?) threw (\d+)',l)
    if m and int(m[1])<=68: L=int(m[1]); K[L]={x.split(':')[0]:int(x.split(':')[2]) for x in m[6].split()}; leg[L]=(int(m[3]),int(m[4]),m[5],m[6],int(m[7]))
cuts={}
for l in open(O+'cuts.txt'): j=json.loads(l); cuts[j['f']]=(set(j['ids']),j['ni'])
def near(t,u): return min(S,key=lambda L:abs(K[L][u]-t))
sumE=[0,0]; rate={}; q={}; E=[0,0,0]; Z=[0,0,0]
tot={'e':[0,0],'l':[0,0],'q':[0,0,0,0],'t':[0,0,0,0]}
for u in U:
    a=K[FIRST[u]][u]; b=K[68][u]; A1=near(a+(b-a)/3,u); A2=near(a+2*(b-a)/3,u); un=set(); prev=None; pk=None; G={}; line=[]; B2=[0,0,0,0]
    for L in S:
        f=H+'keys/L%d-%s.txt'%(L,u)
        if not os.path.exists(f): print('MISSING',f); break
        J=json.load(open(f)); ks=J['kindsNew']; nv=J['newV']; k=set(ks); fresh=[i for i,x in enumerate(ks) if x not in un]
        if prev is not None:
            back=sum(1 for x in k if x in un and x not in pk); kept=sum(1 for x in k if x in pk); B2[0]+=len(k); B2[1]+=kept; B2[2]+=back; B2[3]+=len(fresh)
            d=K[L][u]-K[prev][u]; hrs=(L-prev)*.35; new=cuts['L%d-%s'%(L,u)][0]-cuts['L%d-%s'%(prev,u)][0]
            G[L]=(len(fresh),sum(1 for i in fresh if nv[i]<58.5),sum(1 for i in fresh if nv[i]<29.25),d,hrs,len(new)); line.append('L%d %d(%d)'%(L,len(fresh)/d*1e4,len(new)))
        un|=k; pk=k; prev=L
    e=[G[L] for L in G if L<=A1]; l=[G[L] for L in G if L>A2]; s=lambda g,i:sum(x[i] for x in g)
    print('\n'+u,'early third to L%d, late from L%d; new kinds per 10k ticks (new starts):'%(A1,A2),' '.join(line))
    print('  1 late/early per tick %.3f  per hour %.3f'%(s(l,0)/s(l,3)/(s(e,0)/s(e,3)), s(l,0)/s(l,4)/(s(e,0)/s(e,4))))
    print('  2 of kinds read: seen before %.4f (held from the last reading %.4f, came back %.4f)'%((B2[1]+B2[2])/B2[0],B2[1]/B2[0],B2[2]/B2[0]))
    print('  3 under a quarter %.3f  under an eighth %.3f (per tick, late/early)'%(s(l,1)/s(l,3)/(s(e,1)/s(e,3)), s(l,2)/s(l,3)/(s(e,2)/s(e,3))))
    print('  A intervals with new starts: early %d of %d, late %d of %d; C inputs'%(sum(x[5]>0 for x in e),len(e),sum(x[5]>0 for x in l),len(l)),sorted({cuts['L%d-%s'%(L,u)][1] for L in S}))
    rate[u]=(e,l)
for name,us in [('summed',U)]+[('without '+x,[y for y in U if y!=x]) for x in U]:
    f=lambda w,i:sum(sum(x[i] for x in rate[u][w])/sum(x[3] for x in rate[u][w]) for u in us)
    print(name,'1: %.3f  quarter %.3f  eighth %.3f'%(f(1,0)/f(0,0),f(1,1)/f(0,1),f(1,2)/f(0,2)))
print('\n4 SELECTED (from L44, three legs; new kinds no earlier reading up to L44 held)')
t=[0,0]
for u in U:
    un=set()
    for L in S:
        if L<=44: un|=set(json.load(open(H+'keys/L%d-%s.txt'%(L,u)))['kindsNew'])
    r=[]
    for a in 'SR':
        f='/home/user/s797/keys-%s-%s.json'%(a,u)
        if os.path.exists(f): r.append(len(set(json.load(open(f))['kindsNew'])-un))
    if len(r)==2: t[0]+=r[0]; t[1]+=r[1]; print(' ',u,r,'%.3f'%(r[1]/r[0]))
if t[0]: print('  pooled %.3f (0.333)'%(t[1]/t[0]))
print('\n5 LINES of 2.5% or more since the reading eight legs before')
for u in U: print(' ',u,' '.join('L%d:%d'%(L,json.loads(open(O+'r/G%d-%s.json'%(L,u)).read().strip().split('\n')[-1])['lines']) for L in range(12,69,4) if os.path.exists(O+'r/G%d-%s.json'%(L,u))))
e=[leg[L] for L in range(5,25)]; l=[leg[L] for L in range(45,69)]; md=lambda v:sorted(v)[len(v)//2]
print('\n6 page: floor median early %d late %d = %.3f (1.1); lowest %d / %d; highest early %d late %d = %.3f (1.5)'%(md([x[1] for x in e]),md([x[1] for x in l]),md([x[1] for x in l])/md([x[1] for x in e]),min(x[1] for x in e),min(x[1] for x in l),max(x[0] for x in e),max(x[0] for x in l),max(x[0] for x in l)/max(x[0] for x in e)))
low=[(L,x) for L in leg for x in leg[L][3].split() if int(x.split(':')[1])<1000]; bad=[(L,x) for L in leg if L>1 for x in leg[L][2].split() if not x.split(':')[1].isdigit() or int(x.split(':')[1])<1000]
print('  legs',len(leg),'threw',max(x[4] for x in leg.values()),'under 1,000 at an end:',low,'not whole at a load:',bad)
