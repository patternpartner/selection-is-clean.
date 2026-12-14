#!/bin/bash
# #568 (the engine session's #603 timing check, run by the measuring session): a mature restart of #565's end state
# (/home/user/night12/profile-ln14 + out-long/ln14 union, frozen copy in /home/user/m603), alone, 1,300 s, port 8961.
# ARM=A (582899ec3ef0, main) or B (3a56f626dd42, #603's byte-identical speed-ups). Order A B B A B A.
#   NAME=a1 ARM=A lab/port/mature603.sh
cd "$(dirname "$0")/../.."; NAME=${NAME:?}; ARM=${ARM:?}; M=/home/user/m603; OUT=lab/port/out-m603; mkdir -p $OUT; P=/home/user/mr603-$NAME
rm -rf $P && mkdir -p $P && cp -r $M/profile-ln14 $P/ && cp $M/ln14.chain.json $OUT/$NAME.chain.json && cp $M/ln14.chain.json.bin $OUT/$NAME.chain.json.bin
echo "$(date -u +%FT%T) $(uname -r) $(lscpu | grep 'Model name' | sed 's/  */ /g') engine $(sha1sum $M/e$ARM.html | cut -c1-12)" > $OUT/$NAME.host
MAXS=1700 OUT=$OUT/$NAME.mem lab/port/memwatch.sh & mw=$!
UNION=bits PORT=8961 PROFILE=$P/profile-ln14 CHAIN=$OUT/$NAME.chain.json ENGINE=$M/e$ARM.html SECS=1300 EVERY=60 OUT=$OUT/$NAME.jsonl node lab/port/field-rate.js > $OUT/$NAME.log 2>&1
kill $mw 2>/dev/null; rm -rf $P $OUT/$NAME.chain.json $OUT/$NAME.chain.json.bin; echo done > $OUT/$NAME.done
exit 0
