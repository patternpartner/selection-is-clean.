#!/bin/bash
# #780 (PREREG.md): F33's arm B carried on at a fixed size, cores 2 and 3.   bash lab/port/out-780/run.sh LEG     (10 .. 17)
cd /home/user/selection-is-clean. || exit 1; L=$1; O=lab/port/out-780; E=$O/x780.html; H=/home/user/f780; T=$H/live; mkdir -p $T $H/saves; [ -e $O/leg$L.done ] && exit 0
[ "$(sha1sum $E | cut -c1-12)" = "$(cat $O/engine.sha)" ] || { echo "ENGINE CHANGED"; exit 1; }
[ -d $H/prof ] || cp -a /home/user/f769/F33/B/prof $H/prof
taskset -c 2,3 unshare -n python3 lab/port/own-net.py env ENGINE=$E UNION=bits PORT=8971 PROFILE=$H/prof HASH='#long' DEVMEM=4 JANK=1 SECS=1260 EVERY=60 OUT=$T/leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $T/leg$L.log 2>&1 &
bash lab/port/out-734/mem2.sh $T/mem$L.txt 1240 & wait
case " 10 13 17 " in *" $L "*) mkdir -p $H/x$L; cp -a $H/prof/. $H/x$L/; PROFILE=$H/x$L PORT=8971 OUT=$H/saves/L$L taskset -c 2,3 unshare -n python3 lab/port/own-net.py node lab/port/out-681/extract.js > $T/x$L.log 2>&1;; esac
python3 - $T/leg$L.jsonl $T/mem$L.txt $L <<'P' | tee -a $O/legs.txt
import json,sys
J=[json.loads(l) for l in open(sys.argv[1]) if l.startswith('{')]; K=[j['K'] for j in J if 'K' in j]; R=[l.split() for l in open(sys.argv[2]) if len(l.split())==4 and l.split()[1]=='2,3']; m=[int(v[3]) for v in R]; fl=min([int(v[2]) for v in R if float(v[0])>240] or [0])
S=[j for j in J if j.get('slots')]; last=S[-1]['slots'] if S else []; first=S[0]['slots'] if S else []
print('leg',sys.argv[3],'ticks',(K[-1]-K[0]) if K else 0,'peakMB',max(m or [0]),'floorMB',fl,'start',' '.join('%s:%s'%(x[0],x[2]) for x in first),'end',' '.join('%s:%s:%s'%(x[0],x[2],x[1]) for x in last),'threw',max([j.get('threw',0) for j in J] or [0]))
P
cp $T/leg$L.jsonl $T/mem$L.txt $O/; echo done > $O/leg$L.done
