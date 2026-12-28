#!/bin/bash
# out-838b (measuring session): N16's B at leg 12 carried on ALONE on the shipped engine (main 178286ca, engine.html 74a219461dc3), legs 13-18, on cores 0,1 (the two cores B had in the pair).  bash lab/port/out-838b/run.sh LEG
cd /home/user/selection-is-clean. || exit 1; L=$1; O=lab/port/out-838b; H=/home/user/n738; T=$H/live; mkdir -p $T; [ -e $O/leg$L.done ] && exit 0; P=$H/B
taskset -c 0,1 unshare -n python3 lab/port/own-net.py env UNION=bits PORT=8971 PROFILE=$P/prof CHAIN=$P/x.chain.json HASH='#long' DEVMEM=4 JANK=1 HIST=1 SECS=${SECS:-1260} EVERY=60 OUT=$T/B-leg$L.jsonl timeout 1600 node lab/port/field-rate.js > $T/B-leg$L.log 2>&1 &
PB=$!; bash lab/port/out-734/mem2.sh $T/mem-leg$L.txt 1290 & PM=$!
wait $PB; kill $PM 2>/dev/null; sleep 3
rm -rf $H/xprof; cp -a $P/prof $H/xprof; PROFILE=$H/xprof PORT=8971 OUT=$H/B-L$L unshare -n python3 lab/port/own-net.py node lab/port/out-681/extract.js > $T/xB.log 2>&1; rm -rf $H/xprof
rm -rf $H/fp; cp -a $P/prof $H/fp; rm -f $H/fp/Singleton*; echo "== leg $L $(PROFILE=$H/fp PORT=8971 timeout 300 unshare -n python3 lab/port/own-net.py node lab/port/field-fpcheck.js 2>&1 | grep snapshots:)" >> $O/fpcheck.txt; rm -rf $H/fp
python3 -c "
m=0;r=[]
for l in open("$T/mem-leg$L.txt"):
    w=l.split()
    if len(w)>=4 and w[1]=='0,1': m=max(m,int(w[3]))
print('leg $L peak page (VmHWM, largest renderer) MB',m)" >> $O/peak.txt
cp $T/B-leg$L.jsonl $T/B-leg$L.log $T/mem-leg$L.txt $O/; echo done > $O/leg$L.done
