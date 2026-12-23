#!/bin/bash
# #679: the decision set for TASK_ZTENT, a FRESH phone field pair. A = today, B = ZTENT 1, both with the word and building counters on.
# Both at once; #679's cores are swapped against #678 (A on 2,3; B on 0,1). bash lab/port/out-679/fleg.sh <leg>   [SWAP=0 for A on 0,1]
cd /home/user/selection-is-clean. || exit 1
L=$1; O=lab/port/out-679; [ -e $O/leg$L.done ] && { echo "leg $L done"; exit 0; }
uname -r > $O/leg$L.host; lscpu | grep -i "model name" >> $O/leg$L.host
for ARM in A B; do C=$([ "$ARM${SWAP:-1}" = A1 ] || [ "$ARM${SWAP:-1}" = B0 ] && echo 2,3 || echo 0,1)
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=$O/x-$ARM.html UNION=bits PORT=8971 PROFILE=/home/user/f679-$ARM/prof CHAIN=$O/$ARM.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=1260 EVERY=60 OUT=$O/$ARM-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $O/$ARM-leg$L.log 2>&1 &
done; wait; echo done > $O/leg$L.done
