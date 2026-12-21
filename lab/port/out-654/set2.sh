#!/bin/bash
# #654 second screen: more count-shipped mechanisms, re-read on zLo in the phone world (TASK_NMAX 8, PUB 0 default)
cd "$(dirname "$0")"; R=../../..
run(){ n=$1; shift; [ -f $n.done ] && return; env TASKS=1 TASK_NMAX=8 TICKS=${TICKS:-4000} "$@" timeout 1650 node $R/lab/port/digest.js > $n.txt 2>$n.err && touch $n.done; }
for s in ${SEEDS:-11 12 13}; do
  run gnew0-s$s SEED=$s TASK_GNEW=0 &
  run keep0-s$s SEED=$s TASK_KEEPREG=0 &
  run ground0-s$s SEED=$s TASK_GROUND=0 &
  run rb0-s$s SEED=$s TASK_RBFULL=0 &
  wait
done
