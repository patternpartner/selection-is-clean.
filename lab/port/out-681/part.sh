#!/bin/bash
# what carries the win: programs alone, or everything but the programs. part.sh DIR SAVEX SAVEY LABEL
D=$1; A=$2; B=$3; L=$4; O=lab/port/out-681; export TASKS=1 TASK_N0=8 TASK_NMAX=8 MIND=20
for p in prog body; do for u in collective u0 u1; do echo "$L-$p-$u PART=$p X=$D/$A-$u.json Y=$D/$B-$u.json HOME=X SEED=3"; done; done |
xargs -P 2 -L 1 bash -c 'n=$0; f='$O'/$n.json; [ -s $f ] || taskset -c 2,3 env "$@" TICKS='${TICKS:-750}' timeout 1200 node '$O'/contest.js > $f 2> $f.err; [ -s $f.err ] || rm -f $f.err'
