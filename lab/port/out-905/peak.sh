#!/bin/bash
# #905: the page's memory from one ten-hour save, told it has GB of room.  bash peak.sh GB SECS SAVEDIR
cd /home/user/selection-is-clean.; G=$1; O=lab/port/out-905; P=/home/user/s905/p$G; mkdir -p $P; cp -a $3/. $P/
taskset -c 2,3 unshare -n python3 lab/port/own-net.py env ENGINE=$PWD/$O/x.html UNION=bits PORT=8997 PROFILE=$P HASH='#long' DEVMEM=$G JANK=1 SECS=$2 EVERY=60 OUT=$O/g$G.jsonl timeout $(($2+330)) node lab/port/field-rate.js > $O/g$G.log 2>&1 &
bash lab/port/out-734/mem2.sh /home/user/s905/mem$G.txt $(($2-20)) & wait
