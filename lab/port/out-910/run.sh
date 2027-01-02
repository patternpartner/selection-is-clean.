#!/bin/bash
# #910: PREREG.md. One leg: bash lab/port/out-910/run.sh RUN LEG   RUN 1 2 3 4 = A B B A; runs 1 2 start from copies of the field #909's run 1 ended with, runs 3 4 from its run 4's
R=/home/user/selection-is-clean.; cd /home/user/w909 || exit 1; N=$1; L=$2; O=$R/lab/port/out-910; H=/home/user/h910/run$N; T=$H/live; mkdir -p $T $H/saves; [ -e $O/r$N-leg$L.done ] && exit 0
ARM=$(echo A B B A | cut -d' ' -f$N); E=$O/x$ARM.html; grep -q "$(sha1sum $E | cut -c1-12).*x$ARM" $O/engines.sha || { echo "ENGINE CHANGED"; exit 1; }
if [ $L = 1 ] && [ ! -e $H/started ]; then mkdir -p $H/prof; S=$(echo 1 1 4 4 | cut -d' ' -f$N); cp -a /home/user/h909/run$S/prof/. $H/prof/; touch $H/started; fi
taskset -c 2,3 unshare -n python3 lab/port/own-net.py env ENGINE=$E UNION=bits PORT=8996 PROFILE=$H/prof HASH='#long' DEVMEM=2 JANK=1 HIST=1 SECS=1260 EVERY=60 OUT=$T/leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $T/leg$L.log 2>&1 &
bash lab/port/out-734/mem2.sh $T/mem$L.txt 1240 & wait
mkdir -p $H/x$L; cp -a $H/prof/. $H/x$L/; PROFILE=$H/x$L PORT=8996 OUT=$H/saves/L$L taskset -c 2,3 unshare -n python3 lab/port/own-net.py node lab/port/out-681/extract.js > $T/x$L.log 2>&1
python3 - $T/leg$L.jsonl $T/mem$L.txt "$N $ARM leg $L" <<'P' | tee -a $O/legs.txt
import json,sys
J=[json.loads(l) for l in open(sys.argv[1]) if l.startswith('{')]; K=[j['K'] for j in J if 'K' in j]; R=[l.split() for l in open(sys.argv[2]) if len(l.split())==4 and l.split()[1]=='2,3']
S=[j for j in J if j.get('slots')]; last=S[-1]['slots'] if S else []
print('run',sys.argv[3],'ticks',(K[-1]-K[0]) if K else 0,'peakMB',max([int(v[3]) for v in R] or [0]),'after2min',max([int(v[2]) for v in R if float(v[0])>120] or [0]),'restored',' '.join('%s:%s'%(x[0],x[6]) for x in last),'end',' '.join('%s:%s:%s'%(x[0],x[2],x[1]) for x in last),'threw',max([j.get('threw',0) for j in J] or [0]))
P
cp $T/leg$L.jsonl $O/r$N-leg$L.jsonl; cp $T/mem$L.txt $O/r$N-mem$L.txt; echo done > $O/r$N-leg$L.done
