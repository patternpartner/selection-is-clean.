#!/bin/bash
cd /home/user/selection-is-clean.; export ENG=lab/port/out-762/xH.html RELOAD=1 SEED=7 LEGS=4
(bash lab/port/out-752/sim.sh h12 1 /home/user/evo/k0-u0.json TASK_ASKOLDH=12) & (bash lab/port/out-752/sim.sh h60 2 /home/user/evo/k0-u0.json TASK_ASKOLDH=60) & (bash lab/port/out-752/sim.sh h60u 3 /home/user/evo/k0-u1.json TASK_ASKOLDH=60) & wait
export TASK_N0=8 TASK_NMAX=8 TASKS=1; rk(){ LEGS=1 TICKS=0 RELOAD=0 OUT=/home/user/evo/rd/$1- PATCH=lab/port/ask-kinds.js timeout 900 node --max-old-space-size=6000 lab/port/ask-sim.js engine.html /home/user/evo/$2.json 2>/home/user/evo/rd/$1.err | grep '^{' > /home/user/evo/rd/$1.json; }
rk h12 h12-4-u0 & rk h60 h60-4-u0 & rk h60u h60u-4-u1 & wait; rk pb4 p0b-4-u1
