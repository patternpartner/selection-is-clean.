#!/bin/bash
# #832 N13 (measuring session): read ONCE at leg 5 (out-731/decide.py 5).  bash lab/port/out-731/N13/read5.sh
cd /home/user/selection-is-clean. || exit 1; H=/home/user/n731; O=lab/port/out-731/N13; ls $O/leg5.done >/dev/null || exit 1
ls $H/[AB]-L5-*.json | OWN=0 REF=$H/start/B-L12- xargs -P4 -n1 node --max-old-space-size=3500 lab/port/ask-read.js | sort > $O/read-leg5.jsonl
node lab/port/out-704/asksize.js $H/[AB]-L5-*.json > $O/size.txt
: > $O/cost.txt; for f in $H/[AB]-L5-*.json; do F=$f INDEX=$( [[ $(basename $f) == A-* ]] && echo lab/port/out-731/xA.html || echo lab/port/out-731/xB.html ) TICKS=400 TASKS=1 TASK_N0=8 TASK_NMAX=8 timeout 900 node lab/port/ask-cost.js >> $O/cost.txt 2>&1; done
python3 lab/port/out-731/decide.py 5 $O | tee $O/decide.txt
