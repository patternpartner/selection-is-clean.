#!/bin/bash
# kinds readings of a pair, two at a time by size (a big universe takes 6 GB), resumable:  bash readall.sh F36   (run again until it says ALL)
cd /home/user/selection-is-clean. || exit 1; X=lab/port/out-774; O=$X/$1; H=/home/user/f774/$1; L=$H/lists; mkdir -p $H/t; export TASKS=1 TASK_N0=8 TASK_NMAX=8 O H L X
rd(){ u=${1##*-}; [ -s $O/r-$1.json ] && exit 0; UL=$L/A-L3-$u.json,$L/B-L3-$u.json; case $1 in S*) UL=;; esac; ULIST=$UL REFL=$L/S-L0-$u.json LEGS=1 TICKS=0 RELOAD=0 OUT=$H/t/k$1- PATCH=lab/port/ask-kinds.js node --max-old-space-size=7000 lab/port/ask-sim.js $X/xC.html $H/$1.json 2>$H/t/k$1.err | grep '^{' > $O/r-$1.tmp; [ -s $O/r-$1.tmp ] && mv $O/r-$1.tmp $O/r-$1.json; echo "$1 $(date -u +%T)"; }; export -f rd
ls -S $H/[ABS]-L[03]-*.json | xargs -n1 basename | sed 's/.json//' | xargs -P2 -I{} bash -c 'rd {}'; [ $(ls $O/r-*.json | wc -l) = 9 ] && echo ALL
