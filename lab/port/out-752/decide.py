# #752: the registered lines of one pair.  python3 decide.py OUTDIR
import json,sys,math,glob,re,os
O=sys.argv[1]; U=['collective','u0','u1']; r={}
for f in glob.glob(O+'/r-*.json'):
    t=open(f).read().strip()
    if t: r[os.path.basename(f)[2:-5]]=json.loads(t.splitlines()[-1])
g=lambda v:math.exp(sum(map(math.log,v))/len(v)); z=lambda u,k:(r.get('S-L0-'+u) or {}).get(k,0) or 0
def gain(k): return [(r['B-L5-'+u][k]-z(u,k))/(r['A-L5-'+u][k]-z(u,k)) for u in U]
for k in ['kindsNew','kinds','sKinds','new12','strict','sum','held','common']: v=gain(k); print('gained %-9s B/A'%k,' '.join('%.2f'%x for x in v),' geo %.3f'%g([max(.01,x) for x in v]))
v=[r['B-L5-'+u]['mean']/r['A-L5-'+u]['mean'] for u in U]; print('mean grade, share of noise',' '.join('%.2f'%x for x in v),' geo %.3f'%g(v))
print('alive',[(u,r['A-L5-'+u]['alive'],r['B-L5-'+u]['alive']) for u in U]); print('held',[(u,r['A-L5-'+u]['held'],r['B-L5-'+u]['held']) for u in U])
K={}
for a in 'AB':
    t=0
    for L in range(1,6):
        J=[json.loads(l) for l in open('%s/%s-leg%d.jsonl'%(O,a,L)) if l.startswith('{')]; k=[j['K'] for j in J if 'K' in j]; t+=k[-1]-k[0]
    K[a]=t
print('ticks B/A %.3f'%(K['B']/K['A']))
for f in ['lines.txt','cost.txt','size.txt']: print('--',f); print(open(O+'/'+f).read().strip()[:3500])
