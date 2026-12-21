#!/bin/bash
# #655 design (node): a fresh desktop-default world (TASK_NMAX 12) on structured novelty, PUB 2 (shipped) against PUB 0, while it opens
cd "$(dirname "$0")"; R=../../..
run(){ n=$1; shift; [ -f $n.done ] && return; env TASKS=1 TICKS=${TICKS:-5000} EVERY=500 "$@" timeout 1650 node $R/lab/port/digest.js > $n.txt 2>$n.err && touch $n.done; }
for s in ${SEEDS:-11 12 13}; do run base-s$s SEED=$s & run pub0-s$s SEED=$s TASK_PUB=0 & done; wait
