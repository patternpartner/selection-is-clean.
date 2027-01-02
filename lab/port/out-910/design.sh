#!/bin/bash
# #910 design: circuits alone at the phone's settings from #907's leg 10. arm A today, B asks built from every kind alike; x pace 32 and 64; five legs; read after each.   bash design.sh
cd /home/user/selection-is-clean. || exit 1; export O=lab/port/out-910 D=/home/user/s910 TASKS=1 TASK_N0=8 TASK_NMAX=8 DEVMEM=2
one(){ e=$1; p=$2; u=$3; s=$4; T=e$e-p$p-$u-s$s; W=$D/$T; mkdir -p $W $O/r; [ -s $O/r/$T.log ] && return; [ -s $W/L5-$u.json ] || SEED=$s TASK_ASKEVEN=$e TASK_ASKPACE=$p LEGS=5 TICKS=3200 BURST=45 OUT=$W/L node --max-old-space-size=3000 lab/port/ask-sim.js $O/x.html /home/user/h907/saves/L10-$u.json 2> $W/err
 for l in 1 2 3 4 5; do TASK_ASKKEEP=0 KEYS=$W/keys-$l.json LEGS=1 TICKS=0 RELOAD=0 OUT=$W/k- PATCH=lab/port/ask-kinds.js node --max-old-space-size=3000 lab/port/ask-sim.js $O/x.html $W/L$l-$u.json 2>/dev/null | grep '^{'; done > $W/log; grep -o '"kSizes":"[^"]*"\|"kEff":[0-9.]*\|[0-9.]* ms a tick' $W/err | paste -sd' ' > $O/r/$T.err; mv $W/log $O/r/$T.log; }; export -f one
[ -n "$ONLY" ] && { one $ONLY; exit; }
for s in 1 2; do for p in 32; do for u in u0 collective u1; do for e in 0 1; do echo "$e $p $u $s"; done; done; done; done | taskset -c 2,3 xargs -P2 -L1 bash -c 'one $0 $1 $2 $3'
