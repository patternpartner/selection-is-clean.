#!/bin/bash
# #745 field pair F26 (PREREG-field.md, second registration), both arms from F24 B at leg 5.  bash lab/port/out-745/run26.sh LEG
cd /home/user/selection-is-clean. || exit 1; L=$1; X=lab/port/out-745; O=$X/F26; EA=$X/xA.html EB=$X/xC.html; H=/home/user/f748; T=$H/live; mkdir -p $T $H/A $H/B; [ -e $O/leg$L.done ] && exit 0
[ $((L%2)) = 1 ] && CA=0,1 CB=2,3 || CA=2,3 CB=0,1
for a in A B; do eval C=\$C$a E=\$E$a; P=$H/$a
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=$E UNION=bits PORT=8971 PROFILE=$P/prof CHAIN=$P/x.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=${SECS:-1260} EVERY=60 OUT=$T/$a-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $T/$a-leg$L.log 2>&1 &
done; [ $L = 5 ] && { rm -f $O/mem.txt; bash lab/port/out-734/mem2.sh $O/mem.txt 1200 & }; wait
for a in A B; do rm -rf $H/xprof; cp -a $H/$a/prof $H/xprof; PROFILE=$H/xprof PORT=8971 OUT=$H/$a-L$L unshare -n python3 lab/port/own-net.py node lab/port/out-681/extract.js > $T/x$a.log 2>&1; done
cp $T/?-leg$L.jsonl $T/?-leg$L.log $O/; echo done > $O/leg$L.done
