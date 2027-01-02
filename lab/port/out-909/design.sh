#!/bin/bash
# #909 design: how many copies a phone universe can use. Circuits alone at the phone's settings (100,000 instructions), from #907's leg 10; paces 32, 64, 128; three legs each, read after each.   bash design.sh
cd /home/user/selection-is-clean. || exit 1; export O=lab/port/out-909 D=/home/user/s909 TASKS=1 TASK_N0=8 TASK_NMAX=8 DEVMEM=2
one(){ p=$1; u=$2; W=$D/$p-$u; mkdir -p $W $O/r; F=/home/user/h907/saves/L10-$u.json; for n in 1 2 3; do
 [ -s $W/L$n-$u.json ] || { SEED=$n TASK_ASKKEEP=100000 TASK_ASKPACE=$p LEGS=1 TICKS=1800 BURST=45 OUT=$W/next node --max-old-space-size=3000 lab/port/ask-sim.js $O/x.html $F 2> $W/err; mv $W/next1-$u.json $W/L$n-$u.json; grep '{' $W/err | tail -n 1 >> $O/$p-$u.log; }
 F=$W/L$n-$u.json; [ -s $W/keys-$n.json ] || TASK_ASKKEEP=0 KEYS=$W/keys-$n.json LEGS=1 TICKS=0 RELOAD=0 OUT=$W/k- PATCH=lab/port/ask-kinds.js node --max-old-space-size=3000 lab/port/ask-sim.js $O/x.html $F 2>/dev/null | grep '^{' > $O/r/$p-$u-$n.json; done; }; export -f one
for u in u0 collective u1; do for p in 32 128 64; do echo "$p $u"; done; done | taskset -c 2,3 xargs -P2 -L1 bash -c 'one $0 $1'
