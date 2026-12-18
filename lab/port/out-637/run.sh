#!/bin/bash
cd /home/user/selection-is-clean.; O=lab/port/out-637
for R in A B; do [ -e $O/$R.done ] && continue; P=/home/user/mr637-$R; rm -rf $P && mkdir -p $P && cp -r /home/user/sw601/prof $P/prof
  H=''; [ $R = B ] && H='#arms=TASK_SHUFFLE:1'
  echo "$(date -u +%FT%T) $(uname -r) $(lscpu | grep 'Model name' | sed 's/  */ /g') engine $(sha1sum engine.html | cut -c1-12) hash $H" > $O/$R.host
  UNION=bits PORT=8962 PROFILE=$P/prof HASH="$H" SECS=1200 EVERY=60 OUT=$O/$R.jsonl node lab/port/field-rate.js > $O/$R.log 2>&1
  rm -rf $P; echo done > $O/$R.done; echo "ran $R"; exit 0; done; echo ALLDONE
