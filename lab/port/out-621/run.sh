#!/bin/bash
# one mature restart alone: ARM=A|B NAME=x
cd /home/user/selection-is-clean.; SP=/tmp/claude-0/-home-user-selection-is-clean-/245bba00-0b32-5a6e-8b3c-bdfc25ea66a6/scratchpad/e621; O=lab/port/out-621; P=/home/user/mr621-$NAME
rm -rf $P && mkdir -p $P && cp -r /home/user/sw601/prof $P/prof; (lscpu | grep 'Model name'; uname -r) > $O/$NAME.host
UNION=bits PORT=8962 PROFILE=$P/prof ENGINE=$SP/d-$ARM.html SECS=1200 EVERY=60 OUT=$O/$NAME.jsonl node lab/port/field-rate.js > $O/$NAME.log 2>&1
rm -rf $P; echo done > $O/$NAME.done
