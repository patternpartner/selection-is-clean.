#!/bin/bash
# #667 third design: the engine's lifetime record is bounded (TASK_SEENMAX 4M, two generations) and the 8-input world finds ~7M a 500 ticks,
# so seen5Has forgets within ~1,000 ticks. probe-build2.js keeps its own unbounded set of every logged key (allEither / allBoth).
cd /home/user/selection-is-clean. || exit 1; O=lab/port/out-667
one(){ f=$O/$1.jsonl; [ -s $f ] && grep -q digest $f && return; shift; env TASKS=1 TASK_N0=8 TASK_NMAX=8 TICKS=3500 EVERY=500 "$@" timeout 1650 node $O/probe-build2.js > $f 2>/dev/null; }
one u8s11 SEED=11 SETBITS=27 & one u8s12 SEED=12 SETBITS=27 & one u8shuf11 SEED=11 TASK_SHUFFLE=1 SETBITS=24 & wait; echo done
