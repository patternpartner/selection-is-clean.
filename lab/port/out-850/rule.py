# #850's ruling, as CLAIM.md (out-848 lines, A-K) says it.  python3 rule.py [LAST=68]
# Thirds per universe by its OWN ticks (snapshot ticks at each kept save, fpcheck.txt) from its first cut (L4 in all three) to the last
# reading; each reading interval is assigned to the third holding its midpoint. Readings every 4 legs.
import json,re,os,sys
O='lab/port/out-850'; K='/home/user/n850/keys/L%d-%s.keys.json'; U=('collective','u0','u1')
LAST=int(sys.argv[1]) if len(sys.argv)>1 else 68; R=list(range(4,LAST+1,4))
S={}
for l in open(O+'/fpcheck.txt'):
    m=re.match(r'== leg (\d+) ',l)
    if m: S[int(m[1])]={u:int(t) for u,t in re.findall(r'(collective|u0|u1)\s+snap ticks\s+(\d+)',l)}
legs={}
for l in open(O+'/legs.txt'):
    m=re.match(r'leg (\d+) ticks (\d+) peakMB (\d+) floorMB (\d+) threw (\d+).*restored (.*) alive (.*) lifeticks',l)
    if m: legs[int(m[1])]=dict(peak=int(m[3]),floor=int(m[4]),threw=int(m[5]),rest=m[6].strip(),alive=m[7].strip())
out={}
for u in U:
    T=[S[L][u] for L in R]; t0,t3=T[0],T[-1]; b1=t0+(t3-t0)/3; b2=t0+2*(t3-t0)/3
    seen=set(); iv=[]
    cut=[json.loads(l) for L in R for l in open('%s/cuts-L%d.txt'%(O,L)) if '"L%d-%s"'%(L,u) in l]
    for i,L in enumerate(R):
        d=json.load(open(K%(L,u))); ks=d['kindsNew']; nv=d['newV']
        new=[(k,v) for k,v in zip(ks,nv) if k not in seen]; seen|=set(ks)
        if i==0: continue
        dt=T[i]-T[i-1]; mid=(T[i]+T[i-1])/2; th=0 if mid<=b1 else (2 if mid>b2 else 1)
        ncut=len(set(cut[i]['ids'])-set(cut[i-1]['ids']))>0
        iv.append(dict(L=L,th=th,dt=dt,new=len(new),q=sum(v<58.5 for k,v in new),e=sum(v<29.25 for k,v in new),g=sum(v for k,v in new),cut=ncut))
    agg=lambda th,f: sum(x[f] for x in iv if x['th']==th)
    r={}
    for th in (0,2):
        dt=agg(th,'dt'); r[th]=dict(readings=[x['L'] for x in iv if x['th']==th],ticks=dt,new10k=agg(th,'new')/dt*1e4,q10k=agg(th,'q')/dt*1e4,e10k=agg(th,'e')/dt*1e4,mean=agg(th,'g')/max(1,agg(th,'new')),cuts=sum(x['cut'] for x in iv if x['th']==th))
    out[u]=r
    print(u,'| first third',r[0]['readings'],'cuts',r[0]['cuts'],'| last third',r[2]['readings'],'cuts',r[2]['cuts'])
    print('   LINE 1 new per 10k: %.0f -> %.0f  ratio %.3f'%(r[0]['new10k'],r[2]['new10k'],r[2]['new10k']/r[0]['new10k']))
    print('   LINE 3 under 1/4 noise per 10k %.0f -> %.0f (%.3f), under 1/8 %.0f -> %.0f (%.3f), mean grade %.1f -> %.1f'%(r[0]['q10k'],r[2]['q10k'],r[2]['q10k']/r[0]['q10k'],r[0]['e10k'],r[2]['e10k'],r[2]['e10k']/r[0]['e10k'],r[0]['mean'],r[2]['mean']))
sm=lambda th,f: sum(out[u][th][f] for u in U)
print('SUM LINE 1 %.3f'%((sm(2,'new10k')/sm(0,'new10k'))), '| LINE 3 q %.3f e %.3f'%(sm(2,'q10k')/sm(0,'q10k'),sm(2,'e10k')/sm(0,'e10k')))
lo=[(u,out[u][2]['new10k']/out[u][0]['new10k']) for u in U]; best=max(lo,key=lambda x:x[1])[0]
print('SUM LINE 1 without the universe that gains most (%s): %.3f'%(best,sum(out[u][2]['new10k'] for u in U if u!=best)/sum(out[u][0]['new10k'] for u in U if u!=best)))
L=sorted(x for x in legs if x>=5); n=len(L); f=[x for x in L if x<=4+(LAST-4)//3]; l=[x for x in L if x>LAST-(LAST-4)//3]
pf=max(legs[x]['peak'] for x in f); print('LINE 6 page: first-third legs %d-%d floor min %d peak max %d | last-third legs %d-%d floor min %d peak max %d | floor ratio %.3f (<=1.1), peak ratio %.3f (<=1.5)'%(f[0],f[-1],min(legs[x]['floor'] for x in f),pf,l[0],l[-1],min(legs[x]['floor'] for x in l),max(legs[x]['peak'] for x in l),min(legs[x]['floor'] for x in l)/min(legs[x]['floor'] for x in f),max(legs[x]['peak'] for x in l)/pf))
