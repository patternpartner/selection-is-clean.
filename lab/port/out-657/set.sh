#!/bin/bash
cd "$(dirname "$0")"; R=../../..
run(){ n=$1; shift; [ -f $n.done ] && return; env TASKS=1 TASK_N0=12 TASK_NMAX=12 TICKS=${TICKS:-4000} EVERY=500 "$@" timeout 1650 node $R/lab/port/digest.js > $n.txt 2>$n.err; touch $n.done; }
s=${SEED:-11}; run base-s$s SEED=$s & run r50-s$s SEED=$s TASK_ZREFUSE=50 & run r25-s$s SEED=$s TASK_ZREFUSE=25 & wait
