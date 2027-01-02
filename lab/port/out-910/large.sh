#!/bin/bash
# #910: does the rule harm organisms of 400,000 instructions? Circuits alone, field B's leg 68, three universes, two legs of 2,000 ticks, both arms. Resumable.   bash lab/port/out-910/large.sh [CORES] [JOBS]
cd /home/user/selection-is-clean. || exit 1; export O=lab/port/out-910 D=/home/user/s910 TASKS=1 TASK_N0=8 TASK_NMAX=8 DEVMEM=4; mkdir -p $O/r $D
one(){ e=$1; u=$2; T=big$e-$u; W=$D/$T; mkdir -p $W; S=/home/user/h797/saves/L68-$u.json
 for l in 1 2; do [ -s $W/L$l-$u.json ] || { P=$S; [ $l = 2 ] && P=$W/L1-$u.json; SEED=$l TASK_ASKEVEN=$e LEGS=1 TICKS=2000 BURST=45 OUT=$W/n$l- node --max-old-space-size=5000 lab/port/ask-sim.js $O/x.html $P 2> $W/err$l && mv $W/n$l-1-$u.json $W/L$l-$u.json; }
  F=$O/r/$T-$l.json; [ -s $F ] || { TASK_ASKKEEP=0 KEYS=$W/keys-$l.json LEGS=1 TICKS=0 RELOAD=0 OUT=$W/k- PATCH=lab/port/ask-kinds.js node --max-old-space-size=7000 lab/port/ask-sim.js $O/x.html $W/L$l-$u.json 2>/dev/null | grep '^{' > $F.part; [ -s $F.part ] && mv $F.part $F; }; done; echo "$T $(date -u +%T)"; }; export -f one
for u in u0 collective u1; do for e in 0 1; do echo "$e $u"; done; done | taskset -c ${1:-0-3} xargs -P${2:-4} -L1 bash -c 'one $0 $1'
