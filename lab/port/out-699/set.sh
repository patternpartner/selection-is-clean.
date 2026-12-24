#!/bin/bash
# set.sh DIR
S=$1; O=lab/port/out-699; export TASKS=1 TASK_N0=8 TASK_NMAX=8 MIND=20 TICKS=251 INDEX=$PWD/lab/port/out-686/x-264.html SWAPTAG=1
for s in ${SEEDS:-1 2}; do for u in collective u0 u1; do for w in f679-B f687A-L6; do for p in f679-B f687A-L6; do echo "$u-w$w-c$p-$s X=$S/$p-$u.json Y=$S/$p-$u.json HOMEF=$S/$w-$u.json SEED=$s"; done; done; done; done |
xargs -P 4 -L 1 bash -c 'n=$0; f='$O'/$n.json; [ -s $f ] || env "$@" timeout 400 node lab/port/out-681/contest.js > $f 2> $f.err; [ -s $f.err ] || rm -f "${f:?}.err"'
