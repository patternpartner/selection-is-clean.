#!/bin/bash
# memory of two arms, each engine on ITS OWN field, side by side.  bash memtest2.sh SWAP(0|1) OUTDIR [SECS]
cd /home/user/selection-is-clean. || exit 1; O=$2; mkdir -p $O; H=/home/user/f750mt; S=${3:-420}
for a in A B; do rm -rf /home/user/f750mt/$a; mkdir -p $H/$a; cp -a ${FIELD:-/home/user/f750}/$a/prof $H/$a/prof; [ $a = A ] && E=lab/port/out-745/xA.html || E=lab/port/out-747/xE.html; { [ $a$1 = A0 ] || [ $a$1 = B1 ]; } && C=0,1 || C=2,3
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=$E UNION=bits PORT=8971 PROFILE=$H/$a/prof HASH='#long' DEVMEM=4 JANK=1 SECS=$S EVERY=60 OUT=$O/$a.jsonl timeout $((S+120)) node lab/port/field-rate.js > $O/$a.log 2>&1 &
done; rm -f $O/mem.txt; bash lab/port/out-734/mem2.sh $O/mem.txt $((S-20)) & wait
python3 - $O $1 <<'P'
import sys,statistics as st
m={}
for l in open(sys.argv[1]+'/mem.txt'):
    v=l.split()
    if len(v)==4: m.setdefault(v[1],[]).append((int(v[2]),int(v[3])))
a,b=('0,1','2,3') if sys.argv[2]=='0' else ('2,3','0,1')
f=lambda k:(max(h for _,h in m[k]),round(st.mean(r for r,_ in m[k])))
print('A peak %d level %d | B peak %d level %d | B-A peak %+d level %+d'%(*f(a),*f(b),f(b)[0]-f(a)[0],f(b)[1]-f(a)[1]))
P
