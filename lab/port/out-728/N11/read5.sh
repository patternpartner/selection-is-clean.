#!/bin/bash
# #728 N11 (measuring session): read ONCE at leg 5 (out-728/decide.py 5).  bash lab/port/out-728/N11/read5.sh
cd /home/user/selection-is-clean. || exit 1; H=/home/user/n728; O=lab/port/out-728/N11; ls $O/leg5.done >/dev/null || exit 1
REF=$H/start/B-L15- node lab/port/ask-read.js $H/[AB]-L5-*.json > $O/read-leg5.jsonl
node lab/port/out-704/asksize.js $H/[AB]-L5-*.json > $O/size.txt
: > $O/cost.txt; for f in $H/[AB]-L5-*.json; do F=$f INDEX=$( [[ $(basename $f) == A-* ]] && echo lab/port/out-728/xg-A.html || echo lab/port/out-728/xg-B.html ) TICKS=400 TASKS=1 TASK_N0=8 TASK_NMAX=8 timeout 900 node lab/port/ask-cost.js >> $O/cost.txt 2>&1; done
python3 lab/port/out-728/decide.py 5 $O | tee $O/decide.txt
