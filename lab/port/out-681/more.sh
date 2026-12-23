#!/bin/bash
# the same field, older: f680-A (126 minutes) carried on alone. more.sh LEG
O=lab/port/out-681; L=$1; P=/home/user/f681-A; [ -d $P/prof ] || { mkdir -p $P; cp -r /home/user/f680-A/prof $P/prof; cp lab/port/out-680/x-A.html $O/x-A.html; }
taskset -c 0,1 unshare -n python3 lab/port/own-net.py env ENGINE=$O/x-A.html UNION=bits PORT=8971 PROFILE=$P/prof CHAIN=$O/A.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=1260 EVERY=60 OUT=$O/A-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $O/A-leg$L.log 2>&1
cp -r $P/prof $P/after-leg$L
