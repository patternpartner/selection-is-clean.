#!/bin/bash
# #850 line 4 (D in CLAIM): from the kept save at the start of the last third, the same world with random parents and random kind
# (R: TASK_ASKKT=1 TASK_ASKSEX=1, #781's arm) against the shipped world (S), circuits alone (ask-sim, pinned worktree engine and readers),
# three legs of 1,530 ticks with a reload between, one universe at a time per arm, two at once. Resumable.  bash sel.sh L  (or LU="collective:48 u0:48 u1:44" for a save per universe)
cd /home/user/selection-is-clean. || exit 1; W=/home/user/w850; export L=$1 LU=${LU:-"collective:$1 u0:$1 u1:$1"} W O=lab/port/out-850/sel D=/home/user/s850 TASKS=1 TASK_N0=8 TASK_NMAX=8; mkdir -p $O $D
one(){ a=$1; u=$2; [ -s $O/$a-$u.json ] && exit 0; K=; [ $a = R ] && K="TASK_ASKKT=1 TASK_ASKSEX=1"
 [ -s $D/$a-3-$u.json ] || env $K LEGS=3 TICKS=1530 BURST=45 OUT=$D/$a- node --max-old-space-size=6000 $W/lab/port/ask-sim.js $W/engine.html /home/user/n850/saves/L$(echo " $LU " | grep -o " $u:[0-9]*" | cut -d: -f2)-$u.json > $O/$a-$u.log 2>&1
 TASK_ASKKEEP=0 KEYS=$D/keys-$a-$u.json LEGS=1 TICKS=0 RELOAD=0 OUT=$D/k$a$u- PATCH=$W/lab/port/ask-kinds.js node --max-old-space-size=8000 $W/lab/port/ask-sim.js $W/engine.html $D/$a-3-$u.json 2>/dev/null | grep '^{' > $D/$a-$u.tmp; [ -s $D/$a-$u.tmp ] && mv $D/$a-$u.tmp $O/$a-$u.json; rm -f $D/k$a$u-*; echo "$a $u $(date -u +%T)"; }; export -f one
for u in u0 collective u1; do for a in S R; do echo "$a $u"; done; done | xargs -P${PAR:-2} -L1 bash -c 'one $0 $1'; [ $(ls $O/*.json 2>/dev/null | wc -l) = 6 ] && echo ALL
