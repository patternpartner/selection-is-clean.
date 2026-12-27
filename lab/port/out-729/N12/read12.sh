#!/bin/bash
# #831 (measuring session): N12 read ONCE at leg 12.  bash lab/port/out-729/N12/read12.sh
cd /home/user/selection-is-clean. || exit 1; H=/home/user/n729; O=lab/port/out-729/N12; ls $O/leg12.done >/dev/null || exit 1
: > $O/trend831.jsonl
REF=$H/start/A-L5- node lab/port/ask-read.js $H/start/A-L5-*.json | sed 's/^/{"leg":0,"r":/; s/$/}/' >> $O/trend831.jsonl
for L in 4 5 6 7 8 9 10 11 12; do REF=$H/start/A-L5- node lab/port/ask-read.js $H/[AB]-L$L-*.json | sed "s/^/{\"leg\":$L,\"r\":/; s/\$/}/" >> $O/trend831.jsonl; done
node lab/port/out-704/asksize.js $H/[AB]-L12-*.json > $O/size12.txt
: > $O/cost12.txt; for f in $H/[AB]-L12-*.json; do F=$f INDEX=$( [[ $(basename $f) == A-* ]] && echo lab/port/out-729/y8-A.html || echo lab/port/out-729/y8-B.html ) TICKS=400 TASKS=1 TASK_N0=8 TASK_NMAX=8 timeout 900 node lab/port/ask-cost.js >> $O/cost12.txt 2>&1; done
echo read12 done
