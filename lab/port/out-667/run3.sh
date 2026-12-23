#!/bin/bash
# #667 fourth read: the building ruler split by depth (grade under a quarter of noise for its span), fixed 8 inputs, 3,000 ticks.
cd /home/user/selection-is-clean. || exit 1; O=lab/port/out-667
one(){ f=$O/$1.jsonl; [ -s $f ] && grep -q digest $f && return; shift; env TASKS=1 TASK_N0=8 TASK_NMAX=8 TICKS=3000 EVERY=500 "$@" timeout 1650 node $O/probe-build3.js > $f 2>/dev/null; }
one d8s11 SEED=11 SETBITS=27 & one d8s13 SEED=13 SETBITS=27 & one d8shuf12 SEED=12 TASK_SHUFFLE=1 SETBITS=24 & wait; echo done
