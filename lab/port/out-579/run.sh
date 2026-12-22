#!/bin/bash
# #579: one leg extending #578's chains (A: TASK_PUB 0, B: 2) with HIST=1. Order A4 B4 B5 A5 A6 B6; each run starts the next leg with no .done.
cd /home/user/selection-is-clean.; O=lab/port/out-579; M=/home/user/ph578
for X in A4 B4 B5 A5 A6 B6; do [ -e $O/$X.done ] && continue; R=${X:0:1}; P=$M/$R
  [ -d $P/prof ] || { echo "no chain $P"; exit 1; }
  echo "$X $(date -u +%FT%T) $(uname -r) $(lscpu | grep 'Model name' | sed 's/  */ /g') engine $(sha1sum $M/e$R.html | cut -c1-12)" >> $O/host.log
  OUT=$O/$X.mem MAXS=1800 lab/port/memwatch.sh & m=$!
  taskset -c 0,1 env PORT=8971 PROFILE=$P/prof ENGINE=$M/e$R.html SECS=1320 EVERY=60 JANK=1 HIST=1 DEVMEM=4 HASH='#long' OUT=$O/$X.jsonl node lab/port/field-rate.js > $O/$X.log 2>&1
  kill $m 2>/dev/null; echo done > $O/$X.done; echo "ran $X"; exit 0; done; echo ALLDONE
