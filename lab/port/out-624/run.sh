#!/bin/bash
# #623 design pair: one run per launch, order dA dS (mature restart of /home/user/sw601/prof, alone, 1,200 s)
cd /home/user/selection-is-clean.; SP=/tmp/claude-0/-home-user-selection-is-clean-/245bba00-0b32-5a6e-8b3c-bdfc25ea66a6/scratchpad/e624; O=lab/port/out-624
for R in ${RUNS:-dA dS}; do [ -e $O/$R.done ] && continue; ARM=${R:1:1}
  (lscpu | grep 'Model name'; uname -r) > $O/$R.host; rm -f $O/$R.jsonl
  if [[ $R == q* ]]; then HASH='#long' SECS=1200 EVERY=60 ENGINE=$SP/x-$ARM.html OUT=$O/$R.jsonl node lab/port/field-rate.js > $O/$R.log 2>&1
  else P=/home/user/mr624-$R; rm -rf $P && mkdir -p $P && cp -r /home/user/sw601/prof $P/prof
    UNION=bits PORT=8962 PROFILE=$P/prof ENGINE=$SP/x-$ARM.html SECS=1200 EVERY=60 OUT=$O/$R.jsonl node lab/port/field-rate.js > $O/$R.log 2>&1; rm -rf $P; fi
  echo done > $O/$R.done; exit 0; done; echo ALLDONE
