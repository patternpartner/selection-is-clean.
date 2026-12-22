#!/bin/bash
# #656 node: phone world (TASK_NMAX 8, PUB 0), base against TASK_ZREFUSE 50 and 25, per-window zLo/zN on stderr (EVERY 1000)
cd "$(dirname "$0")"; R=../../..
run(){ n=$1; shift; [ -f $n.done ] && return; env TASKS=1 TASK_NMAX=8 TICKS=${TICKS:-10000} EVERY=1000 "$@" timeout 1650 node $R/lab/port/digest.js > $n.txt 2>$n.err; touch $n.done; }
for s in ${SEEDS:-11}; do run base-s$s SEED=$s & run r50-s$s SEED=$s TASK_ZREFUSE=50 & run r25-s$s SEED=$s TASK_ZREFUSE=25 & wait; done
