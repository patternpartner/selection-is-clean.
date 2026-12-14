#!/bin/bash
# #569 (the engine session's #605 timing check, run by the measuring session): a mature restart of #565's end state
# (/home/user/night12/profile-ln14 + out-long/ln14 union, frozen copy in /home/user/m605), alone, 1,300 s, port 8961.
# ARM=A (10a7c70958f4, main) or B (b9e7b2bbe71e, #605: TypedArray copies). Order A B B A B A.
#   NAME=a1 ARM=A lab/port/mature605.sh
cd "$(dirname "$0")/../.."; NAME=${NAME:?}; ARM=${ARM:?}; M=/home/user/m605; OUT=lab/port/out-m605; mkdir -p $OUT; P=/home/user/mr605-$NAME
rm -rf $P && mkdir -p $P && cp -r $M/profile-ln14 $P/ && cp $M/ln14.chain.json $OUT/$NAME.chain.json && cp $M/ln14.chain.json.bin $OUT/$NAME.chain.json.bin
echo "$(date -u +%FT%T) $(uname -r) $(lscpu | grep 'Model name' | sed 's/  */ /g') engine $(sha1sum $M/e$ARM.html | cut -c1-12)" > $OUT/$NAME.host
MAXS=1700 OUT=$OUT/$NAME.mem lab/port/memwatch.sh & mw=$!
UNION=bits PORT=8961 PROFILE=$P/profile-ln14 CHAIN=$OUT/$NAME.chain.json ENGINE=$M/e$ARM.html SECS=1300 EVERY=60 OUT=$OUT/$NAME.jsonl node lab/port/field-rate.js > $OUT/$NAME.log 2>&1
kill $mw 2>/dev/null; rm -rf $P $OUT/$NAME.chain.json $OUT/$NAME.chain.json.bin; echo done > $OUT/$NAME.done
exit 0
