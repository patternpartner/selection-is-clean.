#!/bin/bash
# #499: A MATURE-FIELD RESTART. Copies #493's saved field (132 minutes of today's world, /home/user/lf493-prof) and its union, and runs
# it alone for SECS under the engine given (ENGINE, default the repo's), so arms start from the same mature state. The measure is
# new distinct functions after the first sample (the union starts at #493's 100-minute chain, so the first sample also takes in
# what #493's last two partial legs found).   NAME=a1 [ENGINE=path] [SECS=1200] lab/port/mature-run.sh
cd "$(dirname "$0")/../.."; NAME=${NAME:?}; OUT=lab/port/out-mature; mkdir -p $OUT; P=/home/user/mr-$NAME
rm -rf $P && cp -r /home/user/lf493-prof $P && cp lab/port/out-long/lf493.chain.json $OUT/$NAME.chain.json && cp lab/port/out-long/lf493.chain.json.bin $OUT/$NAME.chain.json.bin
PORT=8943 PROFILE=$P/profile-lf493 CHAIN=$OUT/$NAME.chain.json SECS=${SECS:-1200} EVERY=60 OUT=$OUT/$NAME.jsonl node lab/port/field-rate.js > $OUT/$NAME.log 2>&1
rm -rf $P $OUT/$NAME.chain.json.bin; echo done > $OUT/$NAME.done
node -e 'const L=require("fs").readFileSync(process.argv[1],"utf8").trim().split("\n").map(JSON.parse).filter(r=>r.F!==undefined);const a=L[0],z=L[L.length-1];console.log(process.argv[1],"new after first sample",z.F-a.F,"ticks",z.K-a.K,"open",JSON.stringify(a.OPEN.n),"->",JSON.stringify(z.OPEN.n))' $OUT/$NAME.jsonl
