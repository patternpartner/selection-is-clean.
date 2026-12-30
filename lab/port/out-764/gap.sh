#!/bin/bash
# #764 in the gap between two field legs: four legs of FRESH on two universes from the start saves, then what they make in common (read against p0a-4, p0b-4: rd/pa4, rd/pb4)
cd /home/user/selection-is-clean.; export ENG=lab/port/out-764/xF.html RELOAD=0 SEED=7 LEGS=4
(bash lab/port/out-752/sim.sh g1 0 /home/user/evo/k0-u0.json TASK_ASKFRESH=1) & (bash lab/port/out-752/sim.sh g1u 1 /home/user/evo/k0-u1.json TASK_ASKFRESH=1) & (bash lab/port/out-752/sim.sh g0 2 /home/user/evo/k0-u0.json) & (bash lab/port/out-752/sim.sh g0u 3 /home/user/evo/k0-u1.json) & wait
export TASK_N0=8 TASK_NMAX=8 TASKS=1; rk(){ LEGS=1 TICKS=0 RELOAD=0 OUT=/home/user/evo/rd/$1- PATCH=lab/port/ask-kinds.js timeout 900 node --max-old-space-size=3500 lab/port/ask-sim.js engine.html /home/user/evo/$2.json 2>/home/user/evo/rd/$1.err | grep '^{' > /home/user/evo/rd/$1.json; }
rk g1 g1-4-u0 & rk g1u g1u-4-u1 & rk g0 g0-4-u0 & rk g0u g0u-4-u1 & wait
