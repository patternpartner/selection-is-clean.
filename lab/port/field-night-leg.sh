#!/bin/bash
# #576: ONE LEG of a fresh default field (bare link, 27 universes) through a night, alone, engine PINNED in $FZ/engine.html, port 8962,
# union as a bitmap, per-minute full samples (no JANK), legs of 1,320 s (a multiple of EVERY), reloaded each leg from the profile.
# Samples go to $FZ and are copied into out-long after each leg. Memory every 5 s. Host and engine logged per leg.
#   NAME=fn1 FZ=/home/user/night16 lab/port/field-night-leg.sh
cd "$(dirname "$0")/../.."; NAME=${NAME:?}; FZ=${FZ:?}; OUT=lab/port/out-long; mkdir -p $OUT; S=${SECS:-1320}
L=$(( $( [ -f $OUT/$NAME.chain.json ] && node -e 'console.log(JSON.parse(require("fs").readFileSync(process.argv[1],"utf8")).legs|0)' $OUT/$NAME.chain.json || echo 0) + 1 ))
echo "leg $L $(date -u +%FT%T) $(uname -r) $(lscpu | grep 'Model name' | sed 's/  */ /g') engine $(sha1sum $FZ/engine.html | cut -c1-12)" >> $OUT/$NAME.host
OUT=$OUT/$NAME-leg$L.mem MAXS=$((S+500)) lab/port/memwatch.sh & m=$!
UNION=bits PORT=8962 PROFILE=$FZ/profile-$NAME CHAIN=$OUT/$NAME.chain.json ENGINE=$FZ/engine.html SECS=$S EVERY=60 OUT=$FZ/$NAME.jsonl node lab/port/field-rate.js > $FZ/$NAME.leg$L.log 2>&1
kill $m 2>/dev/null; cp $FZ/$NAME.jsonl $OUT/$NAME.jsonl
echo done > $OUT/$NAME-leg$L.done
exit 0
