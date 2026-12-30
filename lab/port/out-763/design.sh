#!/bin/bash
# #760 (design): pace 32 for 16, eight legs would grow too long, so four; u0; read against p0a-4 (today's)
cd /home/user/selection-is-clean.; export ENG=engine.html RELOAD=1 SEED=7 LEGS=4; W=/home/user/evo/k0-u0.json
(bash lab/port/out-752/sim.sh q32 1 $W TASK_ASKPACE=32) & (bash lab/port/out-752/sim.sh q32e 2 $W TASK_ASKPACE=32 TASK_ASKEV=400) & (bash lab/port/out-752/sim.sh q8 3 $W TASK_ASKPACE=8) & wait
export TASK_N0=8 TASK_NMAX=8 TASKS=1; rk(){ LEGS=1 TICKS=0 RELOAD=0 OUT=/home/user/evo/rd/$1- PATCH=lab/port/ask-kinds.js timeout 900 node --max-old-space-size=6000 lab/port/ask-sim.js engine.html /home/user/evo/$2.json 2>/home/user/evo/rd/$1.err | grep '^{' > /home/user/evo/rd/$1.json; }
rk q32 q32-4-u0 & rk q32e q32e-4-u0 & rk q8 q8-4-u0 & wait
