#!/bin/bash
# #667 second design: at a FIXED width (8 inputs from the start; the shuffled world never opens, so an opening world has no control).
cd /home/user/selection-is-clean. || exit 1; O=lab/port/out-667
one(){ f=$O/$1.jsonl; [ -s $f ] && grep -q digest $f && return; shift; env TASKS=1 TASK_N0=8 TASK_NMAX=8 TICKS=5000 EVERY=500 "$@" timeout 1650 node $O/probe-build.js > $f 2>/dev/null; }
one w8s11 SEED=11 & one w8s12 SEED=12 & one w8shuf11 SEED=11 TASK_SHUFFLE=1 & one w8shuf12 SEED=12 TASK_SHUFFLE=1 & wait; echo done
