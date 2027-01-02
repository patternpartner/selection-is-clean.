#!/bin/bash
# #850's line 4 for FIELD B (sel.sh of the measuring session, this field's engine and saves): from leg 44, the kept save nearest the start of every universe's last third. S the world as it ran, R a random parent and kind. Three legs, a reload between. Resumable.   bash lab/port/out-797/selB.sh [CORES] [JOBS]
cd /home/user/w797 || exit 1; export O=/home/user/selection-is-clean./lab/port/out-797 D=/home/user/s797 TASKS=1 TASK_N0=8 TASK_NMAX=8; mkdir -p $O/sel $D; [ -e $O/leg68.done ] || exit 1
one(){ a=$1; u=$2; [ -s $O/sel/$a-$u.json ] && exit 0; K=; [ $a = R ] && K="TASK_ASKKT=1 TASK_ASKSEX=1"
 [ -s $D/$a-3-$u.json ] || env $K LEGS=3 TICKS=1530 BURST=45 OUT=$D/$a- node --max-old-space-size=6000 lab/port/ask-sim.js $O/x797.html /home/user/h797/saves/L44-$u.json > $D/$a-$u.log 2>&1
 TASK_ASKKEEP=0 KEYS=$D/keys-$a-$u.json LEGS=1 TICKS=0 RELOAD=0 OUT=$D/k$a$u- PATCH=lab/port/ask-kinds.js node --max-old-space-size=7000 lab/port/ask-sim.js $O/x797.html $D/$a-3-$u.json 2>/dev/null | grep '^{' > $D/$a-$u.tmp; [ -s $D/$a-$u.tmp ] && mv $D/$a-$u.tmp $O/sel/$a-$u.json; rm -f $D/k$a$u-1-$u.json $D/$a-1-$u.json $D/$a-2-$u.json; echo "$a $u $(date -u +%T)"; }; export -f one
for u in u0 collective u1; do for a in S R; do echo "$a $u"; done; done | taskset -c ${1:-0-3} xargs -P${2:-2} -L1 bash -c 'one $0 $1'; [ $(ls $O/sel/*.json 2>/dev/null | wc -l) = 6 ] && echo ALL
