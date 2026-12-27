#!/bin/bash
# #734: the one reading, after leg 5.  bash read24.sh OUTDIR SAVES   (SAVES holds S-L0-*.json and [AB]-L5-*.json); finished parts are kept, so it can be run again
cd /home/user/selection-is-clean. || exit 1; O=$1 H=$2; X=lab/port/out-734; export TASKS=1 TASK_N0=8 TASK_NMAX=8
rd(){ [ -s $O/r-$1.json ] || { TASK_ASKNMAX=$([ ${1:0:1} = B ] && echo 16 || echo 12) REF=$H/S-L0- LEGS=1 TICKS=0 RELOAD=0 OUT=/tmp/k$1- PATCH=lab/port/ask-kinds.js node --max-old-space-size=5000 lab/port/ask-sim.js lab/port/out-734/xB.html $H/$1.json 2>/dev/null | grep '^{' > $O/r-$1.tmp && [ -s $O/r-$1.tmp ] && mv $O/r-$1.tmp $O/r-$1.json; rm -f /tmp/k$1-*; }; }; export -f rd; export O H
[ -s $O/size.txt ] || node lab/port/out-704/asksize.js $H/[AB]-L5-*.json > $O/size.txt
if [ ! -s $O/cost.txt ]; then for u in collective u0 u1; do for a in A B; do (F=$H/$a-L5-$u.json INDEX=$X/x$a.html TICKS=250 node lab/port/ask-cost.js > $O/c-$a-$u.txt) & done; wait; done; for a in A B; do for u in collective u0 u1; do echo "$a $(cat $O/c-$a-$u.txt)"; done; done > $O/cost.txt; rm -f $O/c-?-*.txt; fi
ls $H/S-L0-*.json $H/[AB]-L5-*.json | xargs -n1 basename -s .json | xargs -P3 -I{} bash -c 'rd {}'
[ $(ls $O/r-*.json | wc -l) = 9 ] && cat $O/r-S-*.json > $O/read-leg0.jsonl && cat $O/r-[AB]-*.json > $O/read-leg5.jsonl && python3 $X/decide.py $O > $O/decide.txt; cat $O/decide.txt
