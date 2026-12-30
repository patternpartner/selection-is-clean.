#!/bin/bash
# #764: what the four-leg runs of gap.sh make in common (against k0's own reading). bash rd.sh NAME SAVE ...
cd /home/user/selection-is-clean.; export TASK_N0=8 TASK_NMAX=8 TASKS=1; mkdir -p /home/user/evo/rd
while [ $# -gt 1 ]; do LEGS=1 TICKS=0 RELOAD=0 OUT=/home/user/evo/rd/$1- PATCH=lab/port/ask-kinds.js timeout 1500 node --max-old-space-size=3500 lab/port/ask-sim.js engine.html /home/user/evo/$2.json 2>/home/user/evo/rd/$1.err | grep '^{' > /home/user/evo/rd/$1.json; shift 2; done
