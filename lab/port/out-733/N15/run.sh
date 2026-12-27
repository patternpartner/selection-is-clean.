#!/bin/bash
# #835 (measuring session): #733 second experiment, pair N15, both arms from N14 arm A as stopped.  bash lab/port/out-733/N15/run.sh LEG
cd /home/user/selection-is-clean. || exit 1; L=$1; O=lab/port/out-733/N15 X=lab/port/out-733; EA=$X/xA.html EB=$X/xD.html; H=/home/user/n735; T=$H/live; mkdir -p $T $H/A $H/B; [ -e $O/leg$L.done ] && exit 0
[ $((L%2)) = 1 ] && CA=0,1 CB=2,3 || CA=2,3 CB=0,1
for a in A B; do eval C=\$C$a E=\$E$a; P=$H/$a
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=$E UNION=bits PORT=8971 PROFILE=$P/prof CHAIN=$P/x.chain.json HASH='#long' DEVMEM=4 JANK=1 HIST=1 SECS=${SECS:-1260} EVERY=60 OUT=$T/$a-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $T/$a-leg$L.log 2>&1 &
  eval PID$a=$!
done
# renderer memory per arm, 1,200 s into the leg (largest renderer and the sum of the arm's chromium RSS, MB)
( sleep 1200; for a in A B; do eval p=\$PID$a; d=$p; q=$p; while [ -n "$q" ]; do q=$(for x in $q; do pgrep -P $x; done); d="$d $q"; done; ps -o rss=,args= -p $(echo $d | tr ' ' ,) 2>/dev/null | awk -v a=$a -v L=$L '/chrom/{s+=$1; if(/type=renderer/&&$1>m)m=$1} END{printf "%s leg %s renderer max %.0f MB, chromium sum %.0f MB\n",a,L,m/1024,s/1024}'; done >> $O/mem20.txt ) &
[ "$L" = 5 ] && { : > $O/mem.txt; bash $X/mem.sh $O/mem.txt 21 & }; [ "$L" = 12 ] && { : > $O/mem12.txt; bash $X/mem.sh $O/mem12.txt 21 & }
wait $PIDA $PIDB; sleep 5
for a in A B; do rm -rf /home/user/n735/xprof; cp -a $H/$a/prof $H/xprof; PROFILE=$H/xprof PORT=8971 OUT=$H/$a-L$L unshare -n python3 lab/port/own-net.py node lab/port/out-681/extract.js > $T/x$a.log 2>&1; done
node lab/port/out-714/read.js $H/[AB]-L$L-*.json | tee $O/asks-leg$L.txt
cp $T/?-leg$L.jsonl $T/?-leg$L.log $O/; echo done > $O/leg$L.done
