#!/bin/bash
# #770 probe: one leg of a COPY of G's field on x768pf.html (popPersist's catch writes popfail_<ms> into localStorage), same args as run768.sh. bash runpf.sh K
cd /home/user/selection-is-clean. || exit 1; K=$1; O=lab/port/out-752/G; E=$O/x768pf.html; H=/home/user/n753pf; T=$H/live; mkdir -p $T
[ "$(sha1sum $E | cut -c1-12)" = 9134783db475 ] || { echo "PROBE ENGINE CHANGED"; exit 1; }
[ -d $H/prof ] || { cp -a /home/user/n753/prof $H/prof; cp /home/user/n753/x.chain.json /home/user/n753/x.chain.json.bin $H/; rm -f $H/prof/Singleton*; }
unshare -n python3 lab/port/own-net.py env ENGINE=$E UNION=bits PORT=8971 PROFILE=$H/prof CHAIN=$H/x.chain.json HASH='#long' DEVMEM=4 JANK=1 SECS=${SECS:-1260} EVERY=60 OUT=$T/pf$K.jsonl timeout 1600 node lab/port/field-rate.js > $T/pf$K.log 2>&1 &
bash lab/port/out-734/mem2.sh $T/mem$K.txt 1240 & wait
rm -rf $H/fp; cp -a $H/prof $H/fp; rm -f $H/fp/Singleton*
{ echo "== close $K $(date -u +%H:%M)"; PROFILE=$H/fp PORT=8971 timeout 300 unshare -n python3 lab/port/own-net.py node $O/popfail-read.js 2>&1; PROFILE=$H/fp PORT=8971 timeout 300 unshare -n python3 lab/port/own-net.py node lab/port/field-fpcheck.js 2>&1; } >> $O/popfail.txt; rm -rf $H/fp
cp $T/pf$K.jsonl $T/pf$K.log $T/mem$K.txt $O/ 2>/dev/null; echo done > $O/pf$K.done
