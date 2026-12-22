#!/bin/bash
# #630 node design: 8-input worlds, 5000 ticks; arms A (shipped), K (OPENKEEP), KN (OPENKEEP+OPENNEW), N (OPENNEW)
cd /home/user/selection-is-clean.
O=lab/port/out-630; SEEDS=${SEEDS:-"11 12"}
for s in $SEEDS; do
 for arm in A K KN N; do
  [ -f $O/d-$arm-$s.done ] && continue
  case $arm in A) E="";; K) E="TASK_OPENKEEP=1";; KN) E="TASK_OPENKEEP=1 TASK_OPENNEW=1";; N) E="TASK_OPENNEW=1";; esac
  ( t0=$(date +%s); env $E TASKS=1 SEED=$s TICKS=5000 TASK_NMAX=8 node lab/port/digest.js > $O/d-$arm-$s.txt 2>&1; echo "wall $(( $(date +%s)-t0 ))" >> $O/d-$arm-$s.txt; touch $O/d-$arm-$s.done ) &
 done; wait
done
