#!/bin/bash
# #812 (measuring session): #713 pair N, arms O (x-O: x-B with TASK_ASKONE 1) and B (x-B), fresh fields.  bash lab/port/out-713/N/run.sh LEG
cd /home/user/selection-is-clean. || exit 1; L=$1; O=lab/port/out-713/N; H=/home/user/n713; T=$H/live; mkdir -p $T $H/O $H/B; [ -e $O/leg$L.done ] && exit 0
[ $((L%2)) = 1 ] && CO=0,1 CB=2,3 || CO=2,3 CB=0,1
for a in O B; do eval C=\$C$a; P=$H/$a
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=$([ $a = O ] && echo lab/port/out-713/N/x-O.html || echo lab/port/out-713/x-B.html) UNION=bits PORT=8971 PROFILE=$P/prof CHAIN=$P/x.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=${SECS:-1260} EVERY=60 OUT=$T/$a-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $T/$a-leg$L.log 2>&1 &
done; wait
for a in O B; do rm -rf $H/xprof; cp -a $H/$a/prof $H/xprof; PROFILE=$H/xprof PORT=8971 OUT=$H/$a-L$L unshare -n python3 lab/port/own-net.py node lab/port/out-681/extract.js > $T/x$a.log 2>&1; done
node lab/port/out-710/read.js $H/[OB]-L$L-*.json | tee $O/asks-leg$L.txt
cp $T/?-leg$L.jsonl $T/?-leg$L.log $O/; echo done > $O/leg$L.done
