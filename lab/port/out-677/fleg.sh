#!/bin/bash
# #677 where the phone world's depth goes as it ages: today's world with the heard-words counter on. F = a fresh field, legs 1-3; M = #676's arm A
# carried on from 63 minutes (its legs 4-6). Both at once, two cores each. bash lab/port/out-677/fleg.sh <leg>
cd /home/user/selection-is-clean. || exit 1
L=$1; O=lab/port/out-677; [ -e $O/leg$L.done ] && { echo "leg $L done"; exit 0; }
uname -r > $O/leg$L.host; lscpu | grep -i "model name" >> $O/leg$L.host
for ARM in F M; do C=$([ $ARM = F ] && echo 0,1 || echo 2,3); PT=$([ $ARM = F ] && echo 8972 || echo 8971)
  taskset -c $C env ENGINE=$O/x-w.html UNION=bits PORT=$PT PROFILE=/home/user/f677-$ARM/prof CHAIN=$O/$ARM.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=1260 EVERY=60 OUT=$O/$ARM-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $O/$ARM-leg$L.log 2>&1 &
done; wait; echo done > $O/leg$L.done
