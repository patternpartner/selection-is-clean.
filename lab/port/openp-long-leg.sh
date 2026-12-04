#!/bin/bash
# #550: ONE LEG of a long pair, both engines PINNED (frozen copies in $FZ: engine-30.html shipped, engine-50.html the arm), so a
# default shipped meanwhile does not change a running pair. Memory logged. Run again for the next leg.
#   NAME=op1 FZ=/home/user/oplong lab/port/openp-long-leg.sh
cd "$(dirname "$0")/../.."; NAME=${NAME:?}; FZ=${FZ:?}; OUT=lab/port/out-long; mkdir -p $OUT; S=${SECS:-1300}
L=$(( $( [ -f $OUT/$NAME-30.chain.json ] && node -e 'console.log(JSON.parse(require("fs").readFileSync(process.argv[1],"utf8")).legs|0)' $OUT/$NAME-30.chain.json || echo 0) + 1 ))
OUT=$OUT/$NAME-leg$L.mem MAXS=$((S+400)) lab/port/memwatch.sh & m=$!
for a in 30 50; do PORT=$(( 8950 + a/10 )) PROFILE=$FZ/profile-$NAME-$a CHAIN=$OUT/$NAME-$a.chain.json ENGINE=$FZ/engine-$a.html SECS=$S EVERY=60 OUT=$OUT/$NAME-$a.jsonl node lab/port/field-rate.js > $OUT/$NAME-$a.leg$L.log 2>&1 & eval p$a=\$!; done
wait $p30; wait $p50; kill $m 2>/dev/null
for a in 30 50; do node -e 'const c=JSON.parse(require("fs").readFileSync(process.argv[1],"utf8"));console.log(process.argv[2],"legs",c.legs,"elapsed",c.elapsed,"F",c.n)' $OUT/$NAME-$a.chain.json $a; done
echo done > $OUT/$NAME-leg$L.done
