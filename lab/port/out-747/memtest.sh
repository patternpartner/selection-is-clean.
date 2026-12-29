#!/bin/bash
# two engines from ONE field profile, side by side: the page's memory (kernel high-water marks) and ticks.  bash memtest.sh PROFILE A.html B.html OUTDIR [SECS]
cd /home/user/selection-is-clean. || exit 1; O=$4; mkdir -p $O; H=/home/user/f750mt; mkdir -p $H; S=${5:-360}
for a in A B; do rm -rf /home/user/f750mt/$a; mkdir -p $H/$a; cp -a $1 $H/$a/prof; [ $a = A ] && { E=$2; C=0,1; } || { E=$3; C=2,3; }
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=$E UNION=bits PORT=8971 PROFILE=$H/$a/prof HASH='#long' DEVMEM=4 JANK=1 SECS=$S EVERY=60 OUT=$O/$a.jsonl timeout $((S+300)) node lab/port/field-rate.js > $O/$a.log 2>&1 &
done; rm -f $O/mem.txt; bash lab/port/out-734/mem2.sh $O/mem.txt $((S-20)) & wait
python3 - $O <<'P'
import sys,json
m={}; 
for l in open(sys.argv[1]+'/mem.txt'):
    v=l.split(); m.setdefault(v[1],[]).append((int(v[2]),int(v[-1])))
for k in sorted(m): print('cores',k,'last',m[k][-1],'peak',max(x[1] for x in m[k]),'median now',sorted(x[0] for x in m[k])[len(m[k])//2])
P
grep -ho '"threw":[0-9]*' $O/?.jsonl | sort | uniq -c
