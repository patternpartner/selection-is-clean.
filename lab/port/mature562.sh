#!/bin/bash
# #549 run by the measuring session: a mature restart of #562's field as saved at the end of leg 22 (frozen copy in /home/user/m549),
# alone, 1,300 s, on the night's own port (its IndexedDB is keyed by origin). ARM=A (4cf0028cd4b2, TASK_NFL 19) or B (20).
#   NAME=a1 ARM=A lab/port/mature562.sh
cd "$(dirname "$0")/../.."; NAME=${NAME:?}; ARM=${ARM:?}; M=/home/user/m549; OUT=lab/port/out-m549; mkdir -p $OUT; P=/home/user/mr549-$NAME
rm -rf $P && mkdir -p $P && cp -r $M/profile-ln13 $P/ && cp $M/ln13.chain.json $OUT/$NAME.chain.json && cp $M/ln13.chain.json.bin $OUT/$NAME.chain.json.bin
uname -r > $OUT/$NAME.host
MAXS=1700 OUT=$OUT/$NAME.mem lab/port/memwatch.sh & mw=$!
UNION=bits PORT=8961 PROFILE=$P/profile-ln13 CHAIN=$OUT/$NAME.chain.json ENGINE=$M/engine$ARM.html SECS=1300 EVERY=60 OUT=$OUT/$NAME.jsonl node lab/port/field-rate.js > $OUT/$NAME.log 2>&1
kill $mw 2>/dev/null; rm -rf $P $OUT/$NAME.chain.json $OUT/$NAME.chain.json.bin; echo done > $OUT/$NAME.done
