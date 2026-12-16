#!/bin/bash
# one run per launch, the next not done in the registered order
cd /home/user/selection-is-clean.; SP=/tmp/claude-0/-home-user-selection-is-clean-/245bba00-0b32-5a6e-8b3c-bdfc25ea66a6/scratchpad/e621; O=lab/port/out-622d
for R in A2h C2h C3h A3h C4h A4h LA1h LC1h LC2h LA2h; do [ -e $O/$R.done ] && continue
  ARM=${R//[0-9Lh]/}; (lscpu | grep 'Model name'; uname -r) > $O/$R.host; rm -f $O/$R.jsonl
  if [[ $R == L* ]]; then HASH='#long' SECS=1200 EVERY=60 ENGINE=$SP/x-$ARM.html OUT=$O/$R.jsonl node lab/port/field-rate.js > $O/$R.log 2>&1
  else P=/home/user/mr622d-$R; rm -rf $P && mkdir -p $P && cp -r /home/user/sw601/prof $P/prof
    UNION=bits PORT=8962 PROFILE=$P/prof ENGINE=$SP/x-$ARM.html SECS=1200 EVERY=60 OUT=$O/$R.jsonl node lab/port/field-rate.js > $O/$R.log 2>&1; rm -rf $P; fi
  echo done > $O/$R.done; exit 0; done; echo ALLDONE
