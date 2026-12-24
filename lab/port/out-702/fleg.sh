#!/bin/bash
# #702: circuits from a skilled parent (A: today's world byte for byte, circuits growing beside it), and B: the same with a creature's own skills as raw material (INPUT). Copies of one field. bash fleg.sh LEG
cd /home/user/selection-is-clean. || exit 1
L=$1; O=${O:-lab/port/out-702}; [ -e $O/leg$L.done ] && { echo "leg $L done"; exit 0; }
T=${F:-/home/user/f702-}live; mkdir -p $T $O ${F:-/home/user/f702-}A ${F:-/home/user/f702-}B; uname -r > $T/leg$L.host; lscpu | grep -i "model name" >> $T/leg$L.host
for ARM in A B; do C=$([ "$ARM${SWAP:-1}" = A1 ] || [ "$ARM${SWAP:-1}" = B0 ] && echo 2,3 || echo 0,1)
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=lab/port/out-702/x-$ARM.html UNION=bits PORT=8971 PROFILE=${F:-/home/user/f702-}$ARM/prof CHAIN=$O/$ARM.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=1260 EVERY=60 OUT=$T/$ARM-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $T/$ARM-leg$L.log 2>&1 &
done; wait; cp $T/*-leg$L.jsonl $T/*-leg$L.log $T/leg$L.host $O/; echo done > $O/leg$L.done
