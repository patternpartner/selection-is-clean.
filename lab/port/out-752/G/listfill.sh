#!/bin/bash
# aMast (asks mastered) of each kept save, one process at a time; the list's ceiling is 2,097,120 places (#751)
cd /home/user/selection-is-clean. || exit 1; T=/tmp/claude-0/s/960616844022/scratchpad; export TASKS=1 TASK_N0=8 TASK_NMAX=8
for L in ${LS:-16 24 32}; do for u in collective u0 u1; do grep -q "^L$L-$u " lab/port/out-752/G/listfill.txt 2>/dev/null && continue
  a=$(LEGS=1 TICKS=${TK:-30} RELOAD=0 OUT=$T/am- node --max-old-space-size=5000 lab/port/ask-sim.js lab/port/out-752/x768.html /home/user/n753/saves/L$L-$u.json 2>&1 >/dev/null | grep -o '"aMast":[0-9]*' | tail -1); rm -f $T/am-*; echo "L$L-$u $a" >> lab/port/out-752/G/listfill.txt; done; done; cat lab/port/out-752/G/listfill.txt
