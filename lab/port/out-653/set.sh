#!/bin/bash
# one run per launch: bash lab/port/out-653/set.sh <run>   (A1 B1 B2 A2 A3 B3)
cd /home/user/selection-is-clean. || exit 1
R=$1; O=lab/port/out-653; ARM=${R:0:1}; E=lab/port/out-652/x-$ARM.html; P=/home/user/m653
[ -e $O/$R.done ] && { echo "$R done already"; exit 0; }
rm -rf /home/user/m653 && mkdir -p /home/user/m653 && cp -r /home/user/sw601/prof /home/user/m653/prof
uname -r > $O/$R.host; lscpu | grep -i "model name" >> $O/$R.host
env ENGINE=$E UNION=bits PORT=8962 PROFILE=$P/prof SECS=1300 EVERY=60 OUT=$O/$R.jsonl timeout 1650 node lab/port/field-rate.js > $O/$R.log 2>&1
echo done > $O/$R.done; rm -rf /home/user/m653
