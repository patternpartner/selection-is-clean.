#!/bin/bash
# #827 (measuring session): N10's registered reading at leg 5 (out-727/decide.py 5).  bash lab/port/out-727/N10/read5.sh
cd /home/user/selection-is-clean. || exit 1; H=/home/user/n727; O=lab/port/out-727/N10; S=$H/[AB]-L5-*.json; ls $O/leg5.done >/dev/null || exit 1
node lab/port/out-717/N5/chance.js $S > $O/chance-leg5.txt &
node lab/port/out-721/grades.js $S > $O/grades.txt &
REF=$H/start REFPRE=B-L10- node lab/port/out-720/N6/fixed.js $S > $O/fixed.txt &
node lab/port/out-724/room.js $S > $O/room.txt; node lab/port/out-704/asksize.js $S > $O/size.txt; wait
: > $O/cost.txt; for f in $H/[AB]-L5-*.json; do F=$f INDEX=$( [[ $(basename $f) == A-* ]] && echo lab/port/out-727/x-A.html || echo lab/port/out-727/x-B.html ) TICKS=400 TASKS=1 TASK_N0=8 TASK_NMAX=8 timeout 900 node lab/port/ask-cost.js >> $O/cost.txt 2>&1; done
python3 lab/port/out-727/decide.py 5 $O | tee $O/decide.txt
