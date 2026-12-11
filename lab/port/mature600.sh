#!/bin/bash
# #600 (PREREG-pays1023) run by the measuring session: a mature restart of #562's field as saved at the end of leg 22 (frozen in /home/user/m549),
# alone, 1,300 s, on the night's own port (its IndexedDB is keyed by origin). ARM=A (dc2054ca97d2) B (PAYS 1023) C (PAYS 1023 + NFL 20) D (GFULL 1).
#   NAME=a1 ARM=A lab/port/mature600.sh
cd "$(dirname "$0")/../.."; NAME=${NAME:?}; ARM=${ARM:?}; M=/home/user/m549; OUT=lab/port/out-m600; mkdir -p $OUT; P=/home/user/mr600-$NAME
rm -rf $P && mkdir -p $P && cp -r $M/profile-ln13 $P/ && cp $M/ln13.chain.json $OUT/$NAME.chain.json && cp $M/ln13.chain.json.bin $OUT/$NAME.chain.json.bin
uname -r > $OUT/$NAME.host
MAXS=1700 OUT=$OUT/$NAME.mem lab/port/memwatch.sh & mw=$!
UNION=bits PORT=8961 PROFILE=$P/profile-ln13 CHAIN=$OUT/$NAME.chain.json ENGINE=$M/e$ARM.html SECS=1300 EVERY=60 OUT=$OUT/$NAME.jsonl node lab/port/field-rate.js > $OUT/$NAME.log 2>&1
kill $mw 2>/dev/null; rm -rf $P $OUT/$NAME.chain.json $OUT/$NAME.chain.json.bin; echo done > $OUT/$NAME.done
