#!/bin/bash
# #833 (measuring session), part 2: cost on each arm's engine (xA, xB2) and ask-save size at leg 12
cd /home/user/selection-is-clean. || exit 1; H=/home/user/n731; O=lab/port/out-731/N13
node lab/port/out-704/asksize.js $H/[AB]-L12-*.json > $O/size12.txt
: > $O/cost12.txt; for f in $H/[AB]-L12-*.json; do F=$f INDEX=$( [[ $(basename $f) == A-* ]] && echo lab/port/out-731/xA.html || echo lab/port/out-731/xB2.html ) TICKS=400 TASKS=1 TASK_N0=8 TASK_NMAX=8 timeout 900 node lab/port/ask-cost.js >> $O/cost12.txt 2>&1; done
echo read12b done
