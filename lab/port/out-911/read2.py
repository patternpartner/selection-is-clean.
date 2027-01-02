# the same runs, kinds counted as the river counts them: any that ever held 5% before the start (peaks from the save's river), dead = under 1% or gone
import json,subprocess,sys
js='''const fs=require('fs');const h=JSON.parse(JSON.parse(fs.readFileSync(process.argv[1])).p).world.ask.kh;const M={};for(const c of h.s){let t=0;for(let q=1;q<c.length;q+=2)t+=c[q];for(let q=0;q<c.length;q+=2)M[c[q]]=Math.max(M[c[q]]||0,c[q+1]/t);}console.log(JSON.stringify(M));'''
D=R=0
for leg,u in [(l,u) for l in (44,24,60) for u in ('u0','u1','collective')]:
    fn='lab/port/out-911/%s%s.txt'%('' if leg==44 else 'L%d-'%leg,u)
    try: open(fn)
    except FileNotFoundError: print('missing',fn); continue
    P=json.loads(subprocess.run(['node','--max-old-space-size=3000','-e',js,'/home/user/h797/saves/L%d-%s.json'%(leg,u)],capture_output=True,text=True).stdout)
    L=[l for l in open(fn) if l.startswith('TAG')]; a=json.loads(L[0][5:]); seq=[json.loads(l[4:])['s'] for l in L[1:]]; nm=a['names']; al0=a['s']['al']; b=seq[-1]; out=[]
    for i,k in enumerate(nm):
        k=str(k)
        if P.get(k,0)<.05: continue
        n0=a['s']['K'].get(k,{'n':0})['n']/al0; n1=b['K'].get(k,{'n':0})['n']/b['al']; t=b['T'].get(str(min(255,i+1)),0)/b['al']
        gone=n1<.01; 
        if gone and n0>=.01: D+=t<.01; R+=t>=.01
        out.append('%s %.3f>%.3f tag %.3f%s'%(k,n0,n1,t,' GONE' if gone else ''))
    print('leg',leg,u,len(out),'kinds that ever held 5%:',' | '.join(out)); print('   new names of 1% or more at the end:',[(k,round(o['n']/b['al'],3),{nm[int(t)-1] if int(t) else 0:n for t,n in o['t'].items()}) for k,o in b['K'].items() if k not in a['s']['K'] and o['n']>=.01*b['al']])
print('gone:',D+R,'of them with no descendants',D)
