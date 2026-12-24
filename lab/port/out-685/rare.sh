#!/bin/bash
# #685: can a stranger from another universe of the same age spread when it starts RARE? rare.sh DIR FIELD LABEL [TICKS]
D=$1; F=$2; L=$3; T=${4:-1500}; O=lab/port/out-685; export TASKS=1 TASK_N0=8 TASK_NMAX=8 MIND=20 RARE=${RARE-17}
{ for h in collective u0 u1; do for g in collective u0 u1; do for s in 1 2; do if [ $h = $g ]; then echo "$L-null-$h-$s X=$D/$F-$h.json SWAPTAG=1 SEED=$s"; else echo "$L-$g-into-$h-$s X=$D/$F-$h.json Y=$D/$F-$g.json SEED=$s"; fi; done; done; done; } |
xargs -P ${NP:-4} -L 1 bash -c 'n=$0; f='$O'/$n.json; [ -s $f ] || taskset -c '${CPUS:-0-3}' env "$@" HOME=X TICKS='$T' timeout 900 node lab/port/out-681/contest.js > $f 2> $f.err; [ -s $f.err ] || rm -f $f.err'
