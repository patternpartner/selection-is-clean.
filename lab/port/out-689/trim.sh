#!/bin/bash
S=$1; O=lab/port/out-689; export TASKS=1 TASK_N0=8 TASK_NMAX=8 MIND=20
{ for s in 2 3 4; do for f in f679-B f687A-L6 f680-A f683A-L6; do for u in u0 u1 collective; do echo "trim-$f-$u-$s X=$S/$f-$u.json SEED=$s FROM=$O/$f-$u-$s.json"; done; done; done; } |
xargs -P 4 -L 1 bash -c 'n=$0; f='$O'/$n.json; [ -s $f ] || env "$@" timeout 600 node '$O'/trim.js > $f 2> $f.err; [ -s $f.err ] || rm -f $f.err'
