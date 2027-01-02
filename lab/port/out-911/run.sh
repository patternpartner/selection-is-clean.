#!/bin/bash
# #911 (PREREG.md)   bash lab/port/out-911/run.sh [CORES] [JOBS]
cd /home/user/selection-is-clean. || exit 1; export O=lab/port/out-911 D=/home/user/s911 TASKS=1 TASK_N0=8 TASK_NMAX=8 DEVMEM=4; mkdir -p $D
printf 'u0\nu1\ncollective\n' | taskset -c ${1:-0-3} xargs -P${2:-2} -I{} bash -c '[ -s $O/{}.txt ] || { LEGS=1 TICKS=6120 RELOAD=0 BURST=45 OUT=$D/o- PATCH=$O/tags.js node --max-old-space-size=5000 lab/port/ask-sim.js lab/port/out-797/x797.html /home/user/h797/saves/L44-{}.json > $D/{}.log 2> $D/{}.err; grep "^TAG" $D/{}.err > $O/{}.txt; echo {} $(date -u +%T); }'
python3 $O/read.py $O/u0.txt $O/u1.txt $O/collective.txt
