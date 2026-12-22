#!/bin/bash
# #571: ONE LEG of the user's phone world (#long) through a night, emulated as phone-run.sh does (browser and rig pinned to 2 cores, the page
# reporting 4 GB, the phone viewport, the freeze probe on), chained as night-leg.sh chains (reload each leg from the profile), engine PINNED
# in $FZ/engine.html, port 8971, union as a bitmap. Samples go to $FZ and are copied into out-phone at the start of the next leg.
#   NAME=pn1 FZ=/home/user/pnight lab/port/phone-night-leg.sh
cd "$(dirname "$0")/../.."; NAME=${NAME:?}; FZ=${FZ:?}; OUT=lab/port/out-phone; mkdir -p $OUT; S=${SECS:-1320}   # #571: a multiple of EVERY (60), or under JANK=1 no final full read happens and the union is never read (leg 1 lost its read this way)
[ -f $FZ/$NAME.jsonl ] && cp $FZ/$NAME.jsonl $OUT/$NAME.jsonl
L=$(( $( [ -f $OUT/$NAME.chain.json ] && node -e 'console.log(JSON.parse(require("fs").readFileSync(process.argv[1],"utf8")).legs|0)' $OUT/$NAME.chain.json || echo 0) + 1 ))
echo "leg $L $(date -u +%FT%T) $(uname -r) $(lscpu | grep 'Model name' | sed 's/  */ /g') engine $(sha1sum $FZ/engine.html | cut -c1-12)" >> $OUT/$NAME.host
OUT=$OUT/$NAME-leg$L.mem MAXS=$((S+400)) lab/port/memwatch.sh & m=$!
taskset -c ${CPU:-0,1} env UNION=bits PORT=${PORT:-8971} PROFILE=$FZ/profile-$NAME CHAIN=$OUT/$NAME.chain.json ENGINE=$FZ/engine.html SECS=$S EVERY=60 JANK=1 DEVMEM=4 HASH='#long' OUT=$FZ/$NAME.jsonl node lab/port/field-rate.js > $FZ/$NAME.leg$L.log 2>&1
kill $m 2>/dev/null; cp $FZ/$NAME.jsonl $OUT/$NAME.jsonl
echo done > $OUT/$NAME-leg$L.done
exit 0
