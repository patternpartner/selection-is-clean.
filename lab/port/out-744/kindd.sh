#!/bin/bash
# bash kindd.sh save.json out.json    (builds xR.html, the engine with the ruler's module, if it is not there)
cd "$(dirname $0)"; T=${TMPDIR:-/tmp}; if [ ! -f xR.html ]; then sed 's/^clang /clang -DRULER /; s/K2 strip; do/K2 strip cof infl forget IF; do/' cc.sh > cc-r.sh; bash cc-r.sh $T/ddr.wasm && python3 dd.py ../../../engine.html xR.html $T/ddr.wasm >&2; rm cc-r.sh; fi
TASKS=1 TASK_N0=8 TASK_NMAX=8 TASK_ASKXTRA=1300 KOUT=$2 LEGS=1 TICKS=0 RELOAD=0 OUT=$T/kd$$- PATCH=../ask-kindd.js node ../ask-sim.js xR.html $1; rm -f $T/kd$$-*
