#!/bin/bash
# #500: every 5 s, the resident memory (MB) of the largest chrome processes and the total, until no chrome process is left
# (after having seen one) or MAXS seconds pass.   OUT=file [MAXS=1500] lab/port/memwatch.sh
OUT=${OUT:?}; MAXS=${MAXS:-1500}; seen=0; t0=$(date +%s); : > $OUT
while true; do now=$(($(date +%s)-t0)); [ $now -gt $MAXS ] && break
  L=$(ps -eo rss,args --sort=-rss | grep -E "[c]hrom" | head -6 | awk '{t=$2; for(i=3;i<=NF;i++) if($i ~ /--type=/){t=$i} printf "%d:%s ", $1/1024, t}')
  T=$(ps -eo rss,args | grep -E "[c]hrom" | awk '{s+=$1} END{print int(s/1024)}')
  if [ -n "$L" ]; then seen=1; echo "$now total=$T $L" >> $OUT; elif [ $seen = 1 ]; then echo "$now gone" >> $OUT; break; fi
  sleep 5; done
