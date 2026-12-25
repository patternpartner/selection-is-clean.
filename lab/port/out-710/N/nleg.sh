#!/bin/bash
# #810 (measuring session): out-710/x-B.html ALONE, a fresh #long field from founders, four cores, 20 legs.   bash lab/port/out-710/N/nleg.sh LEG
cd /home/user/selection-is-clean. || exit 1; L=$1; O=lab/port/out-710/N; F=/home/user/n710-; T=${F}live; mkdir -p $O $T ${F}snap ${F}B/prof
if [ ! -e $O/leg$L.done ]; then uname -r > $T/leg$L.host; lscpu | grep -i "model name" >> $T/leg$L.host
  unshare -n python3 lab/port/own-net.py env ENGINE=lab/port/out-710/x-B.html UNION=bits PORT=8971 PROFILE=${F}B/prof CHAIN=$O/B.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=${SECS:-1260} EVERY=60 OUT=$T/B-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $T/B-leg$L.log 2>&1
  cp $T/B-leg$L.jsonl $T/B-leg$L.log $T/leg$L.host $O/ && echo done > $O/leg$L.done; fi
C=${F}snap/B-L$L; [ -e $C-u1.json ] || { rm -rf $C-prof; cp -a ${F}B/prof $C-prof; rm -f $C-prof/Singleton*; PROFILE=$C-prof PORT=8971 OUT=$C unshare -n python3 lab/port/own-net.py node lab/port/out-681/extract.js > $C.log 2>&1; rm -rf $C-prof; }
node lab/port/out-710/read.js ${F}snap/B-L$L-*.json | tee $O/read-leg$L.txt
node lab/port/out-704/asksize.js ${F}snap/B-L$L-*.json | tee $O/size-leg$L.txt
