#!/bin/bash
# PREREG-645.md: one run per launch, skipping finished ones.
cd /home/user/selection-is-clean.; O=lab/port/out-644
for R in t-f-a1 t-f-b1 t-m-b1 t-m-a1 t-f-b2 t-f-a2 t-m-a2 t-m-b2; do [ -e $O/$R.done ] && continue
  echo "$(date -u +%FT%T) $(uname -r) $(lscpu | grep 'Model name' | sed 's/  */ /g') engine $(sha1sum engine.html | cut -c1-12)" > $O/$R.host
  ARM=${R:4:1}; H=''; [ $ARM = b ] && H='#arms=TASK_POPMAX:1200'
  case $R in
   t-m-*) P=/home/user/mr645; rm -rf $P && mkdir -p $P && cp -r /home/user/sw601/prof $P/prof
        UNION=bits PORT=8962 PROFILE=$P/prof HASH="$H" SECS=1200 EVERY=60 OUT=$O/$R.jsonl node lab/port/field-rate.js > $O/$R.log 2>&1; rm -rf $P;;
   t-f-*) UNION=bits HASH="$H" SECS=1080 EVERY=60 OUT=$O/$R.jsonl node lab/port/field-rate.js > $O/$R.log 2>&1;;
  esac
  echo done > $O/$R.done; echo "ran $R"; exit 0; done; echo ALLDONE
