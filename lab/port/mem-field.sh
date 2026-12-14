#!/bin/bash
# A field's renderer memory over time: OUT prefix, HASH, SECS. Writes $OUT.mem (time, largest renderer MB, all chrome MB) and $OUT.jsonl.
#   OUT=lab/port/out-phone603/l0 HASH='#layers=0' SECS=1440 lab/port/mem-field.sh
OUT=${OUT:?}; SECS=${SECS:-1440}
(while true; do ps -eo rss,args | awk -v t=$(date +%s) '/chrom/ && !/awk/ { tot+=$1; if ($0 ~ /--type=renderer/ && $1>mx) mx=$1 } END { printf "%d %d %d\n", t, mx/1024, tot/1024 }' >> $OUT.mem; sleep 60; done) & W=$!
OUT=$OUT.jsonl SECS=$SECS EVERY=${EVERY:-120} HASH="$HASH" timeout $((SECS+120)) node lab/port/field-rate.js > $OUT.log 2>&1
kill $W; tail -3 $OUT.mem; touch $OUT.done
