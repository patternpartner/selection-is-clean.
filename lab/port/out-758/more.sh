#!/bin/bash
# #758: eight legs of flat pay on two universes, read against as-today's (p0a, p0b)
cd /home/user/selection-is-clean.; export ENG=lab/port/out-758/xV.html RELOAD=1
(SEED=1 LEGS=4 bash lab/port/out-752/sim.sh wBx 1 /home/user/evo/wB-4-u0.json TASK_ASKFLAT=1) & (SEED=7 LEGS=8 bash lab/port/out-752/sim.sh wBu 2 /home/user/evo/k0-u1.json TASK_ASKFLAT=1) & wait
export TASK_N0=8 TASK_NMAX=8 TASKS=1; rk(){ LEGS=1 TICKS=0 RELOAD=0 OUT=/home/user/evo/rd/$1- PATCH=lab/port/ask-kinds.js timeout 700 node --max-old-space-size=6000 lab/port/ask-sim.js lab/port/out-758/xV.html /home/user/evo/$2.json 2>/home/user/evo/rd/$1.err | grep '^{' > /home/user/evo/rd/$1.json; }
rk a8 p0a-8-u0 & rk b8 wBx-4-u0 & rk ua8 p0b-8-u1 & wait; rk ub8 wBu-8-u1 & rk uk0 k0-u1 & wait
