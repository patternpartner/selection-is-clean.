#!/bin/bash
# bash readk.sh NAME SAVE walls|kin   ask-kinds.js's one line for a save of either world, to /home/user/evo/rd/NAME.json (a grown save takes a few minutes)
cd /home/user/selection-is-clean.; export TASK_N0=8 TASK_NMAX=8 TASKS=1; [ "$3" = kin ] && export TASK_ASKRG=1 TASK_ASKKIN=1 TASK_ASKKG=2 TASK_ASKLIST=2097120 TASK_ASKOPEN=16384 TASK_ASKTRIES=6400 TASK_ASKPOOL=256
LEGS=1 TICKS=0 RELOAD=0 KEYS=/home/user/evo/rd/$1.keys OUT=/home/user/evo/rd/$1- PATCH=lab/port/ask-kinds.js timeout 1500 node --max-old-space-size=6000 lab/port/ask-sim.js lab/port/out-752/xK2.html $2 2>/home/user/evo/rd/$1.err | grep '^{' > /home/user/evo/rd/$1.json; rm -f /home/user/evo/rd/$1-1-*.json
