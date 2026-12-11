#!/bin/bash
# #548 run by the measuring session: a mature restart of #560's field as saved at the end of leg 22 (frozen copy in /home/user/m548),
# alone, 1,300 s, on the night's own port (its IndexedDB is keyed by origin). ARM=A (67df2d178ddb, TASK_PAYS 128) or B (255).
#   NAME=a1 ARM=A lab/port/mature560.sh
cd "$(dirname "$0")/../.."; NAME=${NAME:?}; ARM=${ARM:?}; M=/home/user/m548; OUT=lab/port/out-m548; mkdir -p $OUT; P=/home/user/mr548-$NAME
rm -rf $P && mkdir -p $P && cp -r $M/profile-ln12 $P/ && cp $M/ln12.chain.json $OUT/$NAME.chain.json && cp $M/ln12.chain.json.bin $OUT/$NAME.chain.json.bin
uname -r > $OUT/$NAME.host
UNION=bits PORT=8961 PROFILE=$P/profile-ln12 CHAIN=$OUT/$NAME.chain.json ENGINE=$M/engine$ARM.html SECS=1300 EVERY=60 OUT=$OUT/$NAME.jsonl node lab/port/field-rate.js > $OUT/$NAME.log 2>&1
rm -rf $P $OUT/$NAME.chain.json $OUT/$NAME.chain.json.bin; echo done > $OUT/$NAME.done
