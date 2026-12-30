#!/bin/bash
# #764 check, a few looks apart: ask-sim continues G's L16 (circuits alone, the engine's own code) for TICKS ticks, then run.sh counts, for asks mastered in the continuation and on no L16 list, how many of L16's living already put each out.  bash near.sh UNIVERSE [TICKS]
cd /home/user/selection-is-clean. || exit 1; u=$1; K=${2:-60}; E=lab/port/out-752/x756.html; T=/tmp/claude-0/s/960616844022/scratchpad; export TASKS=1 TASK_N0=8 TASK_NMAX=8
[ -s $T/near-$u-1-L16-$u.json ] || LEGS=1 TICKS=$K RELOAD=0 OUT=$T/near-$u- node --max-old-space-size=5000 lab/port/ask-sim.js $E /home/user/n753/saves/L16-$u.json 2> lab/port/out-752/c764/near-$u.err >/dev/null
ls $T/near-$u-* ; cp $T/near-$u-1-L16-$u.json $T/N16p-$u.json && bash lab/port/out-752/c764/run.sh /home/user/n753/saves/L16-$u.json $T/N16p-$u.json
