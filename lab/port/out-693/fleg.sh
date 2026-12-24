#!/bin/bash
# #693: short lives, a FRESH field. A = today, B = lives a fifth as long. Birth price held in both. bash fleg.sh LEG, 1 to 6. O=folder for results, F=prefix of the profile dirs (F+A/prof, F+B/prof; empty to start).
cd /home/user/selection-is-clean. || exit 1
L=$1; O=${O:-lab/port/out-693}; [ -e $O/leg$L.done ] && { echo "leg $L done"; exit 0; }
mkdir -p $O ${F:-/home/user/f693-}A ${F:-/home/user/f693-}B; uname -r > $O/leg$L.host; lscpu | grep -i "model name" >> $O/leg$L.host
for ARM in A B; do C=$([ "$ARM${SWAP:-1}" = A1 ] || [ "$ARM${SWAP:-1}" = B0 ] && echo 2,3 || echo 0,1)
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=lab/port/out-693/x-$ARM.html UNION=bits PORT=8971 PROFILE=${F:-/home/user/f693-}$ARM/prof CHAIN=$O/$ARM.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=1260 EVERY=60 OUT=$O/$ARM-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $O/$ARM-leg$L.log 2>&1 &
done; wait; echo done > $O/leg$L.done
