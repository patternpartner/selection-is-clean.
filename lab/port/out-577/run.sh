#!/bin/bash
# #577: one leg of the chained shuffle control. Order A1 B1 B2 A2 A3 B3; each run starts the next leg in that order that has no .done.
cd /home/user/selection-is-clean.; O=lab/port/out-577; E=/home/user/sh577/engine.html
for X in A1 B1 B2 A2 A3 B3; do [ -e $O/$X.done ] && continue; R=${X:0:1}; P=/home/user/sh577/$R
  [ -d $P/prof ] || { mkdir -p $P && cp -r /home/user/night16/profile-fn1 $P/prof; }
  H=''; [ $R = B ] && H='#arms=TASK_SHUFFLE:1'
  echo "$X $(date -u +%FT%T) $(uname -r) $(lscpu | grep 'Model name' | sed 's/  */ /g') engine $(sha1sum $E | cut -c1-12) hash $H" >> $O/host.log
  OUT=$O/$X.mem MAXS=1820 lab/port/memwatch.sh & m=$!
  UNION=bits PORT=8962 PROFILE=$P/prof ENGINE=$E HASH="$H" SECS=1320 EVERY=60 OUT=$O/$X.jsonl node lab/port/field-rate.js > $O/$X.log 2>&1
  kill $m 2>/dev/null; echo done > $O/$X.done; echo "ran $X"; exit 0; done; echo ALLDONE
