#!/bin/bash
# #835 N15 (measuring session): read ONCE at leg 5 with ask-read.js and decide2.py from the engine branch, REF = the common start's saves
cd /home/user/selection-is-clean. || exit 1; H=/home/user/n735; O=lab/port/out-733/N15; ls $O/leg5.done >/dev/null || exit 1
ls $H/[AB]-L5-*.json | OWN=0 REF=$H/start/S- xargs -P4 -n1 node --max-old-space-size=3500 lab/port/ask-read.js | sort > $O/read-leg5.jsonl
node lab/port/out-704/asksize.js $H/[AB]-L5-*.json > $O/size.txt
: > $O/cost.txt; for f in $H/[AB]-L5-*.json; do F=$f INDEX=$( [[ $(basename $f) == A-* ]] && echo lab/port/out-733/xA.html || echo lab/port/out-733/xD.html ) TICKS=400 TASKS=1 TASK_N0=8 TASK_NMAX=8 timeout 900 node lab/port/ask-cost.js >> $O/cost.txt 2>&1; done
python3 lab/port/out-733/decide2.py 5 $O | tee $O/decide.txt
