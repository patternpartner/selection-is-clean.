#!/bin/bash
# #766 page pair (PREREG.md).  bash lab/port/out-766/run.sh LEG SECS
cd /home/user/selection-is-clean. || exit 1; L=$1; X=lab/port/out-766; H=${HD:-/home/user/f766b}
[ $((L%2)) = 1 ] && CA=0,1 CB=2,3 || CA=2,3 CB=0,1
for a in A B; do eval C=\$C$a; x=xA; [ $a = B ] && x=xL
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=$X/$x.html UNION=bits PORT=8971 PROFILE=$H/$a/prof HASH='#long' DEVMEM=4 JANK=1 SECS=$2 EVERY=60 OUT=$X/$a-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $H/$a-leg$L.log 2>&1 &
done; bash lab/port/out-734/mem2.sh $X/mem$L.txt $2 & wait; echo done > $X/leg$L.done
