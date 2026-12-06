#!/bin/bash
# #551: ONE LEG of a long field alone, engine PINNED ($FZ/engine.html), memory logged, a .done per leg. Run again for the next leg.
#   NAME=ln1 FZ=/home/user/night lab/port/night-leg.sh
cd "$(dirname "$0")/../.."; NAME=${NAME:?}; FZ=${FZ:?}; OUT=lab/port/out-long; mkdir -p $OUT; S=${SECS:-1300}
L=$(( $( [ -f $OUT/$NAME.chain.json ] && node -e 'console.log(JSON.parse(require("fs").readFileSync(process.argv[1],"utf8")).legs|0)' $OUT/$NAME.chain.json || echo 0) + 1 ))
OUT=$OUT/$NAME-leg$L.mem MAXS=$((S+400)) lab/port/memwatch.sh & m=$!
PORT=8961 PROFILE=$FZ/profile-$NAME CHAIN=$OUT/$NAME.chain.json ENGINE=$FZ/engine.html SECS=$S EVERY=60 OUT=$OUT/$NAME.jsonl node lab/port/field-rate.js > $OUT/$NAME.leg$L.log 2>&1
kill $m 2>/dev/null
node -e 'const c=JSON.parse(require("fs").readFileSync(process.argv[1],"utf8"));console.log("legs",c.legs,"elapsed",c.elapsed,"F",c.n)' $OUT/$NAME.chain.json
echo done > $OUT/$NAME-leg$L.done
