#!/bin/bash
# #675 phone design pair, ONE LEG for both arms at once: A (shipped) on cores 0,1, B (TASK_PAL: keeps listening to someone it has heard) on cores 2,3, each its own
# profile, chained (each launch reloads the field the last leg left). bash lab/port/out-675/fleg.sh <leg>
cd /home/user/selection-is-clean. || exit 1
L=$1; O=lab/port/out-675; [ -e $O/leg$L.done ] && { echo "leg $L done"; exit 0; }
uname -r > $O/leg$L.host; lscpu | grep -i "model name" >> $O/leg$L.host
for ARM in A B; do C=$([ $ARM = A ] && echo 0,1 || echo 2,3); PT=$([ $ARM = A ] && echo 8971 || echo 8972)
  taskset -c $C env ENGINE=$O/x-$ARM.html UNION=bits PORT=$PT PROFILE=/home/user/f675-$ARM/prof CHAIN=$O/$ARM.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=1260 EVERY=60 OUT=$O/$ARM-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $O/$ARM-leg$L.log 2>&1 &
done; wait; echo done > $O/leg$L.done
