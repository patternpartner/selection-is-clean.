#!/bin/bash
# #910 design from founders: FRESH=1 (bare circuits, one stock), six legs of 3,200 ticks, two seeds of draws, both arms.   bash fresh.sh
cd /home/user/selection-is-clean. || exit 1; export O=lab/port/out-910 D=/home/user/s910 TASKS=1 TASK_N0=8 TASK_NMAX=8 DEVMEM=2
one(){ e=$1; s=$2; T=f$e-s$s; W=$D/$T; mkdir -p $W $O/r; [ -s $O/r/$T.log ] && return; [ -s $W/L6-u0.json ] || FRESH=1 SEED=$s TASK_ASKEVEN=$e LEGS=6 TICKS=3200 BURST=45 OUT=$W/L node --max-old-space-size=3000 lab/port/ask-sim.js $O/x.html /home/user/h907/saves/L10-u0.json 2> $W/err
 for l in 1 2 3 4 5 6; do TASK_ASKKEEP=0 KEYS=$W/keys-$l.json LEGS=1 TICKS=0 RELOAD=0 OUT=$W/k- PATCH=lab/port/ask-kinds.js node --max-old-space-size=3000 lab/port/ask-sim.js $O/x.html $W/L$l-u0.json 2>/dev/null | grep '^{'; done > $W/log; grep -o '"kSizes":"[^"]*"\|"kEff":[0-9.]*\|[0-9.]* ms a tick' $W/err | paste -sd' ' > $O/r/$T.err; mv $W/log $O/r/$T.log; }; export -f one
for s in 1 2; do for e in 0 1; do echo "$e $s"; done; done | taskset -c 2,3 xargs -P2 -L1 bash -c 'one $0 $1'
