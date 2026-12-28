#!/bin/bash
# #740: page memory of a reload, today's engine (A) beside one that opens a save's circuits one at a time (B), both from one phone field saved by xS (v 4).  bash run40.sh K   (K=1,2: cores swapped)
cd /home/user/selection-is-clean. || exit 1; K=$1; X=lab/port/out-734; O=${OX:-lab/port/out-740/F40}; mkdir -p $O; [ -e $O/r$K.done ] && exit 0; B=lab/port/out-740/xH.html; [ $((K%2)) = 1 ] && CA=0,1 CB=2,3 || CA=2,3 CB=0,1
H=${H:-/home/user/f740}; W=$H/cost; mkdir -p $W; rm -rf $W/A $W/B; for a in A B; do mkdir -p $W/$a; cp -a $H/$a/prof $W/$a/prof; done; echo "A $CA B $CB" > $O/r$K.txt
for a in A B; do eval C=\$C$a; E=lab/port/out-740/xW.html; [ $a = B ] && E=$B
  taskset -c $C unshare -n python3 lab/port/own-net.py env ENGINE=$E UNION=bits PORT=8971 PROFILE=$W/$a/prof HASH='#long' DEVMEM=4 JANK=1 SECS=360 EVERY=60 OUT=$W/$a-r$K.jsonl timeout 700 node lab/port/field-rate.js > $W/$a-r$K.log 2>&1 &
done; bash $X/mem2.sh $O/r$K.txt 420 & wait; cp $W/?-r$K.jsonl $O/; echo done > $O/r$K.done
python3 - $O/r$K.txt <<'P'
import sys
L=open(sys.argv[1]).read().split('\n'); h=L[0].split(); c={h[1]:'A',h[3]:'B'}; pk={'A':0,'B':0}; st={'A':[],'B':[]}
for l in L[1:]:
    w=l.split()
    if len(w)<4: continue
    a=c.get(w[1]); 
    if a is None: continue
    pk[a]=max(pk[a],int(w[3]))
    if int(w[0])>180: st[a].append(int(w[2]))
m=lambda v:sorted(v)[len(v)//2] if v else 0
print(sys.argv[1],'peak A',pk['A'],'B',pk['B'],'over',pk['B']-pk['A'],'| after 3 minutes, median A',m(st['A']),'B',m(st['B']),'over',m(st['B'])-m(st['A']))
P
