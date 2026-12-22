#!/bin/bash
# #655 field set, one run per launch: bash lab/port/out-655/fset.sh <run>   (order A1 B1 B2 A2 A3 B3); fresh default fields, alone
cd /home/user/selection-is-clean. || exit 1
R=$1; O=lab/port/out-655; ARM=${R:0:1}; E=$O/x-$ARM.html; P=/home/user/f655
[ -e $O/$R.done ] && { echo "$R done already"; exit 0; }
rm -rf /home/user/f655 && mkdir -p /home/user/f655
uname -r > $O/$R.host; lscpu | grep -i "model name" >> $O/$R.host; nproc >> $O/$R.host
env ENGINE=$E UNION=bits PORT=8963 PROFILE=$P/prof SECS=1200 EVERY=60 OUT=$O/$R.jsonl timeout 1500 node lab/port/field-rate.js > $O/$R.log 2>&1
echo done > $O/$R.done; rm -rf /home/user/f655
