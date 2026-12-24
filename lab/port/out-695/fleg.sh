#!/bin/bash
# #695: lives shortened in a world already an hour old. A = today, B = lives a fifth as long, both from copies of ONE saved field of today's world. Birth price held. bash fleg.sh LEG, 1 to 6. O=results folder, F=prefix of the profile dirs (F+A/prof, F+B/prof).
cd /home/user/selection-is-clean. || exit 1
L=$1; O=${O:-lab/port/out-695}; [ -e $O/leg$L.done ] && { echo "leg $L done"; exit 0; }
mkdir -p $O ${F:-/home/user/f695-}A ${F:-/home/user/f695-}B; uname -r > $O/leg$L.host; lscpu | grep -i "model name" >> $O/leg$L.host
for ARM in A B; do C=$([ "$ARM${SWAP:-1}" = A1 ] || [ "$ARM${SWAP:-1}" = B0 ] && echo 2,3 || echo 0,1)
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=lab/port/out-695/x-$ARM.html UNION=bits PORT=8971 PROFILE=${F:-/home/user/f695-}$ARM/prof CHAIN=$O/$ARM.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=1260 EVERY=60 OUT=$O/$ARM-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $O/$ARM-leg$L.log 2>&1 &
done; wait; echo done > $O/leg$L.done
