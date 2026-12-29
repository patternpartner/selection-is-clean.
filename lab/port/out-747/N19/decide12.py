# N19 horizon rule (HORIZON.md): gains over legs 6-12 (L12 - L5), B over A, pooled over three universes.
import json,glob
D='lab/port/out-747/N19/'; R=lambda f:json.loads(open(f).read().splitlines()[0])
K=('kindsNew','strict','sum','common','held','uKinds','uHeld','sKinds')
G={k:[0,0] for k in K}; st=[0,0]; al=[]; va=[]; E={k:[0,0] for k in ('kindsNew','sum','common')}
for u in ('collective','u0','u1'):
    a5,b5,a12,b12=[R(D+'h/r-%s-%s.json'%(x,u)) for x in ('A-L5','B-L5','A-L12','B-L12')]
    s0=R(D+'r-S-L0-%s.json'%u); ea,eb=R(D+'r-A-L5-%s.json'%u),R(D+'r-B-L5-%s.json'%u)
    g={k:(a12[k]-a5[k],b12[k]-b5[k]) for k in K}
    for k in K: G[k][0]+=g[k][0]; G[k][1]+=g[k][1]
    for k in E: E[k][0]+=ea[k]-s0[k]; E[k][1]+=eb[k]-s0[k]
    st[0]+=a12['start']; st[1]+=b12['start']; al.append((a12['alive'],b12['alive'])); va+=[int(x) for x in b12['variety'].split()]
    print(u,' '.join('%s %.2f'%(k,g[k][1]/g[k][0]) for k in K),'| alive A %d B %d | variety B %s'%(a12['alive'],b12['alive'],b12['variety']))
tk={'A':[],'B':[]}
for a in 'AB':
    for L in range(1,13):
        f=D+'%s-leg%d.jsonl'%(a,L); k=[j['K'] for j in map(json.loads,open(f)) if 'K' in j]; tk[a].append(k[-1]-k[0])
r={k:G[k][1]/G[k][0] for k in K}; t=sum(tk['B'][5:])/sum(tk['A'][5:])
print('POOLED legs 6-12',' '.join('%s %.3f'%x for x in r.items()),'| start (leg-0 lists) %.3f'%(st[1]/st[0]),'| ticks B/A legs 6-12 %.3f'%t)
print('per leg, legs 1-5 against 6-12 (gain/5 vs gain/7):')
for k in E: print('  %s A %.0f -> %.0f (x%.2f)  B %.0f -> %.0f (x%.2f)'%(k,E[k][0]/5,G[k][0]/7,(G[k][0]/7)/(E[k][0]/5),E[k][1]/5,G[k][1]/7,(G[k][1]/7)/(E[k][1]/5)))
print('ticks per leg A',tk['A'],'B',tk['B'])
print('RULE: kindsNew>=1',r['kindsNew']>=1,'| uHeld>=1',r['uHeld']>=1,'| start>=0.97',st[1]/st[0]>=.97,'| alive>=1000',all(b>=1000 or a<1000 for a,b in al),'| variety>=100',min(va)>=100,'(min %d)'%min(va))
