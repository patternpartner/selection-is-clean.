#!/bin/bash
# the third day claim (out-848/CLAIM.md): one fresh phone field from founders on x780.html (3addc9c94602, #784's pages), alone, 1,260 s legs, a reload between, 68 legs. bash run.sh LEG
# code runs from the worktree /home/user/w848 at ac6f2b98 (engine session attack 7), outputs go to the main checkout
cd /home/user/w848 || exit 1; [ "$(git rev-parse --short=8 HEAD)" = ac6f2b98 ] || { echo "WORKTREE MOVED"; exit 1; }; L=$1; O=/home/user/selection-is-clean./lab/port/out-848; E=lab/port/out-848/x780.html; H=/home/user/n848; T=$H/live; mkdir -p $T $H/prof $H/saves; [ -e $O/leg$L.done ] && exit 0
[ "$(sha1sum $E | cut -c1-12)" = 3addc9c94602 ] || { echo "ENGINE CHANGED"; exit 1; }
[ "$(cat sim.worker.js universe.html index.html | sha1sum | cut -c1-12)" = "$(cat lab/port/out-848/pages.sha)" ] || { echo "PAGES CHANGED"; exit 1; }
unshare -n python3 lab/port/own-net.py env ENGINE=$E UNION=bits PORT=8971 PROFILE=$H/prof CHAIN=$H/x.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=${SECS:-1260} EVERY=60 OUT=$T/leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $T/leg$L.log 2>&1 &
bash lab/port/out-734/mem2.sh $T/mem$L.txt 1240 & wait
rm -rf $H/fp; cp -a $H/prof $H/fp; rm -f $H/fp/Singleton*; echo "== leg $L $(PROFILE=$H/fp PORT=8971 timeout 300 unshare -n python3 lab/port/own-net.py node lab/port/field-fpcheck.js 2>&1 | grep snapshots:)" >> $O/fpcheck.txt; rm -rf $H/fp
case " 4 8 12 16 20 24 28 32 36 40 44 48 52 56 60 64 68 " in *" $L "*) rm -rf $H/xprof; cp -a $H/prof $H/xprof; rm -f $H/xprof/Singleton*; PROFILE=$H/xprof PORT=8971 OUT=$H/saves/L$L unshare -n python3 lab/port/own-net.py node lab/port/out-681/extract.js > $T/x$L.log 2>&1; rm -rf $H/xprof;; esac
python3 - $T/leg$L.jsonl $T/mem$L.txt $L >> $O/legs.txt <<'P'
import json,sys
J=[json.loads(l) for l in open(sys.argv[1]) if l.startswith('{')]; K=[j['K'] for j in J if 'K' in j and j.get('U')==3]
R=[l.split() for l in open(sys.argv[2]) if len(l.split())==4]; m=[int(v[3]) for v in R]; fl=min([int(v[2]) for v in R if float(v[0])>240] or [0])
S=[j for j in J if 'slots' in j]; last=S[-1]['slots'] if S else []; first=S[0]['slots'] if S else []
print('leg',sys.argv[3],'ticks',(K[-1]-K[0]) if K else 0,'peakMB',max(m) if m else 0,'floorMB',fl,'threw',max([j.get('threw',0) or 0 for j in J] or [0]),'lost',(S[0].get('lost') if S else None),'restored',' '.join('%s:%s'%(x[0],x[6]) for x in first),'alive',' '.join('%s:%s'%(x[0],x[2]) for x in last),'lifeticks',' '.join('%s:%s'%(x[0],x[1]) for x in last))
P
cp $T/leg$L.jsonl $T/leg$L.log $T/mem$L.txt $O/; echo done > $O/leg$L.done
