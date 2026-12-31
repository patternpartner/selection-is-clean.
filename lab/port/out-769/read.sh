#!/bin/bash
# #769: the one reading of a pair, after leg 3, not beside a field.  bash read.sh F33|F34   finished parts are kept: run it again until r-*.json are nine. Read on xB's engine, which reads both arms' saves
cd /home/user/selection-is-clean. || exit 1; X=lab/port/out-769; O=$X/$1 H=/home/user/f769/$1; mkdir -p $H/t; export TASKS=1 TASK_N0=8 TASK_NMAX=8 O H E=$X/xB.html
rd(){ [ -s $O/r-$1.json ] || { KEYS=$H/keys-$1.json LEGS=1 TICKS=0 RELOAD=0 OUT=$H/t/k$1- PATCH=lab/port/ask-kinds.js TASK_ASKKEEP=0 node --max-old-space-size=6000 lab/port/ask-sim.js $E $H/$1.json 2>$H/t/$1.err | grep '^{' > $O/r-$1.tmp && [ -s $O/r-$1.tmp ] && mv $O/r-$1.tmp $O/r-$1.json; }; }; export -f rd
ls $H/S-L0-*.json $H/[AB]-L3-*.json | xargs -n1 basename -s .json | xargs -P${P:-3} -I{} bash -c 'rd {}'; ls $O/r-*.json | wc -l
