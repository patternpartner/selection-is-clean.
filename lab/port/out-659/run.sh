#!/bin/bash
# #659 design: one run per launch, each alone, from a copy of the mature 12-input field /home/user/sw601/prof: bash lab/port/out-659/run.sh <A1|B1|C1...>
cd /home/user/selection-is-clean. || exit 1
R=$1; O=lab/port/out-659; ARM=${R:0:1}; E=$O/x-$ARM.html; P=/home/user/m659
[ -e $O/$R.done ] && { echo "$R done already"; exit 0; }
rm -rf /home/user/m659 && mkdir -p /home/user/m659 && cp -r /home/user/sw601/prof /home/user/m659/prof
uname -r > $O/$R.host; lscpu | grep -i "model name" >> $O/$R.host
env ENGINE=$E UNION=bits PORT=8962 PROFILE=$P/prof SECS=1300 EVERY=60 OUT=$O/$R.jsonl timeout 1650 node lab/port/field-rate.js > $O/$R.log 2>&1
echo done > $O/$R.done; rm -rf /home/user/m659
