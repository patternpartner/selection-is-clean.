#!/bin/bash
# set.sh DIR   X=hour one, Y=hour eight; 264 = equal steps, now = today's engine; skips finished
S=$1; O=lab/port/out-696; export TASKS=1 TASK_N0=8 TASK_NMAX=8 MIND=20 TICKS=251; E=f679-B; L=f687A-L6
{ for e in 264 now; do for u in collective u0 u1; do for s in 1 2; do for h in collective u0 u1; do [ $h = $u ] && { echo "$e-$u-homeX-$s $e X=$S/$E-$u.json Y=$S/$L-$u.json HOME=X SEED=$s"; echo "$e-$u-homeY-$s $e X=$S/$E-$u.json Y=$S/$L-$u.json HOME=Y SEED=$s"; } || echo "$e-$u-in_$h-$s $e X=$S/$E-$u.json Y=$S/$L-$u.json HOMEF=$S/$L-$h.json SEED=$s"; done; done; done; done; } | grep -E "${ONLY:-.}" |
xargs -P 4 -L 1 bash -c 'n=$0; e=$1; shift; f='$O'/$n.json; [ -s $f ] || INDEX=$([ $e = 264 ] && echo $PWD/lab/port/out-686/x-264.html || echo $PWD/engine.html) env "$@" timeout 400 node lab/port/out-681/contest.js > $f 2> $f.err; [ -s $f.err ] || rm -f $f.err'
