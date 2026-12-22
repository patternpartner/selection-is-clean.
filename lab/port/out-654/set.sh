#!/bin/bash
# #654 node design: phone world (TASK_NMAX 8, PUB 0 default) - which count-shipped mechanisms carry structured novelty (zLo)?
cd "$(dirname "$0")"; R=../../..
run(){ n=$1; shift; [ -f $n.done ] && return; env TASKS=1 TASK_NMAX=8 TICKS=${TICKS:-4000} "$@" timeout 1650 node $R/lab/port/digest.js > $n.txt 2>$n.err && touch $n.done; }
for s in ${SEEDS:-11 12 13}; do
  run base-s$s SEED=$s &
  run lrd0-s$s SEED=$s TASK_LOOPRD=0 &
  run loop0-s$s SEED=$s TASK_LOOP=0 &
  run step4-s$s SEED=$s TASK_STEPX=4 TASK_PAYS=1023 &
  wait
done
