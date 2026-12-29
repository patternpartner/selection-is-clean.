#!/bin/bash
# #747: the one reading, after leg 5.  bash read27.sh OUTDIR SAVES (S-L0-*.json, [AB]-L5-*.json); finished parts are kept: run it again until decide.txt is there
cd /home/user/selection-is-clean. || exit 1; O=$1 H=$2; X=lab/port/out-747; EA=lab/port/out-745/xA.html; export TASKS=1 TASK_N0=8 TASK_NMAX=8 O H EA; L=$H/lists; mkdir -p $L; export L
[ -s $O/size.txt ] || node lab/port/out-704/asksize.js $H/[AB]-L5-*.json > $O/size.txt
if [ ! -s $O/cost.txt ]; then for u in collective u0 u1; do for a in A B; do (F=$H/$a-L5-$u.json INDEX=$([ $a = A ] && echo $EA || echo $X/xD.html) TICKS=250 node lab/port/ask-cost.js > $O/c-$a-$u.txt) & done; wait; done; for a in A B; do for u in collective u0 u1; do echo "$a $(cat $O/c-$a-$u.txt)"; done; done > $O/cost.txt; rm -f $O/c-?-*.txt; fi
ls1(){ [ -s $L/$1.json ] || { DUMP=$L/$1.tmp LEGS=1 TICKS=0 RELOAD=0 OUT=/tmp/l$1- PATCH=lab/port/ask-lists.js node --max-old-space-size=5000 lab/port/ask-sim.js $EA $H/$1.json >/dev/null 2>&1 && mv $L/$1.tmp $L/$1.json; rm -f /tmp/l$1-*; }; }; export -f ls1
rd(){ u=${1##*-}; [ -s $O/r-$1.json ] || { REFL=$L/S-L0-$u.json ULIST=$L/A-L5-$u.json,$L/B-L5-$u.json LEGS=1 TICKS=0 RELOAD=0 OUT=/tmp/k$1- PATCH=lab/port/ask-kinds.js node --max-old-space-size=5000 lab/port/ask-sim.js $EA $H/$1.json 2>/dev/null | grep '^{' > $O/r-$1.tmp && [ -s $O/r-$1.tmp ] && mv $O/r-$1.tmp $O/r-$1.json; rm -f /tmp/k$1-*; }; }; export -f rd
N=$(ls $H/S-L0-*.json $H/[AB]-L5-*.json | xargs -n1 basename -s .json); echo "$N" | xargs -P3 -I{} bash -c 'ls1 {}'; echo "$N" | xargs -P3 -I{} bash -c 'rd {}'
[ $(ls $O/r-*.json | wc -l) = 9 ] && cat $O/r-S-*.json > $O/read-leg0.jsonl && cat $O/r-[AB]-*.json > $O/read-leg5.jsonl && python3 $X/decide.py $O > $O/decide.txt; cat $O/decide.txt
