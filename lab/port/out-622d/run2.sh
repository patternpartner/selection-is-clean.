#!/bin/bash
# Amendment 2: one run per launch, within-host pairs; a pair split across hosts is discarded and rerun
cd /home/user/selection-is-clean.; SP=/tmp/claude-0/-home-user-selection-is-clean-/245bba00-0b32-5a6e-8b3c-bdfc25ea66a6/scratchpad/e621; O=lab/port/out-622d
H=$( (lscpu | grep 'Model name'; uname -r) )
for PR in "pA1 pC1" "pC2 pA2" "pA3 pC3" "qA1 qC1" "qC2 qA2"; do set -- $PR
  if [ -e $O/$1.done ] && [ -e $O/$2.done ]; then continue; fi
  if [ -e $O/$1.done ] && [ "$(cat $O/$1.host)" != "$H" ]; then mkdir -p $O/split; mv $O/$1.* $O/split/; fi
  for R in $1 $2; do [ -e $O/$R.done ] && continue
    ARM=${R:1:1}; echo "$H" > $O/$R.host; rm -f $O/$R.jsonl
    if [[ $R == q* ]]; then HASH='#long' SECS=1200 EVERY=60 ENGINE=$SP/x-$ARM.html OUT=$O/$R.jsonl node lab/port/field-rate.js > $O/$R.log 2>&1
    else P=/home/user/mr622d-$R; rm -rf $P && mkdir -p $P && cp -r /home/user/sw601/prof $P/prof
      UNION=bits PORT=8962 PROFILE=$P/prof ENGINE=$SP/x-$ARM.html SECS=1200 EVERY=60 OUT=$O/$R.jsonl node lab/port/field-rate.js > $O/$R.log 2>&1; rm -rf $P; fi
    echo done > $O/$R.done; exit 0; done; done; echo ALLDONE
