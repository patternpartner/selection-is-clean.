#!/bin/bash
# #667 fifth read: what grade are the recorded halves that DEEP new functions are built on? Fixed 8 inputs, 3,000 ticks.
cd /home/user/selection-is-clean. || exit 1; O=lab/port/out-667
one(){ f=$O/$1.jsonl; [ -s $f ] && grep -q digest $f && return; shift; env TASKS=1 TASK_N0=8 TASK_NMAX=8 TICKS=3000 EVERY=500 "$@" timeout 1650 node $O/probe-build4.js > $f 2>/dev/null; }
one h8s11 SEED=11 SETBITS=27 & one h8s12 SEED=12 SETBITS=27 & wait; echo done
