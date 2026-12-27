#!/bin/bash
# #733 field pair F22, both arms from F21's B at leg 5.  bash lab/port/out-733/run22.sh LEG
cd /home/user/selection-is-clean. || exit 1; L=$1; X=lab/port/out-733; O=$X/F22; EA=$X/xA.html EB=$X/xB.html; H=/home/user/f733; T=$H/live; mkdir -p $T $H/A $H/B; [ -e $O/leg$L.done ] && exit 0
[ $((L%2)) = 1 ] && CA=0,1 CB=2,3 || CA=2,3 CB=0,1
for a in A B; do eval C=\$C$a E=\$E$a; P=$H/$a
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=$E UNION=bits PORT=8971 PROFILE=$P/prof CHAIN=$P/x.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=${SECS:-1260} EVERY=60 OUT=$T/$a-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $T/$a-leg$L.log 2>&1 &
done; wait
for a in A B; do rm -rf /home/user/f733/xprof; cp -a $H/$a/prof $H/xprof; PROFILE=$H/xprof PORT=8971 OUT=$H/$a-L$L unshare -n python3 lab/port/own-net.py node lab/port/out-681/extract.js > $T/x$a.log 2>&1; done
[ "$READ" = 1 ] || { cp $T/?-leg$L.jsonl $T/?-leg$L.log $O/; echo done > $O/leg$L.done; exit 0; }
ls $H/[AB]-L$L-*.json | OWN=0 REF=/home/user/f731/B-L5- xargs -P4 -n1 node --max-old-space-size=3500 lab/port/ask-read.js | sort > $O/read-leg$L.jsonl
cp $T/?-leg$L.jsonl $T/?-leg$L.log $O/; echo done > $O/leg$L.done
