#!/bin/bash
# #704's checks.  bash run.sh speed N   (shipped engine against x-draw.html, both from copies of #703 F5's arm A after leg 10, one leg; cores swap with N)
#                 bash run.sh drift LEG  (two drift fields from founders: a random asker's circuit; legs 1-3)
cd /home/user/selection-is-clean. || exit 1; W=$1 L=$2; O=lab/port/out-704; H=/home/user/f704; T=$H/live; mkdir -p $T; [ -e $O/$W$L.done ] && exit 0
if [ $W = speed ]; then E1=engine.html E2=$O/x-ship.html; for a in 1 2; do mkdir -p $H/s$L-$a; [ -e $H/s$L-$a/prof ] || cp -a /home/user/f703-A/prof $H/s$L-$a/prof; done; P1=$H/s$L-1 P2=$H/s$L-2
else E1=$O/x-drift.html E2=$O/x-drift.html P1=$H/d1 P2=$H/d2; mkdir -p $P1 $P2; fi
[ $((L%2)) = 1 ] && C1=0,1 C2=2,3 || C1=2,3 C2=0,1
for a in 1 2; do eval E=\$E$a P=\$P$a C=\$C$a
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=$E UNION=bits PORT=8971 PROFILE=$P/prof CHAIN=$P/x.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=1260 EVERY=60 OUT=$T/$W$L-$a.jsonl timeout 1600 node lab/port/field-rate.js > $T/$W$L-$a.log 2>&1 &
done; wait
if [ $W = drift ]; then for a in 1 2; do rm -rf /home/user/f704/xprof; cp -a $H/d$a/prof $H/xprof; PROFILE=$H/xprof PORT=8971 OUT=$H/d$a-L$L unshare -n python3 lab/port/own-net.py node lab/port/out-681/extract.js > $T/x$a.log 2>&1; done; node lab/port/out-701/asks-read.js $H/d?-L$L-*.json | tee $O/asks-drift$L.txt; fi
cp $T/$W$L-*.jsonl $T/$W$L-*.log $O/; echo done > $O/$W$L.done
