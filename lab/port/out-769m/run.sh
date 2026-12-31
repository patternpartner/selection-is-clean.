#!/bin/bash
# #769 M2: a copy of G's leg-47 profile run on xB (circuits forget past 400,000 instructions). bash run.sh K
cd /home/user/selection-is-clean. || exit 1; K=$1; O=lab/port/out-769m; E=$O/xB.html; H=/home/user/n769m2; T=$H/live; mkdir -p $T; [ -e $O/m$K.done ] && exit 0
[ "$(sha1sum $E | cut -c1-12)" = e06b915d4b9b ] || { echo "ENGINE CHANGED"; exit 1; }
[ -d $H/prof ] || { cp -a /home/user/n753/prof $H/prof; cp /home/user/n753/x.chain.json /home/user/n753/x.chain.json.bin $H/; rm -f $H/prof/Singleton*; }
unshare -n python3 lab/port/own-net.py env ENGINE=$E UNION=bits PORT=8971 PROFILE=$H/prof CHAIN=$H/x.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=${SECS:-1260} EVERY=60 OUT=$T/m$K.jsonl timeout 1600 node lab/port/field-rate.js > $T/m$K.log 2>&1 &
bash lab/port/out-734/mem2.sh $T/mem$K.txt 1240 & wait
rm -rf $H/fp; cp -a $H/prof $H/fp; rm -f $H/fp/Singleton*; echo "== leg $K $(PROFILE=$H/fp PORT=8971 timeout 300 unshare -n python3 lab/port/own-net.py node lab/port/field-fpcheck.js 2>&1 | grep snapshots:)" >> $O/fpcheck.txt; rm -rf $H/fp
python3 - $T/m$K.jsonl $T/mem$K.txt $K >> $O/legs.txt <<'P'
import json,sys
J=[json.loads(l) for l in open(sys.argv[1]) if l.startswith('{')]; K=[j['K'] for j in J if 'K' in j]
R=[l.split() for l in open(sys.argv[2]) if len(l.split())==4]; m=[int(v[3]) for v in R]; fl=min([int(v[2]) for v in R if float(v[0])>240] or [0])
S=[j for j in J if 'slots' in j]; last=S[-1]['slots'] if S else []; first=S[0]['slots'] if S else []
print('leg',sys.argv[3],'ticks',(K[-1]-K[0]) if K else 0,'peakMB',max(m) if m else 0,'floorMB',fl,'threw',max([j.get('threw',0) or 0 for j in J] or [0]),'restored',' '.join('%s:%s'%(x[0],x[6]) for x in first),'alive',' '.join('%s:%s'%(x[0],x[2]) for x in last),'lifeticks',' '.join('%s:%s'%(x[0],x[1]) for x in last))
P
cp $T/m$K.jsonl $T/m$K.log $T/mem$K.txt $O/; echo done > $O/m$K.done
