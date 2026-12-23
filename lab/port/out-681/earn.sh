#!/bin/bash
# income per creature-tick, later over earlier, first 250 ticks of a contest: earn.sh DIR SAVEX SAVEY LABEL   (nulls too; skips finished runs)
D=$1; A=$2; B=$3; L=$4; O=lab/port/out-681; export TASKS=1 TASK_N0=8 TASK_NMAX=8 MIND=20
for u in collective u0 u1; do for f in $A $B; do [ -f $D/$f-$u.germ ] || DUMP=$D/$f-$u.json node $O/contest.js; done; done
{ for u in collective u0 u1; do echo "$L-enull-$u-1 X=$D/$A-$u.json SWAPTAG=1 HOME=X SEED=1"; for h in X Y; do for s in 1 2; do echo "$L-e$h-$u-$s X=$D/$A-$u.json Y=$D/$B-$u.json HOME=$h SEED=$s"; done; done; done; } |
xargs -P ${NP:-4} -L 1 bash -c 'n=$0; f='$O'/$n.json; [ -s $f ] || taskset -c '${CPUS:-0-3}' env "$@" TICKS=251 timeout 900 node '$O'/contest.js > $f 2> $f.err; [ -s $f.err ] || rm -f $f.err'
