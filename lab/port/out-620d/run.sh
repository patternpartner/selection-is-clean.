#!/bin/bash
# one run per launch: the next not done in the registered order
cd /home/user/selection-is-clean.; SP=/tmp/claude-0/-home-user-selection-is-clean-/245bba00-0b32-5a6e-8b3c-bdfc25ea66a6/scratchpad/e620; O=lab/port/out-620d
for R in A1 B1 B2 A2 B3 A3 A4 B4 LA1 LB1 LB2 LA2; do [ -e $O/$R.done ] && continue
  ARM=${R//[0-9L]/}; H=''; [[ $R == L* ]] && H='#long'
  rm -f $O/$R.jsonl; (lscpu | grep 'Model name'; uname -r) > $O/$R.host
  HASH="$H" SECS=1200 EVERY=60 ENGINE=$SP/f-$ARM.html OUT=$O/$R.jsonl node lab/port/field-rate.js > $O/$R.log 2>&1 && echo done > $O/$R.done
  exit 0; done; echo ALLDONE
