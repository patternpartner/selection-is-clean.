#!/bin/bash
# #678: A (today) and B (TASK_ZTENT 1) from ONE saved field (#677's M, 126 minutes old), both at once, two cores each, each in its own network
# namespace so both can use the port the field was saved on. bash lab/port/out-678/fleg.sh <leg>   [SECS=1260]
cd /home/user/selection-is-clean. || exit 1
L=$1; O=lab/port/out-678; [ -e $O/leg$L.done ] && { echo "leg $L done"; exit 0; }
uname -r > $O/leg$L.host; lscpu | grep -i "model name" >> $O/leg$L.host
for ARM in A B; do C=$([ $ARM = A ] && echo 0,1 || echo 2,3)
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=$O/x-$ARM.html UNION=bits PORT=8971 PROFILE=/home/user/f678-$ARM/prof CHAIN=$O/$ARM.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=${SECS:-1260} EVERY=60 OUT=$O/$ARM-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $O/$ARM-leg$L.log 2>&1 &
done; wait; echo done > $O/leg$L.done
