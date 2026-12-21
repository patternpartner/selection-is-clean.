#!/bin/bash
cd /home/user/selection-is-clean.; O=lab/port/out-646; X=/tmp/claude-0/-home-user-selection-is-clean-/245bba00-0b32-5a6e-8b3c-bdfc25ea66a6/scratchpad/e646/x-B.html
for R in a1 b1 b2 a2 b3 a3 a4 b4; do [ -e $O/$R.done ] && continue
  echo "$(date -u +%FT%T) $(uname -r) $(lscpu | grep 'Model name' | sed 's/  */ /g') engine $(sha1sum engine.html | cut -c1-12) B $(sha1sum $X | cut -c1-12)" > $O/$R.host
  E=''; [ ${R:0:1} = b ] && E=$X; P=/home/user/mr646; rm -rf $P && mkdir -p $P && cp -r /home/user/sw601/prof $P/prof
  ENGINE=$E UNION=bits PORT=8962 PROFILE=$P/prof SECS=1200 EVERY=60 OUT=$O/$R.jsonl node lab/port/field-rate.js > $O/$R.log 2>&1; rm -rf $P
  echo done > $O/$R.done; echo "ran $R"; exit 0; done; echo ALLDONE
