#!/bin/bash
# set.sh DIR PREFIX
S=$1; L=$2; O=lab/port/out-698; export TASKS=1 TASK_N0=8 TASK_NMAX=8 MIND=20 TICKS=250 PAIRS=10 C=10
for s in ${SEEDS:-1 2}; do for u in collective u0 u1; do echo "$L-$u-$s X=$S/$L-$u.json SEED=$s"; done; done | xargs -P 4 -L 1 bash -c 'n=$0; f='$O'/$n.json; [ -s $f ] || env "$@" timeout 400 node lab/port/out-698/cross.js > $f 2> $f.err; [ -s $f.err ] || rm -f "${f:?}.err"'
