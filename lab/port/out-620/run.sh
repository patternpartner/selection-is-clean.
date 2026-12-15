#!/bin/bash
cd /home/user/selection-is-clean.
O=lab/port/out-620
for s in 21 22; do for k in 0 1; do
 ( t0=$(date +%s.%N); TASKS=1 SEED=$s TICKS=3000 TASK_FOUT2=$k node lab/port/digest.js > $O/def-s$s-k$k.json; t1=$(date +%s.%N); echo "$t0 $t1" > $O/def-s$s-k$k.time ) &
done; done; wait
for s in 21 22; do for k in 0 1; do
 ( t0=$(date +%s.%N); TASKS=1 SEED=$s TICKS=2500 TASK_N0=12 TASK_NMAX=12 TASK_FOUT2=$k node lab/port/digest.js > $O/w12-s$s-k$k.json; t1=$(date +%s.%N); echo "$t0 $t1" > $O/w12-s$s-k$k.time ) &
done; done; wait
touch $O/.done
