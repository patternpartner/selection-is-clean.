#!/bin/bash
# set.sh DIR : skips finished runs
S=$1; O=lab/port/out-689; export TASKS=1 TASK_N0=8 TASK_NMAX=8 MIND=20; SAVES=${SAVES:-"f679-B f687A-L6 f680-A f683A-L6 f681-L9 f681-L6 f683A-L3"}
{ for s in ${SEEDS:-2 3 4}; do for f in $SAVES; do for u in u0 u1 collective; do echo "$f-$u-$s X=$S/$f-$u.json SEED=$s"; done; done; done; } |
xargs -P ${NP:-4} -L 1 bash -c 'n=$0; f='$O'/$n.json; [ -s $f ] || env "$@" timeout 600 node '$O'/knock.js > $f 2> $f.err; [ -s $f.err ] || rm -f $f.err'
