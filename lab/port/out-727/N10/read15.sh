#!/bin/bash
# #828 (measuring session): N10 read ONCE at leg 15.  bash lab/port/out-727/N10/read15.sh
cd /home/user/selection-is-clean. || exit 1; H=/home/user/n727; O=lab/port/out-727/N10; ls $O/leg15.done >/dev/null || exit 1; S="$H/[AB]-L15-*.json"
# per leg, both arms: held, held less chance, list-free things, structured, CORE/OWN, circuit length, list sizes (ask-read.js, K=3)
: > $O/trend.txt; for L in 5 6 7 8 9 10 11 12 13 14 15; do ls $H/A-L$L-u0.json >/dev/null 2>&1 || continue; node lab/port/ask-read.js $H/[AB]-L$L-*.json | sed "s/^/L$L /" >> $O/trend.txt; done
# the registered rulers at leg 15, as at leg 5
node lab/port/out-717/N5/chance.js $S > $O/chance-leg15.txt & node lab/port/out-721/grades.js $S > $O/grades15.txt &
REF=$H/start REFPRE=B-L10- node lab/port/out-720/N6/fixed.js $S > $O/fixed15.txt & node lab/port/out-724/room.js $S > $O/room15.txt; node lab/port/out-704/asksize.js $S > $O/size15.txt; wait
: > $O/cost15.txt; for f in $H/[AB]-L15-*.json; do F=$f INDEX=$( [[ $(basename $f) == A-* ]] && echo lab/port/out-727/x-A.html || echo lab/port/out-727/x-C.html ) TICKS=400 TASKS=1 TASK_N0=8 TASK_NMAX=8 timeout 900 node lab/port/ask-cost.js >> $O/cost15.txt 2>&1; done
echo read15 done
