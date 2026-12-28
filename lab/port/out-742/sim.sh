#!/bin/bash
# #742 design, circuits alone: bash sim.sh TAG SAVE LEGS KNOB=V...   writes $W/TAG-<name>.txt, one ask-kinds line a leg (leg 0 too)
cd /home/user/selection-is-clean. || exit 1; W=/home/user/s742; mkdir -p $W; TAG=$1; F=$2; L=$3; shift 3; n=$(basename $F .json); n=${n##*-}
export TASKS=1 TASK_N0=8 TASK_NMAX=8; E=lab/port/out-742/xI.html
[ $L -gt 0 ] && env "$@" LEGS=$L TICKS=1530 BURST=45 OUT=$W/$TAG- timeout 1500 node --max-old-space-size=4000 lab/port/ask-sim.js $E $F > $W/$TAG-$n.log 2>&1
for l in $(seq 0 $L); do f=$W/$TAG-$l-$n.json; [ $l = 0 ] && { [ -n "$ZERO" ] || continue; f=$F; }; echo "$l $(env "$@" REF=${REF:-/home/user/f734/S-L0-} LEGS=1 TICKS=0 RELOAD=0 OUT=$W/x$TAG- PATCH=lab/port/ask-kinds.js timeout 600 node --max-old-space-size=6000 lab/port/ask-sim.js $E $f 2>/dev/null | grep '^{' | head -1)"; done > $W/$TAG-$n.txt
