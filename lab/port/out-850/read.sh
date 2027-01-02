#!/bin/bash
# #850 reading at leg L: aMast (ask-sim, 30 ticks) and mean circuit generation (gen.js) of each kept save, one process at a time. bash read.sh L
cd /home/user/selection-is-clean. || exit 1; L=$1; O=lab/port/out-850; E=/home/user/w850/engine.html; H=/home/user/n850/saves; T=/tmp/claude-0/s/960616844022/scratchpad; export TASKS=1 TASK_N0=8 TASK_NMAX=8; t0=$(date +%s)
for u in collective u0 u1; do grep -q "^L$L-$u " $O/amast.txt 2>/dev/null && continue
  a=$(LEGS=1 TICKS=30 RELOAD=0 OUT=$T/am- node --max-old-space-size=5000 /home/user/w850/lab/port/ask-sim.js $E $H/L$L-$u.json 2>&1 >/dev/null | grep -o '"aMast":[0-9]*' | tail -1); rm -f $T/am-*; echo "L$L-$u $a" >> $O/amast.txt; done
node --max-old-space-size=3000 /home/user/w850/lab/port/out-752/gen.js $H/L$L-*.json > $O/gen-L$L.txt 2>&1
echo "read L$L $(( $(date +%s)-t0 )) s" >> $O/timing.txt; grep "^L$L-" $O/amast.txt; cat $O/gen-L$L.txt
