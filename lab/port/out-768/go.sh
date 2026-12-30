#!/bin/bash
# bash go.sh NAME CORE u0|u1 KNOBS...   circuits alone from a grown save, LEGS legs of 1,530 ticks, then what they do: /home/user/evo768/r/NAME.json
cd /home/user/selection-is-clean. || exit 1; N=$1 C=$2 U=$3; shift 3; export TASK_N0=8 TASK_NMAX=8 TASKS=1; H=/home/user/evo768; mkdir -p $H/r; L=${LEGS:-2}
env BURST=45 TICKS=1530 LEGS=$L SEED=${SEED:-7} OUT=$H/$N- "$@" timeout 1640 taskset -c $C node --max-old-space-size=6000 lab/port/ask-sim.js ${ENG:-lab/port/out-768/xT.html} $H/k-$U.json > $H/$N.txt 2>&1
LEGS=1 TICKS=0 RELOAD=0 OUT=$H/r/$N- PATCH=lab/port/ask-kinds.js timeout 900 taskset -c $C node --max-old-space-size=6000 lab/port/ask-sim.js engine.html $H/$N-$L-$U.json 2>$H/r/$N.err | grep '^{' > $H/r/$N.json
