#!/bin/bash
# Amendment 2: one run per launch, within-host pairs; a pair split across hosts is discarded and rerun
cd /home/user/selection-is-clean.; SP=/tmp/claude-0/-home-user-selection-is-clean-/245bba00-0b32-5a6e-8b3c-bdfc25ea66a6/scratchpad/e628; O=lab/port/out-628
H=$( (lscpu | grep 'Model name'; uname -r) )
for PR in "fA1 fK1" "fK2 fA2" "fA3 fK3" "lA1 lK1" "lK2 lA2"; do set -- $PR
  if [ -e $O/$1.done ] && [ -e $O/$2.done ]; then continue; fi
  if [ -e $O/$1.done ] && [ "$(cat $O/$1.host)" != "$H" ]; then mkdir -p $O/split; mv $O/$1.* $O/split/; fi
  for R in $1 $2; do [ -e $O/$R.done ] && continue
    ARM=${R:1:1}; echo "$H" > $O/$R.host; rm -f $O/$R.jsonl
    HS=''; [[ $R == l* ]] && HS='#long'
    HASH="$HS" SECS=1200 EVERY=60 ENGINE=$SP/x-$ARM.html OUT=$O/$R.jsonl node lab/port/field-rate.js > $O/$R.log 2>&1
    echo done > $O/$R.done; exit 0; done; done; echo ALLDONE
