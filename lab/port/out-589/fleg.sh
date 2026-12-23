#!/bin/bash
# #589 = #679's pair 3 (measuring session): a FRESH phone field pair, A = out-679/x-A.html, B = out-679/x-B.html (copied unchanged into
# out-589), both at once, SWAP=0: A on 0,1 and B on 2,3 (the engine session's pair 2 has A on 2,3). Each arm in its own network namespace on
# port 8971, its own fresh profile.   bash lab/port/out-589/fleg.sh <leg>
cd /home/user/selection-is-clean. || exit 1
L=$1; O=lab/port/out-589; [ -e $O/leg$L.done ] && { echo "leg $L done"; exit 0; }
uname -r > $O/leg$L.host; lscpu | grep -i "model name" >> $O/leg$L.host; date -u +%FT%T >> $O/leg$L.host; sha1sum $O/x-A.html $O/x-B.html >> $O/leg$L.host
for ARM in A B; do C=$([ $ARM = A ] && echo 0,1 || echo 2,3)
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=$O/x-$ARM.html UNION=bits PORT=8971 PROFILE=/home/user/f589-$ARM/prof CHAIN=$O/$ARM.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=1260 EVERY=60 OUT=$O/$ARM-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $O/$ARM-leg$L.log 2>&1 &
done; wait; echo done > $O/leg$L.done
