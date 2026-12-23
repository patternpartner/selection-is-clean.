#!/bin/bash
S=$1; O=lab/port/out-682; export TASKS=1 TASK_N0=8 TASK_NMAX=8 MIND=20
{ for s in 1 2 3 4 5 6; do for f in f679-B f680-A f681-L6 f681-L9; do echo "$f-u1-$s X=$S/$f-u1.json SEED=$s"; done; done; for s in 1 2 3; do for u in collective u0; do echo "f681-L9-$u-$s X=$S/f681-L9-$u.json SEED=$s"; done; done; } |
xargs -P 4 -L 1 bash -c 'n=$0; f='$O'/$n.json; [ -s $f ] || env "$@" timeout 500 node '$O'/mutants.js > $f 2> $f.err; [ -s $f.err ] || rm -f $f.err'
