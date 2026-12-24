#!/bin/bash
# #692: pay's peak under short lives. B = #691's B (peak at a quarter of noise), C = the same with the peak at an eighth. F=prefix of the two profile dirs (F-B/prof, F-C/prof), copies of one save.
cd /home/user/selection-is-clean. || exit 1
L=$1; O=lab/port/out-692; [ -e $O/leg$L.done ] && { echo "leg $L done"; exit 0; }
uname -r > $O/leg$L.host; lscpu | grep -i "model name" >> $O/leg$L.host
for ARM in B C; do C=$([ "$ARM${SWAP:-1}" = B1 ] || [ "$ARM${SWAP:-1}" = C0 ] && echo 2,3 || echo 0,1)
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=$O/x-$ARM.html UNION=bits PORT=8971 PROFILE=${F:?profiles}-$ARM/prof CHAIN=$O/$ARM.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=1260 EVERY=60 OUT=$O/$ARM-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $O/$ARM-leg$L.log 2>&1 &
done; wait; echo done > $O/leg$L.done
