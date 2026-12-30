#!/bin/bash
# bash readl.sh EARLIER LATER walls|kin
cd /home/user/selection-is-clean.; export TASK_N0=8 TASK_NMAX=8 TASKS=1; [ "$3" = kin ] && export TASK_ASKRG=1 TASK_ASKKIN=1 TASK_ASKKG=2 TASK_ASKLIST=2097120 TASK_ASKOPEN=16384 TASK_ASKTRIES=6400 TASK_ASKPOOL=256
EARLY=$1 LEGS=1 TICKS=0 RELOAD=0 OUT=/tmp/claude-0/s/325846013040/scratchpad/rl$$- PATCH=lab/port/out-752/lines.js node --max-old-space-size=5000 lab/port/ask-sim.js lab/port/out-752/xK2.html $2 2>&1 | grep '^{"f\|rror'; rm -f /tmp/claude-0/s/325846013040/scratchpad/rl$$-*
