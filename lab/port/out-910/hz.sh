#!/bin/bash
# #910's horizon (HORIZON.md): both arms at once from founders, cores changed every leg.   bash lab/port/out-910/hz.sh LEG
R=/home/user/selection-is-clean.; cd /home/user/w909 || exit 1; L=$1; O=$R/lab/port/out-910; Z=/home/user/hz910; [ -e $O/hz-leg$L.done ] && exit 0
arm(){ A=$1; C=$2; E=$O/x$A.html; grep -q "$(sha1sum $E | cut -c1-12).*x$A" $O/engines.sha || { echo "ENGINE CHANGED"; exit 1; }; H=$Z/$A; T=$H/live; mkdir -p $T $H/prof $H/saves
 taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=$E UNION=bits PORT=8996 PROFILE=$H/prof HASH='#long' DEVMEM=2 JANK=1 HIST=1 SECS=1260 EVERY=60 OUT=$T/leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $T/leg$L.log 2>&1
 if [ $((L%2)) = 0 ]; then mkdir -p $H/x$L; cp -a $H/prof/. $H/x$L/; PROFILE=$H/x$L PORT=8996 OUT=$H/saves/L$L taskset -c $C unshare -n python3 lab/port/own-net.py node lab/port/out-681/extract.js > $T/x$L.log 2>&1; fi; }
if [ $((L%2)) = 1 ]; then CA=0,1; CB=2,3; else CA=2,3; CB=0,1; fi; arm A $CA & arm B $CB & bash lab/port/out-734/mem2.sh $Z/mem$L.txt 1240 & wait
for a in A B; do [ $a = A ] && C=$CA || C=$CB; python3 - $Z/$a/live/leg$L.jsonl $Z/mem$L.txt "$a leg $L" $C <<'P' | tee -a $O/hz-legs.txt
import json,sys
J=[json.loads(l) for l in open(sys.argv[1]) if l.startswith('{')]; K=[j['K'] for j in J if 'K' in j]; R=[l.split() for l in open(sys.argv[2]) if len(l.split())==4 and l.split()[1]==sys.argv[4]]
S=[j for j in J if j.get('slots')]; last=S[-1]['slots'] if S else []
print(sys.argv[3],'cores',sys.argv[4],'ticks',(K[-1]-K[0]) if K else 0,'peakMB',max([int(v[3]) for v in R] or [0]),'after2min',max([int(v[2]) for v in R if float(v[0])>120] or [0]),'restored',' '.join('%s:%s'%(x[0],x[6]) for x in last),'end',' '.join('%s:%s:%s'%(x[0],x[2],x[1]) for x in last),'threw',max([j.get('threw',0) for j in J] or [0]))
P
cp $Z/$a/live/leg$L.jsonl $O/hz$a-leg$L.jsonl; done; cp $Z/mem$L.txt $O/hz-mem$L.txt; echo done > $O/hz-leg$L.done
