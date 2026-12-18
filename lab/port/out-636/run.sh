#!/bin/bash
# #636: one run of the set (skips finished ones; one run per launch so each fits a 30-minute job).   lab/port/out-636/run.sh
cd /home/user/selection-is-clean.; O=lab/port/out-636
for R in a1 b1 b2 a2; do [ -e $O/$R.done ] && continue
  case $R in a*) H='#long';; b*) H='#n=2,layers=0,nocollearn,arms=TASK_NMAX:12';; esac
  echo "$(date -u +%FT%T) $(uname -r) $(lscpu | grep 'Model name' | sed 's/  */ /g') engine $(sha1sum engine.html | cut -c1-12) hash $H" > $O/$R.host
  OUT=$O/$R.mem MAXS=1700 lab/port/memwatch.sh & m=$!
  taskset -c 0,1 env SECS=1500 EVERY=60 JANK=1 DEVMEM=4 HASH="$H" OUT=$O/$R.jsonl node lab/port/field-rate.js > $O/$R.log 2>&1
  kill $m 2>/dev/null; echo done > $O/$R.done; echo "ran $R"; exit 0; done; echo ALLDONE
