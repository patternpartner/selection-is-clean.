#!/bin/bash
# PREREG-644.md decision set: one run per launch, skipping finished ones.
cd /home/user/selection-is-clean.; O=lab/port/out-644; X=/tmp/claude-0/-home-user-selection-is-clean-/245bba00-0b32-5a6e-8b3c-bdfc25ea66a6/scratchpad/e644/x-C.html
for R in s-m-a1 s-m-b1 s-m-b2 s-m-a2 s-p-b1 s-p-a1 s-p-a2 s-p-b2 s-f-a1 s-f-b1 s-f-b2 s-f-a2; do [ -e $O/$R.done ] && continue
  echo "$(date -u +%FT%T) $(uname -r) $(lscpu | grep 'Model name' | sed 's/  */ /g') engine $(sha1sum engine.html | cut -c1-12) B=$(sha1sum $X | cut -c1-12)" > $O/$R.host
  ARM=${R:4:1}
  case $R in
   s-m-*) H=''; [ $ARM = b ] && H='#arms=TASK_POPMAX:1200'; P=/home/user/mr644; rm -rf $P && mkdir -p $P && cp -r /home/user/sw601/prof $P/prof
        UNION=bits PORT=8962 PROFILE=$P/prof HASH="$H" SECS=1200 EVERY=60 OUT=$O/$R.jsonl node lab/port/field-rate.js > $O/$R.log 2>&1; rm -rf $P;;
   s-p-*) E=''; [ $ARM = b ] && E=$X; P=/home/user/ph644; rm -rf $P && mkdir -p $P && cp -r /home/user/ph-prof $P/prof
        taskset -c 0,1 env ENGINE=$E UNION=bits PORT=8962 PROFILE=$P/prof HASH='#long' DEVMEM=4 SECS=1200 EVERY=60 OUT=$O/$R.jsonl node lab/port/field-rate.js > $O/$R.log 2>&1; rm -rf $P;;
   s-f-*) H=''; [ $ARM = b ] && H='#arms=TASK_POPMAX:1200'
        UNION=bits HASH="$H" SECS=1080 EVERY=60 OUT=$O/$R.jsonl node lab/port/field-rate.js > $O/$R.log 2>&1;;
  esac
  echo done > $O/$R.done; echo "ran $R"; exit 0; done; echo ALLDONE
