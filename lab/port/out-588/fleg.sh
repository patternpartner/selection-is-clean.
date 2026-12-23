#!/bin/bash
# #588: A (main + WPROBE) and B (+ TASK_ZTENT 1) from COPIES of #586's end state, both at once, two cores each, each in its own network
# namespace so both use the port the field was saved on (8971).   bash lab/port/out-588/fleg.sh <leg>   [SECS=1320]
cd /home/user/selection-is-clean. || exit 1
L=$1; O=lab/port/out-588; [ -e $O/leg$L.done ] && { echo "leg $L done"; exit 0; }
uname -r > $O/leg$L.host; lscpu | grep -i "model name" >> $O/leg$L.host; date -u +%FT%T >> $O/leg$L.host
for ARM in A B; do C=$([ $ARM = A ] && echo 0,1 || echo 2,3)
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=$O/x-$ARM.html UNION=bits PORT=8971 PROFILE=/home/user/p588-$ARM/prof CHAIN=$O/$ARM.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=${SECS:-1320} EVERY=60 OUT=$O/$ARM-leg$L.jsonl timeout 1700 node lab/port/field-rate.js > $O/$ARM-leg$L.log 2>&1 &
done; wait; echo done > $O/leg$L.done
