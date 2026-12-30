#!/bin/bash
# #763: the one reading of a pair, after leg 3, not beside a field.  bash read.sh F31|F32   finished parts are kept: run it again until decide.txt is there
cd /home/user/selection-is-clean. || exit 1; X=lab/port/out-763; O=$X/$1 H=/home/user/f763/$1; L=$H/lists; EA=$X/xA.html; mkdir -p $L $H/t; export TASKS=1 TASK_N0=8 TASK_NMAX=8 O H EA L
[ -s $O/size.txt ] || node lab/port/out-704/asksize.js $H/[AB]-L3-*.json > $O/size.txt
ls1(){ [ -s $L/$1.json ] || { DUMP=$L/$1.tmp LEGS=1 TICKS=0 RELOAD=0 OUT=$H/t/l$1- PATCH=lab/port/ask-lists.js node --max-old-space-size=5000 lab/port/ask-sim.js $EA $H/$1.json >/dev/null 2>&1 && mv $L/$1.tmp $L/$1.json; }; }; export -f ls1
rd(){ u=${1##*-}; [ -s $O/r-$1.json ] || { REFL=$L/S-L0-$u.json LEGS=1 TICKS=0 RELOAD=0 OUT=$H/t/k$1- PATCH=lab/port/ask-kinds.js node --max-old-space-size=6000 lab/port/ask-sim.js $EA $H/$1.json 2>/dev/null | grep '^{' > $O/r-$1.tmp && [ -s $O/r-$1.tmp ] && mv $O/r-$1.tmp $O/r-$1.json; }; }; export -f rd
N=$(ls $H/S-L0-*.json $H/[AB]-L3-*.json | xargs -n1 basename -s .json); echo "$N" | grep S-L0 | xargs -P3 -I{} bash -c 'ls1 {}'; echo "$N" | xargs -P2 -I{} bash -c 'rd {}'
[ $(ls $O/r-*.json | wc -l) = 9 ] && python3 $X/decide.py > $O/decide.txt; cat $O/decide.txt
