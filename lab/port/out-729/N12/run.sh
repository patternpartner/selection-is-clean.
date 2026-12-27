#!/bin/bash
# #830 (measuring session): #729's pair N12, both arms from N11's A at the end of leg 5.  bash lab/port/out-729/N12/run.sh LEG  (#831: legs 6-12 on y8-A/y8-B)
cd /home/user/selection-is-clean. || exit 1; L=$1; O=lab/port/out-729/N12 X=lab/port/out-729; EA=$X/x8-A.html EB=$X/x8-B.html; [ $1 -ge 6 ] && EA=$X/y8-A.html EB=$X/y8-B.html; H=/home/user/n729; T=$H/live; mkdir -p $T $H/A $H/B; [ -e $O/leg$L.done ] && exit 0
[ $((L%2)) = 1 ] && CA=0,1 CB=2,3 || CA=2,3 CB=0,1
for a in A B; do eval C=\$C$a E=\$E$a; P=$H/$a
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=$E UNION=bits PORT=8971 PROFILE=$P/prof CHAIN=$P/x.chain.json HASH='#long' DEVMEM=4 JANK=1 HIST=1 SECS=${SECS:-1260} EVERY=60 OUT=$T/$a-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $T/$a-leg$L.log 2>&1 &
  eval PID$a=$!
done
# renderer memory per arm, 1,200 s into the leg (largest renderer and the sum of the arm's chromium RSS, MB)
( sleep 1200; for a in A B; do eval p=\$PID$a; d=$p; q=$p; while [ -n "$q" ]; do q=$(for x in $q; do pgrep -P $x; done); d="$d $q"; done; ps -o rss=,args= -p $(echo $d | tr ' ' ,) 2>/dev/null | awk -v a=$a -v L=$L '/chrom/{s+=$1; if(/type=renderer/&&$1>m)m=$1} END{printf "%s leg %s renderer max %.0f MB, chromium sum %.0f MB\n",a,L,m/1024,s/1024}'; done >> $O/mem.txt ) &
wait
for a in A B; do rm -rf /home/user/n729/xprof; cp -a $H/$a/prof $H/xprof; PROFILE=$H/xprof PORT=8971 OUT=$H/$a-L$L unshare -n python3 lab/port/own-net.py node lab/port/out-681/extract.js > $T/x$a.log 2>&1; done
node lab/port/out-714/read.js $H/[AB]-L$L-*.json | tee $O/asks-leg$L.txt
cp $T/?-leg$L.jsonl $T/?-leg$L.log $O/; echo done > $O/leg$L.done
