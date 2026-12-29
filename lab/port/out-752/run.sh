#!/bin/bash
# #752's field pairs (PREREG.md).  bash lab/port/out-752/run.sh F29|F30 LEG
cd /home/user/selection-is-clean. || exit 1; F=$1 L=$2; X=lab/port/out-752; O=$X/$F; H=/home/user/f752/$F; T=$H/live; mkdir -p $O $T $H/A $H/B; [ -e $O/leg$L.done ] && exit 0
if [ $L = 1 ] && [ ! -d $H/A/prof ]; then if [ $F = F29 ]; then for a in A B; do cp -a /home/user/f750/B/prof $H/$a/prof; done; cp -a $H/A/prof $H/xprof; PROFILE=$H/xprof PORT=8971 OUT=$H/S-L0 unshare -n python3 lab/port/own-net.py node lab/port/out-681/extract.js > $T/x0.log 2>&1; rm -rf $H/xprof; else mkdir -p $H/A/prof $H/B/prof; fi; fi
[ $((L%2)) = 1 ] && CA=0,1 CB=2,3 || CA=2,3 CB=0,1
for a in A B; do eval C=\$C$a; P=$H/$a
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=$X/x$a.html UNION=bits PORT=8971 PROFILE=$P/prof CHAIN=$P/x.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=${SECS:-1260} EVERY=60 OUT=$T/$a-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $T/$a-leg$L.log 2>&1 &
done; [ $L = 5 ] && { rm -f $O/mem.txt; bash lab/port/out-734/mem2.sh $O/mem.txt 1200 & }; wait
case $L in 3|5) for a in A B; do rm -rf $H/xprof; cp -a $H/$a/prof $H/xprof; PROFILE=$H/xprof PORT=8971 OUT=$H/$a-L$L unshare -n python3 lab/port/own-net.py node lab/port/out-681/extract.js > $T/x$a.log 2>&1; done; rm -rf $H/xprof;; esac
cp $T/?-leg$L.jsonl $T/?-leg$L.log $O/; echo done > $O/leg$L.done; for a in A B; do tail -1 $O/$a-leg$L.jsonl | cut -c1-300; done
