#!/bin/bash
# set.sh DIR   three homes, mix and both alone, three seeds
S=$1; O=lab/port/out-697; export TASKS=1 TASK_N0=8 TASK_NMAX=8 MIND=20 TICKS=251; L=f687A-L6
{ for t in "collective u0 u1" "collective u1 u0" "u0 u1 collective"; do set -- $t; for s in ${SEEDS:-1 2 3}; do H=HOMEF=$S/$L-$3.json; echo "$3-mix-$1+$2-$s X=$S/$L-$1.json Y=$S/$L-$2.json $H SEED=$s"; for k in $1 $2; do echo "$3-alone-$k-$s X=$S/$L-$k.json Y=$S/$L-$k.json SWAPTAG=1 $H SEED=$s"; done; done; done; } |
xargs -P 4 -L 1 bash -c 'n=$0; f='$O'/$n.json; [ -s $f ] || env "$@" timeout 400 node lab/port/out-681/contest.js > $f 2> $f.err; [ -s $f.err ] || rm -f "${f:?}.err"'
