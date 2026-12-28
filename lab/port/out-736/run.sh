#!/bin/bash
# #736 (PREREG.md): bash run.sh      six simulations, three at a time, then the readings
cd /home/user/selection-is-clean. || exit 1; O=lab/port/out-736; D=/home/user/s736r; mkdir -p $D; export TASKS=1 TASK_N0=8 TASK_NMAX=8; E=lab/port/out-734/xA.html
for a in S R; do SX=200; [ $a = R ] && SX=1; for u in collective u0 u1; do [ -s $D/$a-5-$u.json ] || TASK_ASKSEX=$SX LEGS=5 TICKS=1530 BURST=45 OUT=$D/$a- node --max-old-space-size=4500 lab/port/ask-sim.js $E /home/user/f734/S-L0-$u.json > $O/$a-$u.log 2>&1 & done; wait; done
for a in S R; do for u in collective u0 u1; do REF=/home/user/f734/S-L0- LEGS=1 TICKS=0 RELOAD=0 OUT=/tmp/k736-$a- PATCH=lab/port/ask-kinds.js TASK_ASKNMAX=12 node --max-old-space-size=4500 lab/port/ask-sim.js lab/port/out-735/xS.html $D/$a-5-$u.json 2>/dev/null | head -1 > $O/r-$a-$u.json & done; wait; done; rm -f /tmp/k736-*
python3 - <<'P'
import json
O='lab/port/out-736/'; t={}
for u in ('collective','u0','u1'):
    s=json.load(open('lab/port/out-734/F24/r-S-L0-%s.json'%u)); r={a:json.load(open(O+'r-%s-%s.json'%(a,u))) for a in 'SR'}
    for k in ('held','common','kindsNew','strict','sum'):
        if k in s: g=[r[a][k]-s[k] for a in 'SR']; t.setdefault(k,[0,0]); t[k][0]+=g[0]; t[k][1]+=g[1]; print(u,k,'start',s[k],'gain S',round(g[0],1),'R',round(g[1],1),'share %.3f'%(g[1]/g[0]))
    print(u,'start lists held: start',s['start'],'S',r['S']['start'],'R',r['R']['start'],'variety',r['S']['variety'],'|',r['R']['variety'])
for k,v in t.items(): print('ALL',k,'R/S %.3f'%(v[1]/v[0]))
P
