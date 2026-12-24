#!/bin/bash
# #688: equal running time, a FRESH field. A = 8 x length (today), B = 176 steps for everyone. Birth price held in both. bash fleg.sh LEG, 1 to 8.
cd /home/user/selection-is-clean. || exit 1
L=$1; O=${O:-lab/port/out-688}; [ -e $O/leg$L.done ] && { echo "leg $L done"; exit 0; }
uname -r > $O/leg$L.host; lscpu | grep -i "model name" >> $O/leg$L.host
for ARM in A B; do C=$([ "$ARM${SWAP:-1}" = A1 ] || [ "$ARM${SWAP:-1}" = B0 ] && echo 2,3 || echo 0,1)
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=lab/port/out-688/x-$ARM.html UNION=bits PORT=8971 PROFILE=${F:-/home/user/f688-}$ARM/prof CHAIN=$O/$ARM.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=1260 EVERY=60 OUT=$O/$ARM-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $O/$ARM-leg$L.log 2>&1 &
done; wait; echo done > $O/leg$L.done
