#!/bin/bash
# #575: ONE mature restart of the phone world (#long) from a frozen end state, emulated as phone-run.sh does (browser and rig on 2
# cores, DEVMEM=4, 412x915, JANK=1), on port 8971 (the states' origin), 1,500 s, no union chain (S = n - boot is the measure).
#   NAME=s3a1 STATE=S3 ARM=A lab/port/phone-restart.sh      (states and engines in /home/user/m629: S3, S4, eA.html, eB.html)
cd "$(dirname "$0")/../.."; NAME=${NAME:?}; STATE=${STATE:?}; ARM=${ARM:?}; M=/home/user/m629; OUT=lab/port/out-m629; mkdir -p $OUT; P=/home/user/pr629-$NAME
rm -rf $P && cp -a $M/$STATE $P
echo "$(date -u +%FT%T) $(uname -r) $(lscpu | grep 'Model name' | sed 's/  */ /g') state $STATE engine $(sha1sum $M/e$ARM.html | cut -c1-12)" > $OUT/$NAME.host
OUT=$OUT/$NAME.mem MAXS=1900 lab/port/memwatch.sh & m=$!
taskset -c ${CPU:-0,1} env PORT=8971 PROFILE=$P ENGINE=$M/e$ARM.html SECS=1500 EVERY=60 JANK=1 DEVMEM=4 HASH='#long' OUT=$OUT/$NAME.jsonl node lab/port/field-rate.js > $OUT/$NAME.log 2>&1
kill $m 2>/dev/null; rm -rf $P; echo done > $OUT/$NAME.done
exit 0
