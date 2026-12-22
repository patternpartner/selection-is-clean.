#!/bin/bash
# #656 seeds 12-13, base against TASK_ZREFUSE 50 only (25 starved novelty on seed 11), four at once
cd "$(dirname "$0")"; R=../../..
run(){ n=$1; shift; [ -f $n.done ] && return; env TASKS=1 TASK_NMAX=8 TICKS=${TICKS:-10000} EVERY=1000 "$@" timeout 1650 node $R/lab/port/digest.js > $n.txt 2>$n.err; touch $n.done; }
run base-s12 SEED=12 & run r50-s12 SEED=12 TASK_ZREFUSE=50 & run base-s13 SEED=13 & run r50-s13 SEED=13 TASK_ZREFUSE=50 & wait
