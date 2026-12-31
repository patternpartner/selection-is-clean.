#!/bin/bash
# #773's needs.js on G's saves (u0, u1 at L8, L24, L40) on x768, one at a time, between legs of the claim run. bash run.sh
cd /home/user/selection-is-clean. || exit 1; O=lab/port/out-773m; T=/tmp/claude-0/s/960616844022/scratchpad; export TASKS=1 TASK_N0=8 TASK_NMAX=8 M=60 KN=2 LEGS=1 TICKS=0 RELOAD=0
for L in 8 24 40; do for u in u0 u1; do f=$O/L$L-$u.txt; [ -s $f ] && continue; t0=$(date +%s)
 OUT=$T/nx- PATCH=lab/port/out-773/needs.js timeout 900 node --max-old-space-size=8000 lab/port/ask-sim.js lab/port/out-752/x768.html /home/user/n753/saves/L$L-$u.json > $f.tmp 2>&1; mv $f.tmp $f; rm -f $T/nx-*; echo "L$L-$u $(( $(date +%s)-t0 )) s" >> $O/timing.txt; done; done
grep -H -i 'even' $O/L*-u*.txt | cut -c1-400
