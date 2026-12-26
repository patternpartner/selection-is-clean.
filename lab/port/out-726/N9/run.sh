#!/bin/bash
# #825 (measuring session): #726's pair N9, both arms from N8's B at leg 8 (#824).  bash lab/port/out-726/N9/run.sh LEG  (#826: legs 9-16, B on x-C)
cd /home/user/selection-is-clean. || exit 1; L=$1; O=lab/port/out-726/N9 X=lab/port/out-726; EA=$X/x-A.html EB=$X/x-B.html; [ $1 -ge 9 ] && EB=$X/x-C.html; H=/home/user/n726; T=$H/live; mkdir -p $T $H/A $H/B; [ -e $O/leg$L.done ] && exit 0
[ $((L%2)) = 1 ] && CA=0,1 CB=2,3 || CA=2,3 CB=0,1
for a in A B; do eval C=\$C$a E=\$E$a; P=$H/$a
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=$E UNION=bits PORT=8971 PROFILE=$P/prof CHAIN=$P/x.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=${SECS:-1260} EVERY=60 OUT=$T/$a-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $T/$a-leg$L.log 2>&1 &
done; wait
for a in A B; do rm -rf /home/user/n726/xprof; cp -a $H/$a/prof $H/xprof; PROFILE=$H/xprof PORT=8971 OUT=$H/$a-L$L unshare -n python3 lab/port/own-net.py node lab/port/out-681/extract.js > $T/x$a.log 2>&1; done
node lab/port/out-714/read.js $H/[AB]-L$L-*.json | tee $O/asks-leg$L.txt
cp $T/?-leg$L.jsonl $T/?-leg$L.log $O/; echo done > $O/leg$L.done
