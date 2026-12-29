#!/bin/bash
# bash sim.sh NAME CORE SAVE KNOBS...   circuits alone, LEGS legs of 1,530 ticks; what the world says of itself in /home/user/evo/NAME.txt
cd "$(dirname "$0")/../../.."; N=$1; C=$2; S=$3; shift 3; export TASK_N0=8 TASK_NMAX=8 TASKS=1 BURST=45 TICKS=1530 LEGS=${LEGS:-6} SEED=${SEED:-7} OUT=/home/user/evo/$N-; [ "$1" = kin ] && { shift; export TASK_ASKRG=1 TASK_ASKKIN=1 TASK_ASKLIST=2097120 TASK_ASKOPEN=16384 TASK_ASKTRIES=6400 TASK_ASKPOOL=256; }
env "$@" timeout 1640 taskset -c $C node --max-old-space-size=6000 lab/port/ask-sim.js ${ENG:-lab/port/out-752/xK.html} $S > /home/user/evo/$N.txt 2>&1
