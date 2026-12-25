#!/bin/bash
# #704's horizon (measuring session): N5's arm A (out-702/x-A.html, sha1 9a1c8e27d364) ALONE, continued from its leg-10 profile, all four cores. bash hleg.sh LEG (11..20)
# One field: nothing here is compared on speed. After each leg: a copy of the profile, extracted, read for asks (asks-legN.txt).
cd /home/user/selection-is-clean. || exit 1; L=$1; O=lab/port/out-704/H; F=/home/user/h704-; T=${F}live; mkdir -p $O $T ${F}snap
if [ ! -e $O/leg$L.done ]; then uname -r > $T/leg$L.host; lscpu | grep -i "model name" >> $T/leg$L.host
  unshare -n python3 lab/port/own-net.py env ENGINE=lab/port/out-702/x-A.html UNION=bits PORT=8971 PROFILE=${F}A/prof CHAIN=$O/A.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=1260 EVERY=60 OUT=$T/A-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $T/A-leg$L.log 2>&1
  cp $T/A-leg$L.jsonl $T/A-leg$L.log $T/leg$L.host $O/ && echo done > $O/leg$L.done; fi
C=${F}snap/A-L$L; [ -e $C-u1.json ] || { cp -a ${F}A/prof $C-prof; rm -f $C-prof/Singleton*; PROFILE=$C-prof PORT=8971 OUT=$C unshare -n python3 lab/port/own-net.py node lab/port/out-681/extract.js > $C.log 2>&1; rm -rf $C-prof; }
node lab/port/out-701/asks-read.js ${F}snap/A-L$L-*.json | tee $O/asks-leg$L.txt
node lab/port/out-704/asksize.js ${F}snap/A-L$L-*.json | tee $O/size-leg$L.txt
