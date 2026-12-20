#!/bin/bash
# #639 design pair: a fresh default field (bare link) against #arms=TASK_PUB:2, 1,200 s each, alone. One run per launch.
cd /home/user/selection-is-clean.; O=lab/port/out-639
for R in da db; do [ -e $O/$R.done ] && continue
  case $R in da) H='';; db) H='#arms=TASK_PUB:2';; esac
  echo "$(date -u +%FT%T) $(uname -r) $(lscpu | grep 'Model name' | sed 's/  */ /g') engine $(sha1sum engine.html | cut -c1-12) hash $H" > $O/$R.host
  SECS=1200 EVERY=60 HASH="$H" OUT=$O/$R.jsonl node lab/port/field-rate.js > $O/$R.log 2>&1
  echo done > $O/$R.done; echo "ran $R"; exit 0; done; echo ALLDONE
