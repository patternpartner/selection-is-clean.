#!/bin/bash
# clus.sh DIR FIELD : strangers together against scattered, 17 and 100
D=$1; F=$2; O=lab/port/out-685; export TASKS=1 TASK_N0=8 TASK_NMAX=8 MIND=20
{ for n in 100 17; do for p in "collective u0" "u0 u1" "u1 collective"; do set -- $p; for s in 1 2; do for c in "" 1; do [ $n = 17 ] && [ -z "$c" ] && continue; echo "${c:+c}s$n-$2-into-$1-$s X=$D/$F-$1.json Y=$D/$F-$2.json SEED=$s RARE=$n CLUSTER=$c"; done; done; done; done; } |
xargs -P 4 -L 1 bash -c 'n=$0; f='$O'/$n.json; [ -s $f ] || env "$@" HOME=X TICKS=251 timeout 900 node lab/port/out-681/contest.js > $f 2> $f.err; [ -s $f.err ] || rm -f $f.err'
