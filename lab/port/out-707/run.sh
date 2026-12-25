#!/bin/bash
# #707's field pair.  bash lab/port/out-707/run.sh LEG   (A: 0.008 a rewrite, B: 0.0008; both from #703 F5's arm A after leg 10; cores swap each leg)
cd /home/user/selection-is-clean. || exit 1; L=$1; O=lab/port/out-707; H=/home/user/f707; T=$H/live; mkdir -p $T; [ -e $O/leg$L.done ] && exit 0
for a in A B; do mkdir -p $H/$a; [ -e $H/$a/prof ] || cp -a /home/user/f703-A/prof $H/$a/prof; done
[ $((L%2)) = 1 ] && CA=0,1 CB=2,3 || CA=2,3 CB=0,1; EA=lab/port/out-702/x-A.html EB=$O/x-B.html
for a in A B; do eval E=\$E$a C=\$C$a; P=$H/$a
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=$E UNION=bits PORT=8971 PROFILE=$P/prof CHAIN=$P/x.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=1260 EVERY=60 OUT=$T/$a-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $T/$a-leg$L.log 2>&1 &
done; wait
for a in A B; do rm -rf /home/user/f707/xprof; cp -a $H/$a/prof $H/xprof; PROFILE=$H/xprof PORT=8971 OUT=$H/$a-L$L unshare -n python3 lab/port/own-net.py node lab/port/out-681/extract.js > $T/x$a.log 2>&1; done
node lab/port/out-701/asks-read.js $H/[AB]-L$L-*.json | tee $O/asks-leg$L.txt
cp $T/?-leg$L.jsonl $T/?-leg$L.log $O/; echo done > $O/leg$L.done
