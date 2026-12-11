#!/bin/bash
# #566 (PREREG-swap, run by the measuring session): one leg of a 4-leg CHAIN restarted from #565's end state (frozen in /home/user/m566).
# Leg 1 copies the frozen profile and union; legs 2-4 reload what the last leg left. One leg per call (each fits the 30-minute job limit).
#   NAME=a1 ARM=A lab/port/chain566.sh      (call four times; it runs the next leg each time)
cd "$(dirname "$0")/../.."; NAME=${NAME:?}; ARM=${ARM:?}; M=/home/user/m566; OUT=${DIR:-lab/port/out-m566}; mkdir -p $OUT; P=/home/user/cr566-$NAME
L=$(( $(ls $OUT/$NAME.leg*.done 2>/dev/null | wc -l) + 1 )); [ $L -gt 4 ] && { echo "chain $NAME done"; exit 0; }
if [ $L = 1 ]; then rm -rf $P && mkdir -p $P && cp -r $M/profile-ln14 $P/ && cp $M/ln14.chain.json $OUT/$NAME.chain.json && cp $M/ln14.chain.json.bin $OUT/$NAME.chain.json.bin; fi
echo "leg $L $(date -u +%FT%T) $(uname -r) $(lscpu | grep 'Model name' | sed 's/  */ /g')" >> $OUT/$NAME.host
MAXS=1700 OUT=$OUT/$NAME.leg$L.mem lab/port/memwatch.sh & mw=$!
UNION=bits PORT=8961 PROFILE=$P/profile-ln14 CHAIN=$OUT/$NAME.chain.json ENGINE=$M/e$ARM.html SECS=1300 EVERY=60 OUT=$OUT/$NAME.jsonl node lab/port/field-rate.js > $OUT/$NAME.leg$L.log 2>&1
kill $mw 2>/dev/null; echo done > $OUT/$NAME.leg$L.done
[ $L = 4 ] && rm -rf $P $OUT/$NAME.chain.json $OUT/$NAME.chain.json.bin
exit 0
