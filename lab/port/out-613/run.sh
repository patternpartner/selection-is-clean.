#!/bin/bash
# #613 node screen: base / TASK_SOMA=100 / TASK_SOMA=50, 12 inputs, seeds 11-12, 4,000 ticks, six at once (base inside).
# Bar written before the runs: new functions per CPU-second (seen/ms) at least 1.10x base on BOTH seeds -> one field design pair (#long and desktop, alone); else the knob is removed.
cd "$(dirname "$0")/../../.."
for s in 11 12; do for k in 0 100 50; do
  f=lab/port/out-613/s$s-k$k.json; [ -s $f ] && continue
  ( TASKS=1 SEED=$s TICKS=4000 FROM=0 TASK_N0=12 TASK_NMAX=12 TASK_SOMA=$k node lab/port/probe-newborn.js > $f 2>&1 ) &
done; done; wait; touch lab/port/out-613/screen.done
