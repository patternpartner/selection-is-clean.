#!/bin/bash
# #701: a world that asks. A = today with inherited circuits drifting unpaid (its world is byte-identical to today), B = births ranked by income x exp(.03 x the levels a creature does). Copies of ONE field of today (189 minutes). bash fleg.sh LEG.
cd /home/user/selection-is-clean. || exit 1
L=$1; O=${O:-lab/port/out-701}; [ -e $O/leg$L.done ] && { echo "leg $L done"; exit 0; }
mkdir -p $O ${F:-/home/user/f701-}A ${F:-/home/user/f701-}B; uname -r > $O/leg$L.host; lscpu | grep -i "model name" >> $O/leg$L.host
for ARM in A B; do C=$([ "$ARM${SWAP:-1}" = A1 ] || [ "$ARM${SWAP:-1}" = B0 ] && echo 2,3 || echo 0,1)
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=lab/port/out-701/x-$ARM.html UNION=bits PORT=8971 PROFILE=${F:-/home/user/f701-}$ARM/prof CHAIN=$O/$ARM.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=1260 EVERY=60 OUT=$O/$ARM-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $O/$ARM-leg$L.log 2>&1 &
done; wait; echo done > $O/leg$L.done
