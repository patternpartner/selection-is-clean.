#!/bin/bash
# one run per launch: bash lab/port/out-652/set.sh <run>   (A1 B1 B2 A2 A3 B3)
cd /home/user/selection-is-clean. || exit 1
R=$1; O=lab/port/out-652; ARM=${R:0:1}; E=$O/x-$ARM.html; P=/home/user/ph652
[ -e $O/$R.done ] && { echo "$R done already"; exit 0; }
rm -rf /home/user/ph652 && mkdir -p /home/user/ph652
uname -r > $O/$R.host; lscpu | grep -i "model name" >> $O/$R.host
taskset -c 0,1 env ENGINE=$E UNION=bits PORT=8962 PROFILE=$P/prof HASH='#long' DEVMEM=4 SECS=1200 EVERY=60 OUT=$O/$R.jsonl timeout 1500 node lab/port/field-rate.js > $O/$R.log 2>&1
echo done > $O/$R.done; rm -rf /home/user/ph652
