#!/bin/bash
# bash knock.sh SAVE NAME "ids" "seeds"     resumable; lines go to lab/port/out-778/NAME.txt
cd /home/user/selection-is-clean.; export TASKS=1 TASK_N0=8 TASK_NMAX=8 SV=$1 NM=$2; mkdir -p /home/user/k778 lab/port/out-778/$2
one(){ o=lab/port/out-778/$NM/k$1-s$2.txt; [ -s $o ] && exit 0; KNOCK=$1 SEED=$2 LEGS=1 TICKS=2100 BURST=45 OUT=/home/user/k778/$NM-$1-$2- node --max-old-space-size=3000 lab/port/ask-sim.js engine.html $SV 2>&1 | grep KNOCK > $o.tmp; mv $o.tmp $o; rm -f /home/user/k778/$NM-$1-$2-*; }; export -f one
for s in $4; do for k in $3; do echo $k $s; done; done | xargs -P4 -L1 bash -c 'one $0 $1'; echo ALL
