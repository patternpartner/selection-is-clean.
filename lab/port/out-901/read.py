# #901: the registered reading. Only sizes whose legs are all in
import json,re,math,glob,os
os.chdir(os.path.dirname(os.path.abspath(__file__))); S=(50000,100000,200000,400000,800000)
def slope(p):
    x=[math.log(a) for a,_ in p]; y=[math.log(b) for _,b in p]; mx=sum(x)/len(x); my=sum(y)/len(y); return sum((a-mx)*(b-my) for a,b in zip(x,y))/sum((a-mx)**2 for a in x)
for u in ('u0','collective'):
    R={}
    for k in S:
        try: L=[json.loads(re.search(r'\{.*\}',l)[0]) for l in open(f'{k}-{u}.log')]
        except FileNotFoundError: continue
        need=24 if k==800000 else 10
        if len(L)<need: print(u,k,'legs',len(L),'of',need); continue
        t=L[-5:]; m=lambda q:sum(z[q] for z in t)/5; cut=[i+1 for i,z in enumerate(L) if z.get('aCut')]
        R[k]=dict(held=m('aHeld'),grade=m('aLev'),length=m('aLen'),done=m('aDone'),new=(L[-1]['aMast']-L[-6]['aMast'])/5)
        print(u,k,{q:round(v) for q,v in R[k].items()},'mean grade %.2f'%(R[k]['grade']/R[k]['held']),'cut in legs',cut,'' if k<800000 or any(c<=need-5 for c in cut) else 'NOT CUT BEFORE THE LEGS READ: beside only')
        if k==800000 and not any(c<=need-5 for c in cut): R.pop(k)
    if len(R)>=4: print('  slopes',{q:round(slope([(k,v[q]) for k,v in R.items()]),3) for q in ('held','grade','length','done','new')})
