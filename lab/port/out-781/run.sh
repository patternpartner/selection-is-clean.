#!/bin/bash
# #781 (PREREG.md): two at a time on cores 2,3; resumable: run again until it says ALL.   bash lab/port/out-781/run.sh
cd /home/user/selection-is-clean. || exit 1; export O=lab/port/out-781 D=/home/user/s781 TASKS=1 TASK_N0=8 TASK_NMAX=8; mkdir -p $D
one(){ a=$1; u=$2; [ -s $O/r/$a-$u.json ] && exit 0; K=; [ $a = R ] && K="TASK_ASKKT=1 TASK_ASKSEX=1"
 [ -s $D/$a-3-$u.json ] || env $K LEGS=3 TICKS=1530 BURST=45 OUT=$D/$a- node --max-old-space-size=5000 lab/port/ask-sim.js $D/x.html $D/L17-$u.json > $O/$a-$u.log 2>&1
 TASK_ASKKEEP=0 KEYS=$D/keys-$a-$u.txt LEGS=1 TICKS=0 RELOAD=0 OUT=$D/k- PATCH=lab/port/ask-kinds.js node --max-old-space-size=7000 lab/port/ask-sim.js $D/x.html $D/$a-3-$u.json 2>/dev/null | grep '^{' > $D/$a-$u.tmp; [ -s $D/$a-$u.tmp ] && mv $D/$a-$u.tmp $O/r/$a-$u.json; echo "$a $u $(date -u +%T)"; }; export -f one
for u in u0 collective u1; do for a in S R; do echo "$a $u"; done; done | xargs -P${PAR:-2} -L1 bash -c 'one $0 $1'; [ $(ls $O/r/*.json | wc -l) = 6 ] && echo ALL
