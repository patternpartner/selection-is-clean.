#!/bin/bash
# one arm of a design in circuits alone, with both readings: arm.sh NAME CORE ENGINE START.json [LEGS]   (knobs from the environment)
cd /home/user/selection-is-clean.; export TASKS=1 TASK_N0=8 TASK_NMAX=8; D=/home/user/evo774; N=$1; L=${5:-3}
r(){ taskset -c $2 timeout 1500 node --max-old-space-size=5000 lab/port/ask-sim.js "$3" "$4" 2>&1; }
LEGS=$L TICKS=2100 SEED=${SEED:-1} OUT=$D/$N- r $1 $2 $3 $4 | cut -c1-430 > $D/$N.txt
E=$(ls $D/$N-$L-*.json)
LEGS=1 TICKS=0 RELOAD=0 PATCH=lab/port/ask-kinds.js OUT=$D/tmp$2- r $1 $2 $3 $E | grep '^{\|rror' >> $D/$N.txt
M=80 KN=2 LEGS=1 TICKS=0 RELOAD=0 PATCH=lab/port/out-773/needs.js OUT=$D/tmp$2- r $1 $2 $3 $E | grep '"set"\|rror' >> $D/$N.txt
echo done >> $D/$N.txt
