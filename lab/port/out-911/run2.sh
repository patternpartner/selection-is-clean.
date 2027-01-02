#!/bin/bash
# #911, the second registration: legs 24 and 60.   bash lab/port/out-911/run2.sh [CORES] [JOBS]
cd /home/user/selection-is-clean. || exit 1; export O=lab/port/out-911 D=/home/user/s911 TASKS=1 TASK_N0=8 TASK_NMAX=8 DEVMEM=4; mkdir -p $D
printf '24 u0\n60 u0\n24 u1\n60 u1\n24 collective\n60 collective\n' | taskset -c ${1:-0-3} xargs -P${2:-2} -L1 bash -c 'L=$0; u=$1; [ -s $O/L$L-$u.txt ] || { LEGS=1 TICKS=6120 RELOAD=0 BURST=45 OUT=$D/o$L- PATCH=$O/tags.js node --max-old-space-size=5000 lab/port/ask-sim.js lab/port/out-797/x797.html /home/user/h797/saves/L$L-$u.json > $D/$L$u.log 2> $D/$L$u.err; grep "^TAG" $D/$L$u.err > $O/L$L-$u.txt; rm -f $D/o$L-1-$u.json; echo $L $u $(date -u +%T); }'
