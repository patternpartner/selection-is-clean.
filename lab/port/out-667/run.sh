#!/bin/bash
cd /home/user/selection-is-clean. || exit 1; O=lab/port/out-667
one(){ f=$O/$1.jsonl; [ -s $f ] && grep -q digest $f && return; shift; env TASKS=1 TICKS=8000 EVERY=1000 "$@" timeout 1650 node $O/probe-build.js > $f 2>/dev/null; }
one s11 SEED=11 & one s12 SEED=12 & one s13 SEED=13 & one shuf11 SEED=11 TASK_SHUFFLE=1 & wait; echo done
