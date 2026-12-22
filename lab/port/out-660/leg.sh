#!/bin/bash
# #660 design: chained legs from a copy of the mature 12-input field, one arm alone per launch: bash lab/port/out-660/leg.sh <A|B> <leg>
cd /home/user/selection-is-clean. || exit 1
ARM=$1; L=$2; O=lab/port/out-660; P=/home/user/m660-$ARM; [ -e $O/$ARM-leg$L.done ] && { echo done; exit 0; }
[ $L = 1 ] && { rm -rf $P && mkdir -p $P && cp -r /home/user/sw601/prof $P/prof; }
uname -r > $O/$ARM-leg$L.host; lscpu | grep -i "model name" >> $O/$ARM-leg$L.host
env ENGINE=$O/x-$ARM.html UNION=bits PORT=8962 PROFILE=$P/prof CHAIN=$O/$ARM.chain.json JANK=1 SECS=1260 EVERY=60 OUT=$O/$ARM-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $O/$ARM-leg$L.log 2>&1
echo done > $O/$ARM-leg$L.done
