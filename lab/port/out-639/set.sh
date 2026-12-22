#!/bin/bash
# #639 decision set (PREREG.md): one run per launch, skipping finished ones.
cd /home/user/selection-is-clean.; O=lab/port/out-639; X=/tmp/claude-0/-home-user-selection-is-clean-/245bba00-0b32-5a6e-8b3c-bdfc25ea66a6/scratchpad/e639/x-B.html
for R in m-a1 m-b1 m-b2 m-a2 m-a3 m-b3 p-a p-b f-a1 f-b1 f-b2 f-a2; do [ -e $O/$R.done ] && continue
  echo "$(date -u +%FT%T) $(uname -r) $(lscpu | grep 'Model name' | sed 's/  */ /g') engine $(sha1sum engine.html | cut -c1-12)" > $O/$R.host
  case $R in
   m-*) H=''; [ ${R:2:1} = b ] && H='#arms=TASK_PUB:2'; P=/home/user/mr639; rm -rf $P && mkdir -p $P && cp -r /home/user/sw601/prof $P/prof
        UNION=bits PORT=8962 PROFILE=$P/prof HASH="$H" SECS=1200 EVERY=60 OUT=$O/$R.jsonl node lab/port/field-rate.js > $O/$R.log 2>&1; rm -rf $P;;
   p-*) E=''; [ $R = p-b ] && E=$X; P=/home/user/ph639; rm -rf $P && mkdir -p $P && cp -r /home/user/ph-prof $P/prof
        taskset -c 0,1 env ENGINE=$E UNION=bits PORT=8962 PROFILE=$P/prof HASH='#long' DEVMEM=4 SECS=1200 EVERY=60 OUT=$O/$R.jsonl node lab/port/field-rate.js > $O/$R.log 2>&1; rm -rf $P;;
   f-*) H=''; [ ${R:2:1} = b ] && H='#arms=TASK_PUB:2'
        UNION=bits HASH="$H" SECS=1080 EVERY=60 OUT=$O/$R.jsonl node lab/port/field-rate.js > $O/$R.log 2>&1;;
  esac
  echo done > $O/$R.done; echo "ran $R"; exit 0; done; echo ALLDONE
