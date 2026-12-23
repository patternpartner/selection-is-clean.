#!/bin/bash
# the registered set for one pair of saves: set.sh DIR SAVEX SAVEY LABEL   (nulls first, then both homes; four at once; skips finished runs)
D=$1; A=$2; B=$3; L=$4; O=lab/port/out-681; T=${TICKS:-1500}; export TASKS=1 TASK_N0=8 TASK_NMAX=8 MIND=20
for u in collective u0 u1; do for f in $A $B; do [ -f $D/$f-$u.germ ] || DUMP=$D/$f-$u.json node $O/contest.js; done; done
{ for s in 1 2; do for u in collective u0 u1; do echo "$L-null-$u-$s X=$D/$A-$u.json SWAPTAG=1 HOME=X SEED=$s"; done; done
  for s in 1 2; do for u in collective u0 u1; do for h in X Y; do echo "$L-c$h-$u-$s X=$D/$A-$u.json Y=$D/$B-$u.json HOME=$h SEED=$s"; done; done; done; } |
xargs -P ${NP:-4} -L 1 bash -c 'n=$0; f='$O'/$n.json; [ -s $f ] || taskset -c '${CPUS:-0-3}' env "$@" TICKS='$T' timeout 1200 node '$O'/contest.js > $f 2> $f.err; [ -s $f.err ] || rm -f $f.err'
