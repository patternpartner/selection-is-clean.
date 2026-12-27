#!/bin/bash
# #832 N13 (measuring session), after read5.sh: ask-cost.js on xB2 for B's leg-5 saves, and samecheck xB vs xB2 on one save (engine session's request 10:49 UTC)
cd /home/user/selection-is-clean. || exit 1; H=/home/user/n731; O=lab/port/out-731/N13
: > $O/cost-xB2.txt; for f in $H/B-L5-*.json; do F=$f INDEX=lab/port/out-731/xB2.html TICKS=400 TASKS=1 TASK_N0=8 TASK_NMAX=8 timeout 900 node lab/port/ask-cost.js >> $O/cost-xB2.txt 2>&1; done
TASKS=1 TASK_N0=8 TASK_NMAX=8 T=300 timeout 1500 node lab/port/out-728/samecheck.js $H/B-L5-u1.json lab/port/out-731/xB.html lab/port/out-731/xB2.html 2>&1 | grep -v "^\s\+[0-9'\[,]" | tail -4 > $O/samecheck-xB2.txt
echo extra done
