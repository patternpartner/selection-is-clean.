#!/bin/bash
# #578 (#640's phone part): one leg of the phone world (#long) over chained legs, TASK_PUB 0 (A) against 2 (B), from copies of #574's end
# state (/home/user/pnight4/profile-pn4, 3 universes at 8 inputs). Emulated as #571 (2 cores, DEVMEM=4, JANK=1), port 8971 (the state's
# origin), 1,320 s, no chain. Order A1 B1 B2 A2 A3 B3; each run starts the next leg with no .done.
cd /home/user/selection-is-clean.; O=lab/port/out-578; M=/home/user/ph578
for X in A1 B1 B2 A2 A3 B3; do [ -e $O/$X.done ] && continue; R=${X:0:1}; P=$M/$R
  [ -d $P/prof ] || { mkdir -p $P && cp -a /home/user/pnight4/profile-pn4 $P/prof; }
  echo "$X $(date -u +%FT%T) $(uname -r) $(lscpu | grep 'Model name' | sed 's/  */ /g') engine $(sha1sum $M/e$R.html | cut -c1-12)" >> $O/host.log
  OUT=$O/$X.mem MAXS=1800 lab/port/memwatch.sh & m=$!
  taskset -c 0,1 env PORT=8971 PROFILE=$P/prof ENGINE=$M/e$R.html SECS=1320 EVERY=60 JANK=1 DEVMEM=4 HASH='#long' OUT=$O/$X.jsonl node lab/port/field-rate.js > $O/$X.log 2>&1
  kill $m 2>/dev/null; echo done > $O/$X.done; echo "ran $X"; exit 0; done; echo ALLDONE
