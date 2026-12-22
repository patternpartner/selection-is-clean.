#!/bin/bash
cd /home/user/selection-is-clean.; O=lab/port/out-638; SP=/tmp/claude-0/-home-user-selection-is-clean-/245bba00-0b32-5a6e-8b3c-bdfc25ea66a6/scratchpad/e638
for R in A B; do [ -e $O/$R.done ] && continue; P=/home/user/mr638-$R; rm -rf $P && cp -a /home/user/ph-prof $P
  echo "$(date -u +%FT%T) $(uname -r) $(lscpu | grep 'Model name' | sed 's/  */ /g') engine $(sha1sum $SP/x-$R.html | cut -c1-12)" > $O/$R.host
  taskset -c 0,1 env PORT=8962 PROFILE=$P ENGINE=$SP/x-$R.html HASH='#long' DEVMEM=4 SECS=1200 EVERY=60 OUT=$O/$R.jsonl node lab/port/field-rate.js > $O/$R.log 2>&1
  rm -rf $P; echo done > $O/$R.done; echo "ran $R"; exit 0; done; echo ALLDONE
