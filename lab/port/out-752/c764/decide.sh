#!/bin/bash
# #764's deciding run: the same continuation as near.sh (G's L16-u0, 60 ticks, ask-sim) on x756 + yield.py + fresh.py (counters only); prints the run's stats, whose "f":{"m":[nobody,1-3,under 2.5%,2.5%+]} counts mastered asks by how many did them when they were made.
cd /home/user/selection-is-clean. || exit 1; T=/tmp/claude-0/s/960616844022/scratchpad; export TASKS=1 TASK_N0=8 TASK_NMAX=8
LEGS=1 TICKS=${1:-60} RELOAD=0 OUT=$T/dec- node --max-old-space-size=5000 lab/port/ask-sim.js lab/port/out-752/c764/xF756.html /home/user/n753/saves/L16-u0.json 2> lab/port/out-752/c764/decide.err >/dev/null; rm -f $T/dec-*; tail -1 lab/port/out-752/c764/decide.err | grep -o '"f":{[^}]*}'
